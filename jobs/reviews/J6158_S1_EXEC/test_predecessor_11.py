# J6158-S1 copy (HERE=J6158_S1, actual v04 successor module). Changes: module name j6158_s1 and lines marked "J6158-S1 binding adaptation".
# J6140 copy (HERE=J6140, actual v03 module). Only change: module name j6140 and the marked J6140 adaptation.
# J6127 copy of J5972 11-test predecessor suite run against the actual corrected J6127/still_driver.py (HERE=J6127). Row-specific edits are marked "J6127 row adaptation".
"""Offline adversarial guard tests. No Playwright, browser, uploads or Creates."""
import ast, copy, importlib.util, io, json, os, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('j6158_s1',HERE/'still_driver.py')
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
from PIL import Image

class Offline(unittest.TestCase):
    def test_manifest_single_reversible_change(self):
        # J6127 row adaptation: the P4:09a J5968->J5972 one-word change does not exist for P3:08b.
        # Equivalent check: frozen J6075 manifest bytes, verbatim prompt, exact 3 ordered refs at the corrected binding.
        self.assertEqual(D.sha(D.MANIFEST),'fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1')
        b=json.loads(D.MANIFEST.read_text())['rows'][0]
        for k in ('prompt','brief','resolved_full_prompt'):
            if k in b and k+'_sha256' in b: self.assertEqual(D.digest(b[k]),b[k+'_sha256'])
        self.assertEqual(D.prompt_for(D.load_rows()[0]),b['resolved_full_prompt'])
        self.assertEqual(D.digest(b['resolved_full_prompt']),'fbd3900b9c90aa5040a5c84fbf9c55cfa991367f2548edb14fc47ca522bfae08')
        refs=D.style_refs(); self.assertEqual(len(refs),3)
        self.assertEqual([r['path'] for r in refs],[str(D._GC/'_style_refs'/'04_sunny_window_v01.jpg'),str(D._GC/'_style_refs'/'10_mint_jar_v01.jpg'),str(D.GUIDES/'P3_08b_guide_clean_v07.png')])
    def test_submit_env_cannot_arm(self):
        with patch.object(D,'LIVE_AUTHORIZED',False),patch.dict(os.environ,{D.SUBMIT_ENV:'1'}),patch.object(D,'setup_paths') as setup:
            with self.assertRaisesRegex(SystemExit,'offline preparation'): D.submit()
            setup.assert_not_called()

    def test_prompt_drift_stops(self):
        r=D.load_rows()[0]; r['brief']+=' '
        with self.assertRaisesRegex(SystemExit,'prompt hash'): D.prompt_for(r)

    def test_chip_order_count_and_identity(self):
        with tempfile.TemporaryDirectory() as td:
            refs=[]; blobs=[]
            for n,color in enumerate(('red','green','blue')):
                p=Path(td)/f'{n}.png'; Image.new('RGB',(40,30),color).save(p)
                blobs.append(p.read_bytes()); refs.append(dict(path=str(p),sha256=D.sha(p)))
            def page_for(indices):
                page=Mock(); page.evaluate.return_value=[dict(src=f'https://example.test/{i}=s160',media_id=str(i)) for i in indices]
                page.request.get.side_effect=[SimpleNamespace(ok=True,body=lambda b=blobs[i]:b) for i in indices]
                return page
            self.assertEqual(len(D.verify_chips(page_for([0,1,2]),refs)),3)
            for indices in ([1,0,2],[0,1],[0,0,2],[0,1,2,2]):
                with self.assertRaises(D.base.GuardError): D.verify_chips(page_for(indices),refs)
            Path(refs[0]['path']).write_bytes(b'changed')
            with self.assertRaises(D.base.GuardError): D.verify_chips(page_for([0,1,2]),refs)

    def test_durable_receipt_before_create_no_clobber(self):
        with tempfile.TemporaryDirectory() as td,patch.object(D,'EVID',Path(td)),patch.object(D,'_sync_fd'):
            create=Mock(return_value='created')
            self.assertEqual(D.gated_create('P3_08b',{'read_at':'offline'},create),'created')
            self.assertTrue((Path(td)/'P3_08b.pre_create_accounting.json').exists())
            with self.assertRaises(D.base.GuardError): D.gated_create('P3_08b',{'read_at':'offline'},create)
            self.assertEqual(create.call_count,1)
            with self.assertRaisesRegex(SystemExit,'crash recovery'): D.recovery_check('P3_08b')

    def test_durability_failure_never_creates(self):
        with tempfile.TemporaryDirectory() as td,patch.object(D,'EVID',Path(td)),patch.object(D,'_sync_fd',side_effect=OSError('injected disk sync failure')):
            create=Mock()
            with self.assertRaises(D.base.GuardError): D.gated_create('P3_08b',{'read_at':'offline'},create)
            create.assert_not_called()

    def test_base_zero_credit_controls(self):
        b=D.base
        raw=dict(host=b.FLOW_HOST,models=[b.REQUIRED_STILL_MODEL],outputs=[b.REQUIRED_OUTPUTS],aspects=[b.REQUIRED_ASPECT],
            accounts=['offline fixture'],prices=['Generating will use 0 credits'],balances=[100],ultra=True,
            create_count=1,qualities=[b.REQUIRED_STILL_QUALITY],unknown_controls=[])
        with patch.object(b,'verify_account_list',return_value='offline'):
            b._validate_still_raw(raw,balance=100,entitlement=None)
            for k,v in [('prices',['Generating will use 1 credits']),('outputs',[2]),('models',['wrong']),('create_count',2)]:
                wrong=copy.deepcopy(raw); wrong[k]=v
                with self.assertRaises(b.GuardError): b._validate_still_raw(wrong,balance=100,entitlement=None)

    def test_no_browser_in_dry_run(self):
        with patch.object(D.base,'SharedFlowAccounting',side_effect=AssertionError('live accounting used')),patch('builtins.print'):
            D.dry_run()

    def test_attribution_ambiguous_and_mismatch(self):
        good=dict(tile_reencoded_sha256='abc',saved_sha256='abc',prompt_exact=True)
        self.assertTrue(D.attribution_ok(['new'],good))
        for ids in ([],['new','other']): self.assertFalse(D.attribution_ok(ids,good))
        for k,v in [('tile_reencoded_sha256','wrong'),('prompt_exact',False),('saved_sha256',None)]:
            wrong=dict(good); wrong[k]=v
            self.assertFalse(D.attribution_ok(['new'],wrong))
        self.assertFalse(D.attribution_ok(['new'],dict(prompt_exact=True)))

    def test_duplicate_output_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); prior=root/'prior'; prior.mkdir(); out=root/'out.png'; out.write_bytes(b'new')
            (prior/'old.png').write_bytes(b'old'); D.reject_duplicate(out,prior)
            (prior/'old.png').write_bytes(b'new')
            with self.assertRaisesRegex(SystemExit,'byte-identical'): D.reject_duplicate(out,prior)

    def test_lineage_ast(self):
        # J6127 row adaptation: J5972 AST_LINEAGE (15 preserved) checked against the corrected module.
        baseline=json.loads((HERE.parent/'J5972/AST_LINEAGE.json').read_text())
        tree=ast.parse((HERE/'still_driver.py').read_text())
        functions={n.name:D.digest(ast.dump(n,include_attributes=False)) for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
        self.assertEqual(len(baseline['preserved']),15)
        for name,h in baseline['preserved'].items(): self.assertEqual(functions[name],h,name)

if __name__=='__main__': unittest.main(verbosity=2)
