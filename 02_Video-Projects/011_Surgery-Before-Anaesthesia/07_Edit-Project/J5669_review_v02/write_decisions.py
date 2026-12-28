"""Serialize the reviewer's recorded visual findings; does not infer visual verdicts."""
from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent; E=O.parent
read=lambda p:json.loads(p.read_text())
write=lambda n,d:(O/n).write_text(json.dumps(d,indent=2)+'\n')
plan=read(O/'RESOLVED_REVIEW_PLAN.json'); rows={r['row_id']:r for r in plan['rows']}; old=read(E/'J5669_review_v01/ROW_DECISIONS.json')
notes={
'P4:07a':'KEEP bounded stills/tools: approved v08 interpolated clean-span edit, half-second sheet and adjacent end frames inspected; previous magenta paper defect absent in those samples. Motion finding belongs to J7231, not this reviewer.',
'P4:08a':'KEEP: real Moulton stereoview shows Gothic fountain and basin with legible baked credit. No invented plinth. New PD source is recorded in J7177 manifest.',
'P5:04b':'KEEP scene continuity: this unchanged black-bow/bare-chin Simpson now matches the two replacement shots. External label clearance is separately FIX F08.',
'P5:05a':'KEEP: Simpson and both colleagues match the preceding scene and next shot; all three remain visible in both authorized still-push crops. CHLOROFORM is clear of heads in the sampled composite.',
'P5:05b':'KEEP: same three men and costumes; both crops retain all three slumped faces. Authorized still push has sufficient native/grid coverage.'}
for r in old['rows']:
 if 'original_row_id' in r:
  r['note']='Retired original preserved under J5663. Supersession only; new opening remains FIX for F01 smoke and F08 label clearance.';continue
 rid=r['row_id']; n=rows[rid];r.update(sha256=n['media']['sha256'],path=n['media']['path'],source_window_s=n['media']['source_window_s'],timeline_s=[n['in_s'],n['out_s']])
 if rid in notes:r.update(verdict='KEEP',fix_ids=[],note=notes[rid],basis='28 Dec replacement/relevant continuity stills, full-size samples and independent file/decode/frame checks. No native motion or audio claim.')
 else:r['basis']='26 Dec J5669 v01 sampled visual finding carried forward after exact source hash/window equality reverified on 28 Dec; not a claim to have freshly watched motion. Final cue review is separate.'
old.pop('fixes');old['prior_review']='../J5669_review_v01/REVIEW.md';old['overall']='FIX';old['note']='38 original scope dispositions. Bounded scene KEEP does not waive separately listed F08 cue collisions.'
write('ROW_DECISIONS.json',old)
fix_cues={('P1:06','SPEED'),('P3:06a','16 October 1846'),('P4:04a','A month after'),('P5:04b','Next year, Edinburgh'),('P5:06b','1853'),('P5:11a','ANAESTHETIST')}
cs=[]
for r in read(O/'EVIDENCE_INDEX.json'):
 for c in r['cue_frames']:
  c['media_sha256']=rows[r['row_id']]['media']['sha256'];bad=(r['row_id'],c['cue']['text']) in fix_cues
  c['verdict']='FIX' if bad else 'KEEP';c['finding_id']='F08' if bad else None
  c['note']='Glyphs overlap the subject head/hair/cap in this full-size combined sample; reposition the overlay without changing words/timing.' if bad else 'Combined sample inspected; no new blocking label/credit collision at this sampled instant. Does not assess unsampled transitions or accept underlying scene.'
  cs.append(c)
write('CUE_DECISIONS.json',{'basis':'75 newly extracted combined cue samples inspected in nine 640px-per-tile overview sheets; six head-clearance findings and monument checked full-size. All events independently checked for interval overlap.','samples':cs})
findings=[{'id':'F01','verdict':'FIX','row_id':'P1:01','sha256':rows['P1:01']['media']['sha256'],'source_window_s':[0,4.2],'timeline_s':[0,4.2],'continuity_subfinding':'KEEP: chosen bare-upper-lip Morton and pale-shirt adult Abbott in upright red chair now match later scene.','finding':'White smoke-like curl above globe visible at native f24 and f48; a distinct plume at f72, f96 and f100. This violates the approved clear-air editorial constraint. Sunlit room dust is not the blocking finding.','repair':'Return a clear-air exact-window source preserving character, apparatus, 4.20 seconds and first-image milestone. No paint patch, unapproved freeze/stretch, generation or credit authorized by this review. Chief scopes the repair.','evidence':'/Volumes/MiniWork/scratch/j5669-evidence-v02/P1_01_native_detail.jpg'},
{'id':'F08','verdict':'FIX','finding':'External labels overlap subject heads/hair/cap in six full-size combined samples. SPEED is new collateral from replacement P1:06; five other placements were missed by v01 and are explicitly corrected here.','rule':'studio/RULES.md Teach on screen: text stays off the hero object; cards never cover picture explaining the line.','repair':'Move these six overlays to clear negative space, retaining exact text, timing, readability and one-label rule. Recheck beginning/middle/end and adjacent cut frames, including both sides of SPEED across P1:05/P1:06. No plate remint required for this layout repair.','samples':[{'row_id':c['row_id'],'text':c['cue']['text'],'cue_s':[c['cue']['in_s'],c['cue']['out_s']],'review_time_s':c['time'],'affected_row_overlap_s':[max(rows[c['row_id']]['in_s'],c['cue']['in_s']),min(rows[c['row_id']]['out_s'],c['cue']['out_s'])],'sha256':c['media_sha256'],'evidence':c['path']} for c in cs if c['verdict']=='FIX']}]
write('FINDINGS.json',{'overall':'FIX','reviewer':'codex','independent_non_producer':True,'findings':findings,'original_findings_closed_in_scope':{'F02':'Character identity KEEP; F08 still affects combined SPEED cue.','F03':'KEEP continuity across corrected trio.','F04':'KEEP archive replacement.','F05':'KEEP bounded stills/tools, approved slow retime, native motion conclusion attributed to J7231.','F06':'KEEP dropped card; no active No claimant named cue.','F07':'KEEP MONUMENT below mat, readable and separate from credits.'}})
# Hash review images for reproducible sample identity, with no media in git.
root=Path('/Volumes/MiniWork/scratch/j5669-evidence-v02')
write('REVIEW_IMAGE_HASHES.json',{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.glob('*')) if p.is_file()})
