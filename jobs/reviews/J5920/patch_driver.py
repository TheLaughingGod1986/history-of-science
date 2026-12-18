p='/Users/benjaminoats/_desk/J5920/scripts/still_driver.py'; s=open(p).read()
def R(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
R('"""J5743 fix of the J5729 driver','"""J5920 (config + per-row extra-ref-slot + verbatim-prompt copy of the Chief-ACCEPTED J5748 driver 9822355d; receipt/recovery functions byte-identical): TWO zero-credit v02 descendant start remints for HOS 011 (J5912 ruling, HOS PR #1093; v01 b0b89ce5/727acc35 rejected): P3:07a (four images: house x2 + Explorer ref 24659dc1 + accepted P3:06b v02 8133e3fb) and P3:08a (three images: house x2 + accepted P3:06b v02 8133e3fb); prompt = BRIEFS_v02.json full_prompt verbatim; Explorer allowed on P3:07a ONLY. Accepted J5743 doc: J5743 fix of the J5729 driver')
R("usage: still_driver.py dry-run | submit   (submit needs J5729_STILLS_SUBMIT=1)","usage: still_driver.py dry-run | submit   (submit needs J5920_STILLS_SUBMIT=1)")
R("scratch/J5729')","scratch/J5920')")
R("J5729_corrected_starts_v02'\nPRIOR","J5920_abbott_descendants_v02'\nPRIOR")
R("_prior_J5711_J5717_J5718_J5729rec'","_prior_J5920'")
R("_desk/J5729/evidence'","_desk/J5920/evidence'")
R("_desk/J5729/BRIEFS_v01.json'","_desk/J5920/BRIEFS_v02.json'")
R("ROWS = 'P4:09b P5:04b'.split()","ROWS = ['P3:07a', 'P3:08a']\nEXPECT_PROMPT = {'P3:07a': '4cbe2e79bd2b13bff8dbaabecbbea7149240a61fcef610328cbe50b1fdc34cb4', 'P3:08a': 'b311b38fc81b7ad768dec8511eef735da276a84d92462e8586c8c164afafc6f7'}\nEXPECT_ANCHOR = {'P3:07a': '8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97', 'P3:08a': '8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97'}\nEXPECT_EXTRA = {'P3:07a': ['24659dc1d761e9371de9411ca8b56cd5ad3e2587674a8cbdf66a3b84e451476d', '8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97'], 'P3:08a': ['8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97']}\nDETAIL_PREFIX = {'P3:07a': 'FOUR ATTACHED IMAGES', 'P3:08a': 'THREE ATTACHED IMAGES'}\nEXPLORER_ROWS = {'P3:07a'}\nSTYLE_ORDER = ['04_sunny_window_v01.jpg', '10_mint_jar_v01.jpg']")
R("        assert '[EXPLORER]' not in r['brief'] and 'Explorer' not in r['brief'], rid","        if rid not in EXPLORER_ROWS: assert '[EXPLORER]' not in r['brief'] and 'Explorer' not in r['brief'] and 'Explorer' not in r['full_prompt'], rid  # J5920: Explorer permitted on P3:07a ONLY")
R("SUBMIT_ENV = 'J5729_STILLS_SUBMIT'","SUBMIT_ENV = 'J5920_STILLS_SUBMIT'")
R("""        out.append(dict(row_id=rid, j5717_fix=r['j5717_fix'], geometry_refs=r['geometry_refs'], brief=r['brief'], brief_sha256=r['brief_sha256']))""",
"""        assert hashlib.sha256(r['full_prompt'].encode()).hexdigest() == r['full_prompt_sha256'] == EXPECT_PROMPT[rid], rid
        assert sha(r['anchor_file']) == r['anchor_sha256'] == EXPECT_ANCHOR[rid], rid
        assert [sha(x['file']) for x in r['extra_refs']] == [x['sha256'] for x in r['extra_refs']] == EXPECT_EXTRA[rid], rid
        assert r['full_prompt'].startswith(DETAIL_PREFIX[rid] + '.') and r['n_images'] == 2 + len(r['extra_refs']), rid
        out.append(dict(row_id=rid, anchor_row=r['anchor_row'], anchor_file=r['anchor_file'], anchor_sha256=r['anchor_sha256'], extra_refs=r['extra_refs'], brief=r['brief'], brief_sha256=r['brief_sha256'],
                        full_prompt=r['full_prompt'], full_prompt_sha256=r['full_prompt_sha256']))""")
R("""J5729_recovered_P2_08a_v02')]""","""J5729_recovered_P2_08a_v02')]
PRIOR_SRC += [Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/'+n) for n in ('J5729_corrected_starts_v02','J5730_sibling_starts_v01','J5724_lite_starts_v01','J5752_guided_stills_v03','J5895_guided_stills_v04','J5744_simpson_cravat_v03','J5747_morton_entry_v02','J5897_simpson_sibling_p5_05a_v01','J5898_morton_globe_descendants_v01','J5903_simpson_sibling_p5_05b_v01','J5905_p3_06b_v02','J5912_abbott_descendants_v01')]  # J5920: duplicate-byte rejection vs all earlier 011 still batches""")
R("""    import _flow_still_v01 as st
    return base.still_prompt_for_row(st, R(d))""","""    \"\"\"J5747: the literal BRIEFS_v02 full_prompt (three-image wrapper), verbatim; hash re-checked on every call.\"\"\"
    p = d['full_prompt']
    if hashlib.sha256(p.encode()).hexdigest() != EXPECT_PROMPT[d['row_id']]: raise SystemExit(f"STOP: prompt hash mismatch {d['row_id']}")
    return p""")
R("""    return v['house']""","""    refs = v['house']
    assert [Path(r['path']).name for r in refs] == STYLE_ORDER, [r['path'] for r in refs]
    return refs""")
R("""            style_refs=refs, dest=str(dest))) + '\\n').encode())""","""            style_refs=refs, anchor_file=d['anchor_file'], anchor_sha256=d['anchor_sha256'], extra_refs=d['extra_refs'], dest=str(dest))) + '\\n').encode())""")
R("reservation='none:J5729-zero-credit-still'","reservation='none:J5920-zero-credit-still'")
R("style_refs=[r['path'] for r in refs], media_root=MEDIA,","style_refs=[r['path'] for r in refs] + [x['file'] for x in d['extra_refs']], media_root=MEDIA, exact_ref_count=True,")
R("txt.index('STYLE LOCK')","txt.index(DETAIL_PREFIX[d['row_id']])")
R("attribution=json.loads((EVID / f'{t}.attribution.json').read_text()),","attribution=json.loads((EVID / f'{t}.attribution.json').read_text()), anchor_sha256_attached=d['anchor_sha256'], extra_refs_attached=[x['sha256'] for x in d['extra_refs']],")
open(p,'w').write(s)
