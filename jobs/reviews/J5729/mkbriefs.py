import json, hashlib
B=json.load(open('/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json')); by={r['row_id']:r for r in B['rows']}
G=json.load(open('/Users/benjaminoats/_desk/J5717/GEOMETRY_v01.json'))['rows']
OLD_SQ=("Squire-type ether inhaler per Wellcome L0057829 geometry (museum copy of the 1846 type): a pear-shaped glass upper chamber visibly packed with pale natural sponge, "
 "a brass cap with a small brass side tap, seated on a wide conical glass flask, a black flexible rubber tube running from the chamber to a dark wooden mouthpiece.")
NEW_SQ=("Squire-type ether inhaler per Wellcome L0057829 geometry (museum copy of the 1846 type), standing about knee-to-waist height on the small table, built in three stacked parts. "
 "TOP: a dark turned-wood cap with a tall urn-shaped finial; from the side of this cap, just above the rim of the glass, a short dark cylindrical side fitting sticks straight out horizontally with a small knob on its end. This is the only side fitting at the top. "
 "MIDDLE: a clear glass pear-shaped chamber, rounded and widest at the top just under the cap, tapering downward to a narrow glass neck, visibly stuffed with brown-gold natural sponge. "
 "The chamber's narrow neck plugs straight down into the narrow top neck of the flask; this glass-to-glass joint is plain, with no tap, no fitting and no tube attached to it. "
 "BOTTOM: a wide clear glass flask shaped like a bell, broad flat base flaring out from a narrow top neck. Low on one side of this flask, close to its base, a separate short horizontal neck with metal collars sticks out; "
 "the chunky dark wooden saddle-shaped mouthpiece is fitted on that lower neck, resting on the table, and the black flexible rubber tube starts beside it at that lower neck, loops wide around the outside of the flask and rises back over the flask's shoulder. "
 "No tube or tap leaves the sponge chamber or the joint between chamber and flask; no brass tap with a spout.")
G_LISTON=G['P4:09b']['clause']
cut=G_LISTON.index('Squire inhaler geometry')
LISTON_ONLY=G_LISTON[:cut].strip()
TAIL=G_LISTON[G_LISTON.index('Inhaler in the foreground'):].strip()
p4=by['P4:09b']['prompt_v03']; assert OLD_SQ in p4
p4=p4.replace(OLD_SQ, NEW_SQ)+' '+LISTON_ONLY+' '+TAIL
P5_EXTRA=("The dining table in front of him holds only white dinner plates, cut-glass decanters, wine glasses and the brass oil lamp: there are no papers, no letters, no notes, no books, no cards and no documents anywhere on the table or in the foreground. "
 "The walls carry only plain dark framed paintings.")
p5=by['P5:04b']['prompt_v03']+' '+G['P5:04b']['clause']+' '+P5_EXTRA
rows=[]
for rid,brief,fix,refs in (('P4:09b',p4,'Squire geometry rewritten as one literal clause replacing the contradictory v03 + J5717 geometry clauses: top-cap side fitting, tapered pear chamber, plain chamber/flask joint, separate lower-flask hose neck with mouthpiece; Liston spec unchanged; sponge/glass/air clear.',['liston_L0012831 21abd4773153fa7703eff3a82ebbd76b8ce4480b650621be7b9bdaf0f0e7c575','squire_L0057829 3adae8ba8aed9bd5175019a5058a6b943fc4b35ff661e85e1dbd7968b0cf0665']),
                         ('P5:04b',p5,'All foreground paper and books removed (table holds only plates, decanters, glasses, lamp); Simpson v03 spec and J5717 geometry clause unchanged.',G['P5:04b']['refs'])):
    brief=' '.join(brief.split()); assert 'Explorer' not in brief
    rows.append(dict(row_id=rid,j5717_fix=fix,geometry_refs=refs,prompt_v03_sha256=hashlib.sha256(by[rid]['prompt_v03'].encode()).hexdigest(),brief=brief,brief_sha256=hashlib.sha256(brief.encode()).hexdigest()))
out=dict(job='J5729',author='claudecode (producer)',review='OWB jobs/reviews/J5717 STILL_DECISIONS.json + REVIEW.md',bindings='~/_desk/J5717/BINDINGS_v03_f6866ed.json',
 basis='Full literal v03 prompt per row; P4:09b contradictory Squire clauses replaced (not appended) after reading the hash-verified cached L0057829 photograph; P5:04b adds a no-paper table clause. No archive pixels attached.',rows=rows)
open('/Users/benjaminoats/_desk/J5729/BRIEFS_v01.json','w').write(json.dumps(out,indent=1)+'\n')
for r in rows: print(r['row_id'],len(r['brief']),r['brief_sha256'][:12]); print(r['brief'][-900:]); print()
