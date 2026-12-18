p='/Users/benjaminoats/_desk/J5905/scripts/still_driver.py'; s=open(p).read()
def R(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
R('"""J5743 fix of the J5729 driver','"""J5905 (config + anchor-slot + verbatim-prompt copy of the Chief-ACCEPTED J5748 driver 9822355d; receipt/recovery functions byte-identical): ONE zero-credit P3:06b v02 corrective start still for HOS 011 (J5898 split ruling, HOS PR #1087); accepted P3:06a v02 anchor 50162dd6 attached as Image 3 (Morton + globe continuity); prompt = BRIEFS_v01.json full_prompt verbatim (three-image wrapper). Accepted J5743 doc: J5743 fix of the J5729 driver')
R("usage: still_driver.py dry-run | submit   (submit needs J5729_STILLS_SUBMIT=1)","usage: still_driver.py dry-run | submit   (submit needs J5905_STILLS_SUBMIT=1)")
R("scratch/J5729')","scratch/J5905')")
R("J5729_corrected_starts_v02'\nPRIOR","J5905_p3_06b_v02'\nPRIOR")
R("_prior_J5711_J5717_J5718_J5729rec'","_prior_J5905'")
R("_desk/J5729/evidence'","_desk/J5905/evidence'")
R("_desk/J5729/BRIEFS_v01.json'","_desk/J5905/BRIEFS_v01.json'")
R("ROWS = 'P4:09b P5:04b'.split()","ROWS = ['P3:06b']\nEXPECT_PROMPT = {'P3:06b': 'c060991002a3210f2e4e928d3c1599f11d5595ce02a6cefe560aeb8e4c9e1e06'}\nEXPECT_ANCHOR = {'P3:06b': '50162dd6b97d67a3d0187291a2d09b061d82304fd1986b94eb738e282812048a'}\nSTYLE_ORDER = ['04_sunny_window_v01.jpg', '10_mint_jar_v01.jpg']")
R("SUBMIT_ENV = 'J5729_STILLS_SUBMIT'","SUBMIT_ENV = 'J5905_STILLS_SUBMIT'")
R("""        out.append(dict(row_id=rid, j5717_fix=r['j5717_fix'], geometry_refs=r['geometry_refs'], brief=r['brief'], brief_sha256=r['brief_sha256']))""",
"""        assert hashlib.sha256(r['full_prompt'].encode()).hexdigest() == r['full_prompt_sha256'] == EXPECT_PROMPT[rid], rid
        assert sha(r['anchor_file']) == r['anchor_sha256'] == EXPECT_ANCHOR[rid], rid
        out.append(dict(row_id=rid, anchor_row=r['anchor_row'], anchor_file=r['anchor_file'], anchor_sha256=r['anchor_sha256'], brief=r['brief'], brief_sha256=r['brief_sha256'],
                        full_prompt=r['full_prompt'], full_prompt_sha256=r['full_prompt_sha256']))""")
R("""J5729_recovered_P2_08a_v02')]""","""J5729_recovered_P2_08a_v02')]
PRIOR_SRC += [Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/'+n) for n in ('J5729_corrected_starts_v02','J5730_sibling_starts_v01','J5724_lite_starts_v01','J5752_guided_stills_v03','J5895_guided_stills_v04','J5744_simpson_cravat_v03','J5747_morton_entry_v02','J5897_simpson_sibling_p5_05a_v01','J5898_morton_globe_descendants_v01')]  # J5905: duplicate-byte rejection vs all earlier 011 still batches""")
R("""    import _flow_still_v01 as st
    return base.still_prompt_for_row(st, R(d))""","""    \"\"\"J5747: the literal BRIEFS_v02 full_prompt (three-image wrapper), verbatim; hash re-checked on every call.\"\"\"
    p = d['full_prompt']
    if hashlib.sha256(p.encode()).hexdigest() != EXPECT_PROMPT[d['row_id']]: raise SystemExit(f"STOP: prompt hash mismatch {d['row_id']}")
    return p""")
R("""    return v['house']""","""    refs = v['house']
    assert [Path(r['path']).name for r in refs] == STYLE_ORDER, [r['path'] for r in refs]
    return refs""")
R("""            style_refs=refs, dest=str(dest))) + '\\n').encode())""","""            style_refs=refs, anchor_file=d['anchor_file'], anchor_sha256=d['anchor_sha256'], dest=str(dest))) + '\\n').encode())""")
R("reservation='none:J5729-zero-credit-still'","reservation='none:J5905-zero-credit-still'")
R("style_refs=[r['path'] for r in refs], media_root=MEDIA,","style_refs=[r['path'] for r in refs] + [d['anchor_file']], media_root=MEDIA, exact_ref_count=True,")
R("txt.index('STYLE LOCK')","txt.index('THREE ATTACHED IMAGES')")
R("attribution=json.loads((EVID / f'{t}.attribution.json').read_text()),","attribution=json.loads((EVID / f'{t}.attribution.json').read_text()), anchor_sha256_attached=d['anchor_sha256'],")
open(p,'w').write(s)
