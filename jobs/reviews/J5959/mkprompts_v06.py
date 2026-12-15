#!/usr/bin/env python3
"""J5959: PROMPTS_v06.json for HOS 011 P4:09a ONLY (proposed v07 still). Preparation only: 0 Creates, 0 credits, GBP 0.
Chief ruling J5956 (HOS PR #1115 c47d43ce): subject-continuity close-up from accepted P4:08a v05 (f622d648).
Order: 1 accepted P4:08a v05 (subject/pose authority), 2 04_sunny_window_v01 (house finish), 3 P4_09a_guide_clean_v05 (framing only).
guided_style_lock f64f0247 cannot be sent literally with this order (it calls images 1 AND 2 look-only, and makes image 3 the
shape/contact authority). The sent lock is derived by three exact, once-only substitutions; the script proves the reverse
substitution re-hashes to f64f0247 and records every changed clause for the Chief. J5737 suffix 15a9bea3 is sent verbatim."""
import hashlib, json
from pathlib import Path
H = lambda b: hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
J = Path('/Users/benjaminoats/_desk/J5959')
NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips')

V05 = json.load(open('/Users/benjaminoats/_desk/J5959/PROMPTS_v05.json'))
assert H(open('/Users/benjaminoats/_desk/J5959/PROMPTS_v05.json', 'rb').read()) == '1048a7f4651836ca8e75a5afeff3c87351bbf893af4320da87aba248d880ba55'
r5 = V05['rows'][0]; assert r5['row_id'] == 'P4:09a' and r5['prompt_sha256'] == 'f2bf628237d3bc96b9037bb308f4969eda8a487e4e69389fc903afa63ca7ab77'

LOCK = V05['guided_style_lock']; SUFFIX = V05['chief_suffix_verbatim']
assert H(LOCK) == 'f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929'
assert H(SUFFIX) == '15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6'
BR = V05['base_route_unchanged']
LANDSCAPE, LOOK, CORE_TAIL, HARD_REJECT = BR['landscape'], BR['look'], BR['core_tail'], BR['hard_reject']

# --- continuity lock: three exact substitutions of f64f0247 (each old clause must occur exactly once) ---
SUBS = [
 ("Images 1 and 2 are house-style references only: match their premium",
  "Image 1 is the accepted wide shot of this same monument: it is the authority for the sculpture itself, its pose, its "
  "proportions and which parts touch; this shot is a closer view of exactly that sculpture. Image 2 is a house-style "
  "reference only: match its premium"),
 ("Use images 1 and 2 for look only; do not copy their objects or layout.",
  "Use image 2 for look only; do not copy its objects or layout."),
 ("it is the placement, shape and contact schematic for this shot. Follow image 3 for where each object sits, its outline "
  "shape, its proportions and which parts touch; do not take any colour, line or drawing style from image 3.",
  "it is the camera-framing schematic for this shot. Follow image 3 only for the camera crop and where the top of the "
  "monument sits in the frame; do not take any colour, line, drawing style, figure shape or pose from image 3. Where image 3 "
  "and image 1 differ about the figures, follow image 1."),
]
LOCK_C = LOCK
for old, new in SUBS:
    assert LOCK_C.count(old) == 1, old
    LOCK_C = LOCK_C.replace(old, new)
back = LOCK_C
for old, new in reversed(SUBS):
    assert back.count(new) == 1, new
    back = back.replace(new, old)
assert H(back) == H(LOCK), 'continuity lock is not an exact substitution of f64f0247'
assert LOCK_C.startswith('THREE ATTACHED IMAGES.')

# --- row prompt v06: capital/shaft/slab text reused verbatim from v05; group rewritten as continuity of image 1 ---
P5 = r5['prompt']
SLAB_ON = P5[P5.index('2) A flat grey slab'):]           # slab, capital, shaft, column bans, 'No inscriptions.' verbatim
assert SLAB_ON.endswith('No inscriptions.') and 'octagonal in plan' in SLAB_ON and 'figure-8' in SLAB_ON
OPEN = ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, no text, no letters, no numbers, no "
        "watermark, 16:9. Option B: a CLOSER shot of the SAME Ether Monument sculpture shown in image 1, now from a low angle "
        "looking up at the top of the monument against blue sky, autumn leaves on branches in the corners. Keep the sculpture "
        "exactly as image 1 shows it: the same two carved figures, the same pose, the same facing and the same proportions; only "
        "the camera moves closer and lower. Render it as a premium stylised 3D cartoon stone carving from an animated film: "
        "softly simplified rounded forms, smooth matte grey stone; not a photograph. Build it from the top down. ")
GROUP = ("1) Crowning group, as in image 1, one compact pyramid shape: a bearded man in a wrapped turban and a loose robe sits "
         "on the slab facing us and holds a limp youth. On the viewer's left his thigh slopes LOW and down to the slab's "
         "front-left cut-off corner, where that knee and the robe over it rest at slab level, with open blue sky above that low "
         "thigh and his hip. On the viewer's right his robe drapes over his raised knee, the HIGHEST point of his lap, a rounded "
         "draped peak rising directly behind the youth's ribcage and hanging arm, the robe falling over the slab's right edge. "
         "A limp, nearly nude youth with "
         "short curly hair KNEELS on the slab in front of the man, between that low thigh on the viewer's left and the raised knee on the viewer's right, "
         "at the centre of the group: his knees on the slab at the centre, torso upright but sagging back against the man's "
         "chest, head tipped back toward the viewer's right, his head joined to his neck and shoulders in one continuous line, "
         "one arm hanging straight down in front of the raised knee on the viewer's right. The man looks down; one of his hands "
         "presses a small cloth flat against the youth's chest, touching it, and his other hand supports the youth's shoulder, "
         "touching it. The youth never reclines sideways, his legs are never folded across the slab, nobody stands, no hand "
         "floating in the air. ")
