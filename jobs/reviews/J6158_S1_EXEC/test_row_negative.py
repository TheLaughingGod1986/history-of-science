# J6158-S1 copy (HERE=J6158_S1, actual v04 successor module). Changes: module name j6158_s1 and lines marked "J6158-S1 binding adaptation".
# J6140 copy (HERE=J6140, actual v03 module). Only change: module name j6140.
"""J6127 row-specific negative tests for the corrected J6115 P3:08b v07 adapter (J6126/J6112).
Runs against the actual J6127/still_driver.py. Temp dirs only: no browser, attachment, Create, credit or NAS write."""
import copy, importlib.util, json, os, shutil, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('j6158_s1',HERE/'still_driver.py')
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
from PIL import Image
assert Path(D.__file__).resolve()==(HERE/'still_driver.py').resolve()
MAN=json.loads(D.MANIFEST.read_text())

def write_manifest(td,mutate):
    d=copy.deepcopy(MAN); mutate(d); p=Path(td)/'PROMPTS_v07.json'; p.write_text(json.dumps(d)); return p

class Row(unittest.TestCase):
    def test_module_identity_and_disabled(self):
        self.assertEqual(D.sha(HERE/'still_driver.py'),D.sha(D.__file__)); self.assertIs(D.LIVE_AUTHORIZED,True)
        self.assertEqual(D.ROWS,['P3:08b']); self.assertEqual(D.SUBMIT_ENV,'J6158_S1_STILLS_SUBMIT'); self.assertEqual(D.base.MAX_TOTAL_CREDITS,0)  # J6158-S1 binding adaptation (was J6115_STILLS_SUBMIT)

    def test_wrong_prompt_manifest_byte_change_stops(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_manifest(td,lambda d:d['rows'][0].__setitem__('resolved_full_prompt',d['rows'][0]['resolved_full_prompt']+' '))
            with patch.object(D,'MANIFEST',p),self.assertRaisesRegex(AssertionError,'manifest changed'): D.load_rows()

    def test_wrong_prompt_even_if_manifest_pin_bypassed(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_manifest(td,lambda d:d['rows'][0].__setitem__('resolved_full_prompt','THREE ATTACHED IMAGES. other'))
            with patch.object(D,'MANIFEST',p),patch.object(D,'MANIFEST_FILE_SHA',D.sha(p)),self.assertRaises(AssertionError): D.load_rows()
        r=D.load_rows()[0]
        for bad in (r['brief'].replace('THREE','3',1),r['brief'][:-1],r['brief'].upper()):
            with self.assertRaisesRegex(SystemExit,'prompt hash'): D.prompt_for(dict(r,brief=bad))

    def test_wrong_ref_order_stops(self):
        with tempfile.TemporaryDirectory() as td:
            def swap(d): a=d['rows'][0]['attachment_order']; a[0],a[1]=a[1],a[0]
            with patch.object(D,'MANIFEST',write_manifest(td,swap)),self.assertRaises(AssertionError): D.style_refs()
            def reslot(d):
                a=d['rows'][0]['attachment_order']; a[0]['slot'],a[1]['slot']=2,1
            with patch.object(D,'MANIFEST',write_manifest(td,reslot)),self.assertRaises(AssertionError): D.style_refs()

    def test_wrong_ref_count_stops(self):
        with tempfile.TemporaryDirectory() as td:
            for mut in (lambda d:d['rows'][0]['attachment_order'].pop(),
                        lambda d:d['rows'][0]['attachment_order'].append(copy.deepcopy(d['rows'][0]['attachment_order'][0])),
                        lambda d:d['rows'][0]['attachment_order'].clear()):
                with patch.object(D,'MANIFEST',write_manifest(td,mut)),self.assertRaises(AssertionError): D.style_refs()
            with patch.object(D,'MANIFEST',write_manifest(td,lambda d:d['rows'][0].__setitem__('n_images',2))),\
                 patch.object(D,'MANIFEST_FILE_SHA',None),patch.object(D,'sha',side_effect=lambda p:None if Path(p).name=='PROMPTS_v07.json' else D.digest(Path(p).read_bytes())):
                with self.assertRaises(AssertionError): D.load_rows()

    def test_forbidden_input_name_or_bytes_stop(self):
        # A never-attach file named in place of a ref, or forbidden bytes at the corrected path, stops.
        with tempfile.TemporaryDirectory() as td:
            def forbid(d): d['rows'][0]['attachment_order'][1]['file']='P3_08b_still_v05.png'
            with patch.object(D,'MANIFEST',write_manifest(td,forbid)),self.assertRaises(AssertionError): D.style_refs()
            def forbid_hash(d): d['rows'][0]['attachment_order'][0]['sha256']='6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc'
            with patch.object(D,'MANIFEST',write_manifest(td,forbid_hash)),self.assertRaises(AssertionError): D.style_refs()
            gc=Path(td)/'gc'; (gc/'_style_refs').mkdir(parents=True)
            for n in ('04_sunny_window_v01.jpg','10_mint_jar_v01.jpg'): Image.new('RGB',(8,8),'red').save(gc/'_style_refs'/n)
            with patch.object(D,'_GC',gc),self.assertRaises(AssertionError): D.style_refs()
            g=Path(td)/'guides'; g.mkdir(); Image.new('RGB',(8,8),'blue').save(g/'P3_08b_guide_clean_v07.png')
            with patch.object(D,'GUIDES',g),self.assertRaises(AssertionError): D.style_refs()

    def test_corrected_binding_only_slots_1_2(self):
        refs=D.style_refs()
        self.assertEqual([Path(r['path']).parent for r in refs],[D._GC/'_style_refs',D._GC/'_style_refs',D.GUIDES])
        self.assertFalse((D._GC/'04_sunny_window_v01.jpg').exists())  # the stopped J6115 binding (why it failed)
        with tempfile.TemporaryDirectory() as td:  # slot 3 is NOT taken from _style_refs or the manifest subdir
            gc=Path(td)/'gc'; shutil.copytree(D._GC/'_style_refs',gc/'_style_refs',ignore=shutil.ignore_patterns('._*'))
            shutil.copy2(D.GUIDES/'P3_08b_guide_clean_v07.png',gc/'_style_refs'/'P3_08b_guide_clean_v07.png')
            with patch.object(D,'_GC',gc),patch.object(D,'GUIDES',Path(td)/'missing'),self.assertRaises(FileNotFoundError): D.style_refs()

    def test_forbidden_chip_bytes_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            refs=[]; blobs=[]
            for n,c in enumerate(('red','green','blue')):
                p=Path(td)/f'{n}.png'; Image.new('RGB',(40,30),c).save(p); blobs.append(p.read_bytes()); refs.append(dict(path=str(p),sha256=D.sha(p)))
            bad=Path(td)/'forbidden.png'; Image.new('RGB',(40,30),'white').save(bad)
            page=Mock(); page.evaluate.return_value=[dict(src=f'https://x.test/{i}=s160',media_id=str(i)) for i in range(3)]
            page.request.get.side_effect=[SimpleNamespace(ok=True,body=lambda b=b:b) for b in (blobs[0],bad.read_bytes(),blobs[2])]
            with self.assertRaises(D.base.GuardError): D.verify_chips(page,refs)

    def test_duplicate_output_vs_all_prior_p3_08b_batches(self):
        names={d.name for d in D.PRIOR_SRC}
        for n in ('J5924_p3_08b_v01','J5941_p3_08b_v02','J5943_p3_08b_v03','J5945_p3_08b_v04','J6046_p3_08b_v05','J5931_guided_stills_v05'):
            self.assertIn(n,names)
        # J6158-S1 binding adaptation: J6115 output (if it ever exists) is now INCLUDED as a prior batch; own output, J6127 and _prior still excluded.
        self.assertFalse(any(n.startswith(('J6158_S1','J6127','_prior')) for n in names))
        v05=next(f for f in (D._GC/'J6046_p3_08b_v05').glob('*.png') if not f.name.startswith('._'))
        with tempfile.TemporaryDirectory() as td:
            prior=Path(td)/'prior'/'J6046_p3_08b_v05'; prior.mkdir(parents=True); shutil.copy2(v05,prior/v05.name)
            out=Path(td)/'P3_08b_still_v07.png'; shutil.copy2(v05,out)
            with self.assertRaisesRegex(SystemExit,'byte-identical'): D.reject_duplicate(out,prior.parent)

    def test_existing_attempt_or_quarantine_stops(self):
        for name in ('P3_08b.attempt.json','P3_08b.pre_create_accounting.json'):
            with tempfile.TemporaryDirectory() as td,patch.object(D,'EVID',Path(td)):
                (Path(td)/name).write_text('{}\n')
                with self.assertRaisesRegex(SystemExit,'crash recovery'): D.recovery_check('P3_08b')
        with tempfile.TemporaryDirectory() as td,patch.object(D,'EVID',Path(td)):
            (Path(td)/'P3_08b.receipt.json').write_text('{}\n'); self.assertEqual(D.recovery_check('P3_08b'),'done')
        with tempfile.TemporaryDirectory() as td,patch.object(D,'EVID',Path(td)),patch.object(D,'_sync_fd'):
            dest=Path(td)/'P3_08b_still_v07.png'; dest.write_bytes(b'x'); q=D.quarantine_path(dest); q.write_bytes(b'earlier')
            rec=D.quarantine('P3_08b',dest,'offline test'); self.assertEqual(q.read_bytes(),b'earlier')
        src=(HERE/'still_driver.py').read_text()
        self.assertIn("if os.path.lexists(quarantine_path(dest)): raise SystemExit",src)

    def test_submit_refuses_with_env_and_touches_nothing(self):
        with patch.object(D,'LIVE_AUTHORIZED',False),patch.dict(os.environ,{D.SUBMIT_ENV:'1'}),patch.object(D,'setup_paths') as s,patch.object(D,'style_refs') as r,patch.object(D,'stage_prior') as sp:
            with self.assertRaisesRegex(SystemExit,'offline preparation'): D.submit()
            s.assert_not_called(); r.assert_not_called(); sp.assert_not_called()

if __name__=='__main__': unittest.main(verbosity=2)
