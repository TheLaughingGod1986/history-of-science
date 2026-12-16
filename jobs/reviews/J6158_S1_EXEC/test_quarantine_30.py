# J6158-S1 copy (HERE=J6158_S1, actual v04 successor module). Changes: module name j6158_s1 and lines marked "J6158-S1 binding adaptation".
# J6140 copy (HERE=J6140, actual v03 module). Only change: module name j6140 and the marked J6140 adaptation.
# J6127 copy of accepted J6009 30-test quarantine suite run against the actual corrected J6127/still_driver.py (HERE=J6127). Row-specific edits are marked "J6127 row adaptation".
"""J6009 offline tests: the 11 J5972 tests (adapted to the v09 driver) plus post-Create quarantine fault injection.
No Playwright, browser, uploads, Creates, credits or NAS writes."""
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
        # J6127 row adaptation: J5953 15 + J6009 lineage preserved, except the J6112-permitted row bindings load_rows/style_refs;
        # plus all 22 J6112/J6126 protected definitions AST-identical to accepted J6009 c95a1c2d.
        tree=ast.parse((HERE/'still_driver.py').read_text())
        functions={n.name:D.digest(ast.dump(n,include_attributes=False)) for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
        j5953=json.loads((HERE.parent/'J5972/AST_LINEAGE.json').read_text())['preserved']
        self.assertEqual(len(j5953),15)
        for name,h in j5953.items(): self.assertEqual(functions[name],h,name)
        j5972=json.loads((HERE.parent/'J6009/AST_LINEAGE.json').read_text())
        for name,h in j5972['preserved'].items():
            if name not in ('load_rows','style_refs'): self.assertEqual(functions[name],h,name)
        acc=HERE.parent/'J6009/still_driver.py'
        self.assertEqual(D.sha(acc),'c95a1c2df0f120988293f8871824e8a03fcd0455ad27c7ce0f3e308a43d5a4f6')
        at=ast.parse(acc.read_text()); af={n.name:D.digest(ast.dump(n,include_attributes=False)) for n in at.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
        binding=json.loads((HERE.parent/'J6112/DRIVER_BINDING.json').read_text())
        prot=list(binding['protected_definitions'])+['verify_chips','preupload','rgb_identity','attribution_ok','reject_duplicate']+binding['quarantine_functions']
        self.assertEqual(len(set(prot)),22)
        for name in prot: self.assertEqual(functions[name],af[name],name)
        for name,h in binding['protected_definitions'].items(): self.assertEqual(functions[name],h,name)
        self.assertEqual({k for k in set(af)|set(functions) if af.get(k)!=functions.get(k)},{'load_rows','style_refs','submit'})


PROMPT='THREE ATTACHED IMAGES offline fixture prompt'
PROJECT_URL=D.PROJECT

def png(color='red'):
    b=io.BytesIO(); Image.new('RGB',(64,36),color).save(b,format='PNG'); return b.getvalue()

class Harness:
    """Fake Flow page/still/attrib around the real create_and_attribute + post_create_guarded + quarantine."""
    def __init__(self,td):
        self.evid=Path(td)/'evidence'; self.evid.mkdir(); self.out=Path(td)/'out'; self.out.mkdir()
        self.dest=self.out/'P3_08b_still_v07.png'; self.rej=D.quarantine_path(self.dest)
        self.creates=0; self.save=True; self.balance_after=100
        self.page=Mock(); self.page.url=PROJECT_URL+'/x'
        self.page.request.get.side_effect=lambda url,timeout: SimpleNamespace(ok=True,body=lambda: self.dest.read_bytes())
        self.page.evaluate.return_value=PROMPT+'\nkeyboard_return'
        self.pre={'old':dict(src='https://t/old=s512',label='old')}
        self.post={'old':dict(src='https://t/old=s512',label='old'),'new1':dict(src='https://t/new1=s512',label='new')}
        self.attrib=Mock(); self.attrib.snapshot.side_effect=lambda page: dict(self.post); self.attrib.new_ids=lambda a,b:[k for k in b if k not in a]
        self.st=Mock(); self.st.make_still.side_effect=self.make_still
    def make_still(self,page,prompt,dest,**kw):
        self.creates+=1
        if self.save: Path(dest).write_bytes(png())
    def run(self):
        ev={'ui':{'balances':[100]}}
        with patch.object(D,'EVID',self.evid),patch.object(D,'style_refs',return_value=[]),\
             patch.object(D.base,'read_live_balance',side_effect=lambda p:self.balance_after):
            return D.post_create_guarded('P3_08b',self.dest,lambda: D.create_and_attribute(self.page,self.st,self.attrib,{},'P3_08b',PROMPT,self.dest,self.pre,Mock(),ev))
    def qrec(self): return json.loads((self.evid/'P3_08b.quarantine.json').read_text())

class Quarantine(unittest.TestCase):
    def assert_quarantined(self,h,msg):
        saved=png()
        with self.assertRaisesRegex(SystemExit,'STOP: post-Create check failed') as cm: h.run()
        self.assertIn(msg,str(cm.exception)); self.assertIn('QUARANTINED',str(cm.exception))
        self.assertFalse(h.dest.exists()); self.assertEqual(h.rej.read_bytes(),saved)
        r=h.qrec(); self.assertEqual(r['state'],'QUARANTINED'); self.assertEqual(r['quarantine_sha256'],D.digest(saved))
        self.assertEqual(h.creates,1); self.assertEqual(list(h.evid.glob('*receipt*')),[])

    def test_happy_path_keeps_verified_still(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); self.assertEqual(h.run(),(100,100))
            self.assertTrue(h.dest.exists()); self.assertFalse(h.rej.exists()); self.assertEqual(h.creates,1)
            self.assertTrue(json.loads((h.evid/'P3_08b.attribution.json').read_text())['ok'])
            self.assertFalse((h.evid/'P3_08b.quarantine.json').exists())

    def test_fault_snapshot(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.attrib.snapshot.side_effect=RuntimeError('gallery snapshot unstable 3 vs 4')
            self.assert_quarantined(h,'gallery snapshot unstable')

    def test_fault_request_timeout(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.page.request.get.side_effect=TimeoutError('request timeout')
            self.assert_quarantined(h,'request timeout')

    def test_fault_decode(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.page.request.get.side_effect=lambda url,timeout: SimpleNamespace(ok=True,body=lambda: b'not an image')
            self.assert_quarantined(h,'UnidentifiedImageError')

    def test_fault_tile_not_found(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.attrib.click_tile.side_effect=RuntimeError('tile new1 not found in gallery')
            self.assert_quarantined(h,'not found in gallery')

    def test_fault_navigation_before_snapshot(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.page.url='https://flow.google.com/elsewhere'; h.page.goto.side_effect=TimeoutError('goto timeout')
            self.assert_quarantined(h,'goto timeout'); h.attrib.snapshot.assert_not_called()

    def test_fault_navigation_after_detail(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.page.goto.side_effect=TimeoutError('return goto timeout')
            self.assert_quarantined(h,'return goto timeout'); h.attrib.click_tile.assert_called_once()

    def test_fault_balance_fell_before_snapshot(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.balance_after=99
            self.assert_quarantined(h,'balance fell 100->99'); h.attrib.snapshot.assert_not_called()

    def test_fault_balance_read_error(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td)
            with patch.object(D.base,'read_live_balance',side_effect=D.base.GuardError('balance unreadable')):
                saved=png()
                with patch.object(Harness,'run',lambda self: D.post_create_guarded('P3_08b',self.dest,lambda: D.create_and_attribute(self.page,self.st,self.attrib,{},'P3_08b',PROMPT,self.dest,self.pre,Mock(),{'ui':{'balances':[100]}}))),\
                     patch.object(D,'EVID',h.evid),patch.object(D,'style_refs',return_value=[]):
                    with self.assertRaisesRegex(SystemExit,'balance unreadable.*QUARANTINED'): h.run()
            self.assertFalse(h.dest.exists()); self.assertEqual(h.rej.read_bytes(),saved); self.assertEqual(h.creates,1)

    def test_fault_attribution_evidence_write(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); (h.evid/'P3_08b.attribution.json').write_bytes(b'earlier different evidence\n')
            self.assert_quarantined(h,'immutable destination differs')
            self.assertEqual((h.evid/'P3_08b.attribution.json').read_bytes(),b'earlier different evidence\n')

    def test_attribution_mismatch_and_ambiguity_quarantine(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.page.evaluate.return_value=PROMPT+' drift\nkeyboard_return'
            self.assert_quarantined(h,'attribution failed')
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.post['new2']=dict(src='https://t/new2=s512',label='new2')
            self.assert_quarantined(h,'attribution failed'); h.page.request.get.assert_not_called()
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.page.request.get.side_effect=lambda url,timeout: SimpleNamespace(ok=True,body=lambda: png('blue'))
            self.assert_quarantined(h,'attribution failed')

    def test_interrupt_during_create_after_save(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td)
            def boom(page,prompt,dest,**kw): h.creates+=1; Path(dest).write_bytes(png()); raise KeyboardInterrupt()
            h.st.make_still.side_effect=boom
            self.assert_quarantined(h,'KeyboardInterrupt')

    def test_pre_create_guard_failure_no_output(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.save=False
            h.st.make_still.side_effect=lambda *a,**k: (setattr(h,'creates',h.creates+1),(_ for _ in ()).throw(D.base.GuardError('armed literal prompt mismatch')))
            with self.assertRaisesRegex(SystemExit,'armed literal prompt mismatch.*NO_OUTPUT'): h.run()
            self.assertFalse(h.dest.exists()); self.assertFalse(h.rej.exists()); self.assertEqual(h.qrec()['state'],'NO_OUTPUT')
            self.assertEqual(h.creates,1)

    def test_quarantine_never_overwrites_existing(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.rej.write_bytes(b'earlier quarantine'); h.attrib.snapshot.side_effect=RuntimeError('snapshot boom')
            with self.assertRaisesRegex(SystemExit,'QUARANTINE_FAILED') as cm: h.run()
            self.assertIn(str(h.dest),str(cm.exception)); self.assertIn(str(h.rej),str(cm.exception))
            self.assertEqual(h.rej.read_bytes(),b'earlier quarantine'); self.assertEqual(h.dest.read_bytes(),png())
            r=h.qrec(); self.assertEqual(r['state'],'QUARANTINE_FAILED'); self.assertTrue(r['dest_exists'] and r['quarantine_exists'])
            self.assertEqual(r['dest_sha256'],D.digest(png())); self.assertEqual(r['quarantine_sha256'],D.digest(b'earlier quarantine'))
            self.assertEqual(h.creates,1); self.assertEqual(list(h.evid.glob('*receipt*')),[])

    def test_quarantine_link_failure_records_stop(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.attrib.snapshot.side_effect=RuntimeError('snapshot boom')
            with patch.object(D.os,'link',side_effect=OSError('injected link failure')):
                with self.assertRaisesRegex(SystemExit,'QUARANTINE_FAILED'): h.run()
            self.assertTrue(h.dest.exists()); self.assertFalse(h.rej.exists())
            r=h.qrec(); self.assertIn('injected link failure',r['error']); self.assertEqual(h.creates,1)

    def test_quarantine_evidence_write_failure_still_stops(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); (h.evid/'P3_08b.quarantine.json').write_bytes(b'earlier\n'); h.attrib.snapshot.side_effect=RuntimeError('snapshot boom')
            with self.assertRaisesRegex(SystemExit,'QUARANTINED'): h.run()
            self.assertFalse(h.dest.exists()); self.assertTrue(h.rej.exists())
            self.assertEqual((h.evid/'P3_08b.quarantine.json').read_bytes(),b'earlier\n'); self.assertEqual(h.creates,1)

    def test_next_run_refuses_after_quarantine(self):
        with tempfile.TemporaryDirectory() as td:
            h=Harness(td); h.attrib.snapshot.side_effect=RuntimeError('snapshot boom')
            D.base.immutable_bytes(h.evid/'P3_08b.attempt.json',b'{}\n')
            with self.assertRaises(SystemExit): h.run()
            with patch.object(D,'EVID',h.evid):
                with self.assertRaisesRegex(SystemExit,'crash recovery'): D.recovery_check('P3_08b')
            src=(HERE/'still_driver.py').read_text()
            self.assertIn("if os.path.lexists(quarantine_path(dest)): raise SystemExit",src)

    def test_live_still_disabled(self):
        self.assertIs(D.LIVE_AUTHORIZED,True)
        for env in ({D.SUBMIT_ENV:'1'},{D.SUBMIT_ENV:'1','ORBIT_FLOW_CDP':'http://127.0.0.1:9222'}):
            with patch.dict(os.environ,env),patch.object(D,'LIVE_AUTHORIZED',False),patch.object(D,'setup_paths') as setup,patch.object(D,'post_create_guarded') as pcg:
                with self.assertRaisesRegex(SystemExit,'offline preparation'): D.submit()
                setup.assert_not_called(); pcg.assert_not_called()
        src=(HERE/'still_driver.py').read_text()
        self.assertEqual(src.count('LIVE_AUTHORIZED = True'),1); self.assertNotIn('LIVE_AUTHORIZED = False',src)
        self.assertIn("reservation='none:J6158-S1-zero-credit-still'",src); self.assertIn("MAX_TOTAL_CREDITS = 0",src)  # J6158-S1 binding adaptation (was none:J6115-zero-credit-still)

    def test_shared_inputs_unchanged(self):
        # J6127 row adaptation: attrib.py unchanged from J5972; manifest is the frozen J6075 P3:08b v07 copy.
        # J6140 adaptation (J6132 Option A, J6140 brief): attrib.py is no longer byte-identical to J5972. Instead every
        # J5972 definition except snapshot is AST-identical, snapshot differs ONLY by one appended restore_top(page) call
        # before its return, and the only new definitions are RESTORE_JS, HEADER_JS, HEADER_WAIT_MS and restore_top.
        import ast as _a
        def defs(path):
            out={}
            for n in _a.parse(Path(path).read_text()).body:
                if isinstance(n,(_a.FunctionDef,_a.ClassDef)): out[n.name]=n
                elif isinstance(n,_a.Assign): out[n.targets[0].id]=n
            return out
        old,new=defs(HERE.parent/'J5972/attrib.py'),defs(HERE/'attrib.py')
        self.assertEqual(D.sha(HERE/'attrib.py'),'4c9903d745ba146d3ff3e35476cd33775600c1087daf35cf2ce8d205e2b7f861')  # J6158-S1: helper byte-identical to J6140
        self.assertEqual(set(new)-set(old),{'RESTORE_JS','HEADER_JS','HEADER_WAIT_MS','restore_top'}); self.assertEqual(set(old)-set(new),set())
        for k in old:
            if k!='snapshot': self.assertEqual(_a.dump(old[k]),_a.dump(new[k]),k)
        snap=new['snapshot']; extra=snap.body[-2]
        self.assertEqual(_a.unparse(extra),'restore_top(page)')
        snap.body=snap.body[:-2]+snap.body[-1:]; self.assertEqual(_a.dump(old['snapshot']),_a.dump(snap))
        self.assertEqual(D.MANIFEST,(HERE/'PROMPTS_v07.json').resolve())
        self.assertEqual(D.sha(D.MANIFEST),D.MANIFEST_FILE_SHA)
        self.assertEqual(D.MANIFEST_FILE_SHA,'fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1')

if __name__=='__main__': unittest.main(verbosity=2)