PROMPT = OPEN + GROUP + SLAB_ON
for bad in ["knees wide apart", "never on the viewer's left", "never on the viewer", "not mirrored", "knees are never level",
            "man's raised right knee", "man's left", "man's right"]:
    assert bad not in PROMPT, bad
for k in ["SAME Ether Monument sculpture shown in image 1", "slopes LOW", "open blue sky above that low thigh", "HIGHEST point",
          "behind the youth's ribcage and hanging arm", "touching it", "octagonal in plan", "figure-8", "cut-off corners",
          "underside visible", "out of the bottom of the frame", "No inscriptions."]:
    assert k in PROMPT, k
BRIEF = ' '.join((PROMPT + ' ' + SUFFIX).split())
FULL = '\n'.join([LOCK_C, LANDSCAPE, LOOK, BRIEF + CORE_TAIL, HARD_REJECT])
assert SUFFIX in FULL and LOCK_C in FULL and LOCK not in FULL and FULL.startswith('THREE ATTACHED IMAGES.')
assert '[EXPLORER]' not in FULL and 'Explorer' not in FULL
# every image-slot reference in the sent text, in order (checked against the attachment order below)
import re
slot_refs = re.findall(r'[Ii]mages? \d(?: and \d)?', FULL)

INPUTS = [
 dict(slot=1, file='J5931_guided_stills_v05/P4_08a_still_v05.png', sha256='f622d64899afce7b2501bc3a002ecec1cdfce372f8f079a9dff3ae9f6bd13294',
      role='accepted P4:08a v05 (KEEP_START_ONLY, reusable_as_input, J5931): subject and pose authority; same sculpture, pose, facing, proportions, capital, slab, shaft'),
 dict(slot=2, file='_style_refs/04_sunny_window_v01.jpg', sha256='cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45',
      role='house finish, look only'),
 dict(slot=3, file='J5932_geometry_guides_v05/P4_09a_guide_clean_v05.png', sha256='e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578',
      role='clean zero-lettering guide: camera framing only (low-angle crop, monument top placement, shaft out of bottom edge, leaves in corners); not pose authority'),
]
for i in INPUTS:
    p = NAS / i['file']; assert H(p.read_bytes()) == i['sha256'], i['file']; i['bytes'] = p.stat().st_size
NEVER = ['P4_09a_still_v04.png fd8b27fd', 'P4_09a_still_v05.png 5d43fec6', 'P4_09a_still_v06.png c1b1d304',
         'P4_09a_guide_v05.png a26cf759 (labelled) and every other labelled guide', 'any archive photograph (incl. DSC04197 a97f61e8)',
         '10_mint_jar_v01.jpg 311fe7b8 (dropped from this row by the J5956 order; not a ban, a scope note)']
BANNED = ['fd8b27fd', '5d43fec6', 'c1b1d304', 'a26cf759', 'a97f61e8', '311fe7b8']
assert not any(i['sha256'].startswith(b) for i in INPUTS for b in BANNED)

row = dict(row_id='P4:09a', proposed_output='P4_09a_still_v07.png', n_images=3, exact_ref_count=True, detail_prefix='THREE ATTACHED IMAGES',
  attachment_order=INPUTS, image_slot_references_in_sent_text=slot_refs,
  prompt=PROMPT, prompt_sha256=H(PROMPT), prompt_v05_sha256=r5['prompt_sha256'],
  chief_suffix=SUFFIX, chief_suffix_sha256=H(SUFFIX), brief=BRIEF, brief_sha256=H(BRIEF),
  guided_style_lock_reference=LOCK, guided_style_lock_sha256=H(LOCK), guided_style_lock_sent_literally=False,
  continuity_lock=LOCK_C, continuity_lock_sha256=H(LOCK_C),
  continuity_lock_substitutions=[dict(old=o, new=n) for o, n in SUBS],
  continuity_lock_derivation='f64f0247 with the three substitutions above, each old clause found exactly once; applying them in reverse re-hashes to f64f0247 (asserted)',
  resolved_full_prompt=FULL, resolved_full_prompt_sha256=H(FULL),
  resolved_layout="continuity_lock \\n landscape \\n look \\n (prompt + ' ' + chief_suffix, whitespace-collapsed) + core_tail \\n hard_reject")
doc = dict(job='J5959', producer='claudecode', status='PROPOSED v06 - P4:09a ONLY - for independent non-producer Chief review; 0 Creates; no Flow attachment or generation authorised',
  ruling='HOS jobs/reviews/J5953/CHIEF_RULING.md + STILL_DECISION.json (J5956, codex elected acting Chief, HOS PR #1115 c47d43ce; review #1114 540ea30b)',
  revises='J5932 PROMPTS_v05.json (sha256 1048a7f4, producer PR #1113 head 257e360e) for row P4:09a only',
  excluded_rows={'P5:07b': 'v04 5f9d1ba7 ACCEPTED', 'P4:08a': 'v05 f622d648 ACCEPTED (used read-only as image 1)', 'P5:15a': 'v05 a7c33f14 ACCEPTED'},
  never_attach=NEVER, unchanged_house_lines=dict(landscape=LANDSCAPE, look=LOOK, core_tail=CORE_TAIL, hard_reject=HARD_REJECT),
  rows=[row])
out = json.dumps(doc, indent=1, ensure_ascii=False) + '\n'
(J / 'PROMPTS_v06.json').write_text(out)
print('PROMPTS_v06.json', H(out.encode())); print('prompt', H(PROMPT)); print('full', H(FULL)); print('lock_c', H(LOCK_C))
print('slot refs', slot_refs); print(len(FULL), 'chars')
