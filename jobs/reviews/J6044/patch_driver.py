from pathlib import Path
p=Path('scripts/still_driver.py'); s=p.read_text()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep('"""J5945 (config','"""J6044 (config-only copy of the J5945 four-image driver for HOS 011 P3:08b v05: refs = house x2 + accepted P3:08a v02 a2172c31 + CLEAN pure-PIL guide c010a113; prompt = J5946 PROMPTS_v05 resolved_full_prompt 81c5f392 verbatim; Create-guard/recovery functions AST-identical to accepted 9822355d). Previous: J5945 (config')
rep("(submit needs J5945_STILLS_SUBMIT=1)","(submit needs J6044_STILLS_SUBMIT=1)")
rep("scratch/J5945'","scratch/J6044'")
rep("'04_Generated-Clips/J5945_p3_08b_v04'","'04_Generated-Clips/J6044_p3_08b_v05'")
rep("'04_Generated-Clips/_prior_J5945'","'04_Generated-Clips/_prior_J6044'")
rep("'_desk/J5945/evidence'","'_desk/J6044/evidence'")
rep("'_desk/J5945/BRIEFS_v04.json'","'_desk/J6044/BRIEFS_v05.json'")
rep("EXPECT_PROMPT = {'P3:08b': 'b615761d0d4c4b49de87208ca9b50189111a1d64a8d66cc8769e02fc2018b24d'}","EXPECT_PROMPT = {'P3:08b': '81c5f3922d83abb0f35d5c0a0edaa3dcbe88ce5be164065ee029794d8e52c418'}")
rep("EXPECT_EXTRA = {'P3:08b': ['8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97', 'a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f']}",
    "EXPECT_EXTRA = {'P3:08b': ['a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f', 'c010a113eadde4a3e4bae6208251c634969074fd9b26113551687628d8a81f56']}\n"
    "STYLE_SHA = ['cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45', '311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720']\n"
    "NEVER_ATTACH_PREFIX = ('a88a81cc', 'da12bfc5', 'd3057360', '9d5cc385', '8133e3fb', '5d784d0f', 'b0b89ce5', '727acc35', 'ee1bcbd8', 'cc2161ec')  # J6044: never_attach incl. rejected v01-v04, dropped P3:06b v02, labelled guide")
rep("SUBMIT_ENV = 'J5945_STILLS_SUBMIT'","SUBMIT_ENV = 'J6044_STILLS_SUBMIT'")
rep("        assert r['full_prompt'].startswith(DETAIL_PREFIX[rid] + '.') and r['n_images'] == 2 + len(r['extra_refs']), rid\n",
    "        assert r['full_prompt'].startswith(DETAIL_PREFIX[rid] + '.') and r['n_images'] == 2 + len(r['extra_refs']), rid\n"
    "        assert r['taped_count'] == 0 and r['exact_ref_count'] is True and r['n_images'] == 4, rid  # J6044: taped-count-zero + exact four refs\n"
    "        assert 'NO EXPLORER' in r['full_prompt'] and 'Do not reproduce schematic lines' in r['full_prompt'], rid  # J6044: anti-leakage + no-Explorer clauses present\n"
    "        assert not any(x['sha256'].startswith(NEVER_ATTACH_PREFIX) for x in r['extra_refs']) and not any(n in x['file'] for x in r['extra_refs'] for n in ('warren_1855', 'L0018234', 'P3_08b_guide_v05.png')), rid  # J6044: never_attach\n")
rep("    assert [Path(r['path']).name for r in refs] == STYLE_ORDER, [r['path'] for r in refs]\n",
    "    assert [Path(r['path']).name for r in refs] == STYLE_ORDER, [r['path'] for r in refs]\n    assert [sha(r['path']) for r in refs] == STYLE_SHA, [r['path'] for r in refs]  # J6044\n")
rep("not d.name.startswith(('_prior', '._', 'J5945'))","not d.name.startswith(('_prior', '._', 'J6044'))")
rep("assert any(d.name == 'J5924_p3_08b_v01' for d in PRIOR_SRC) and any(d.name == 'J5941_p3_08b_v02' for d in PRIOR_SRC) and any(d.name == 'J5943_p3_08b_v03' for d in PRIOR_SRC)",
    "assert all(any(d.name == n for d in PRIOR_SRC) for n in ('J5924_p3_08b_v01', 'J5941_p3_08b_v02', 'J5943_p3_08b_v03', 'J5945_p3_08b_v04'))  # J6044: rejected v01-v04 in duplicate rejection")
rep("_start_v04.png'","_start_v05.png'",2)
rep("'none:J5945-zero-credit-still'","'none:J6044-zero-credit-still'")
rep('"""J5945: the literal BRIEFS_v04 full_prompt','"""J6044: the literal BRIEFS_v05 (J5946 PROMPTS_v05) full_prompt')
p.write_text(s); print('patched')
