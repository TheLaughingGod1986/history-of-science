import json,hashlib
E="/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/"
W="/Volumes/MiniWork/scratch/j5668-scene-corrections/"
scope=json.load(open(E+"J5661_scene_scope_v01/SCENE_REPAIR_SCOPE.json"))
facts={r['row_id']:r for r in json.load(open(E+"J5667_facts_v02/FACTS_REFERENCE_DECISIONS.json"))['rows']}
comp={r['row_id']:r for r in json.load(open(E+"J4642_REMAINING_COMPLETE_v01.json"))['completed_rows']}
hashes={r['row_id']:r for r in json.load(open(W+"INPUT_HASHES_v01.json"))}
RULING={ # J5684 ruling 7665689838 group per row
 'P3:03a':'Wells spec (ruling 1)','P3:03b':'Wells spec (ruling 1)','P3:04b':'Wells spec (ruling 1)',
 'P3:05a':'Morton M0010199 bare upper lip, chin-strap beard, age 25 (ruling 2)',
 'P3:06a':'Morton M0010199, age 27 Ether Day (ruling 2)','P3:06b':'Morton M0010199 + Abbott adult spec (rulings 2,3)',
 'P3:07a':'Abbott adult age 21, upright wooden chair (ruling 3)','P3:08a':'Abbott + Morton; neck procedure (rulings 2,3)',
 'P3:08b':'Abbott + Morton; upright chair, period equipment (rulings 2,3)',
 'P5:02a':'Liston portrait spec + Squire inhaler L0057829','P5:02b':'Liston spec + Squire inhaler','P5:03b':'Liston spec',
 'P5:04b':'Simpson age 36, dark side whiskers, bare lip/chin, evening (ruling 6)','P5:05a':'Simpson spec (ruling 6)','P5:05b':'Simpson spec (ruling 6)',
 'P5:09a':'one float per Thorpe tube; J5678 retime dependency (ruling 4)','P5:15a':'M0003436 paired vessel/aspirator (ruling 5)'}
OBS={'P3:06a':'Native frames 60-65 (2.500-2.708 s): translucent table edge superposed over Morton from frame 61; moustache contradicts ruling 2; small generated flask label.',
 'P5:04b':'Frames 120/144/156/168 (5.0-7.0 s, inside used window 0-7.54): white smoke-like wisp at left; daylight not evening; no visible side whiskers.',
 'P3:04b':'190 native frames < 191.04 needed for 7.96 s; no alt take; plus Wells continuity FLAG.',
 'P3:05a':'190 native frames < 192 needed for 8.00 s; no alt take; moustached Morton contradicts ruling 2.'}
rows=[]; total=0
for r in scope['rows']:
    rid=r['row_id']; c=comp.get(rid,{}); h=hashes[rid]
    base=dict(row_id=rid,source_path=r['source_path'],source_sha256=h['sha256'],sha_matches_scope=h['match_scope'],
      native_frames=int(h['probe']['nb_read_packets']),fps="24/1",size=f"{h['probe']['width']}x{h['probe']['height']}",
      used_window_s=r['used_window'],timeline_s=r['timeline'],scope_finding=r['finding'],scope_corrections=r['corrections'],
      facts=[dict(topic=t['topic'],status=t['status']) for t in facts.get(rid,{}).get('topics',[])],
      j5684_ruling=RULING.get(rid),still_observation=OBS.get(rid),
      cleared_candidates_examined=["NAS hybrid_v01 alternative takes: none (t01 only)","NAS archive_v01_pass1: empty"],
      original_model=c.get('model'),original_credits=c.get('credits'))
    if rid.startswith('P1:'):
        base.update(disposition="DEFERRED_J5663",reason="Part 01 is replaced (J5663); final window/generation waits for new script, VO and plan v-next. No work for old durations.")
    else:
        need=int(round(r['used_window'][1]*24+0.4999))
        base.update(disposition="MISSING_PIXELS",reason="Defect is in the plate's own pixels across the used window of the only existing take; no cleared moving plate fits; no stock/archive route approved.",
          request=dict(start_frame="NEW text-free start still to the J5684/J5667 v02 spec (current start frame shares the defect); reference per j5684_ruling and J5667 v02 CHARACTER_CONTINUITY.md/SOURCE_VERIFICATION.json",
            duration_format=f"8.000 s, 1280x720, 24 fps (192 native frames >= {need} needed for {r['used_window'][1]:.2f} s window); used window stays [0,{r['used_window'][1]}]",
            route=f"Flow, same model as original: {c.get('model')}", takes=1,
            last_known_price_credits=c.get('credits'),
            price_evidence_needed="Flow displayed per-clip price for this model on the day + Ultra balance and pending-charge readback before and after",
            acceptance=["no generated writing/pseudo-text","no smoke/visible vapour (clear-air constraint)","character/apparatus per ruling","continuous native frames across full window, no morph/cut","house 3D look; Explorer canonical where present"],
            producer="claudecode (Flow runner), independent review J5669 codex"))
        total+=c.get('credits') or 0
    rows.append(base)
out=dict(job="J5668",version="v01",by="claudecode",generated_utc="2026-12-13",generation_done=False,credits_spent=0,cash_gbp=0,
  inputs=dict(scope="J5661_scene_scope_v01/SCENE_REPAIR_SCOPE.json",facts="J5667_facts_v02",ruling="HOS desk 7665689838 (J5684, PR1045 d6d8d376)",opening="J5663_opening_decision_v01"),
  counts=dict(rows=len(rows),deferred_part01=sum(r['disposition']=="DEFERRED_J5663" for r in rows),missing_pixels=sum(r['disposition']=="MISSING_PIXELS" for r in rows),corrected_from_cleared_media=0,no_change_proposals=0),
  proposed_cap=dict(takes_per_row=1,total_credits_at_last_known_prices=total,cash_gbp=0,note="Prices are the J4642 posted per-clip credits (Veo 3.1 Lite 5, Omni 1.2 Flash 24); re-read displayed price before any Chief cap."),
  rows=rows)
json.dump(out,open(W+"ROW_DISPOSITION_v01.json","w"),indent=1)
print(out['counts'],out['proposed_cap'])
from collections import Counter; print(Counter((r['original_model'],r['disposition']) for r in rows))
