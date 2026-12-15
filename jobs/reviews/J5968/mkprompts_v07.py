#!/usr/bin/env python3
"""J5968: PROMPTS_v07.json for HOS 011 P4:09a ONLY. Preparation correction ordered by Chief ruling J5962 (FIX).
Preparation only: 0 Creates, 0 Flow attachments, 0 credits, GBP 0.

Portable: every input is repository-relative or an explicit argument; nothing reads a private scratch folder.
  python3 jobs/reviews/J5968/mkprompts_v07.py --nas-root "<.../011_Surgery-Before-Anaesthesia/04_Generated-Clips>" \
      [--v06 jobs/reviews/J5959/PROMPTS_v06.json] [--out jobs/reviews/J5968/PROMPTS_v07.json] [--check]
--check rebuilds in memory and asserts the output file already on disk is byte-identical (writes nothing).

Built from the J5959 v06 manifest (sha pinned). Only two text changes, both exact J5962 wording:
  C2: suffix first sentence replaced; the other two sentences of 15a9bea3 kept byte-for-byte.
  C5: one sentence inserted immediately before "Build it from the top down."
Continuity lock ca602071 (C1) is re-derived from f64f0247 by the recorded substitutions and asserted, not copied."""
import argparse, hashlib, json, re, sys
from pathlib import Path

H = lambda b: hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
REPO = Path(__file__).resolve().parents[3]
ap = argparse.ArgumentParser()
ap.add_argument('--nas-root', required=True, type=Path)
ap.add_argument('--v06', type=Path, default=REPO / 'jobs/reviews/J5959/PROMPTS_v06.json')
ap.add_argument('--out', type=Path, default=REPO / 'jobs/reviews/J5968/PROMPTS_v07.json')
ap.add_argument('--check', action='store_true')
a = ap.parse_args()

raw = a.v06.read_bytes()
assert H(raw) == '67144adc065d588e7ae0436c2ea9a8589f43d4d655340f191338de62e2d3800f', 'v06 manifest hash'
V6 = json.loads(raw); r6 = V6['rows'][0]
assert r6['row_id'] == 'P4:09a' and len(V6['rows']) == 1
P6 = r6['prompt']; assert H(P6) == r6['prompt_sha256'] == '5000e347392d59f4459a8e6eddc2ab72d908a9ae2ba23f1d157f9db430d6ac92'
LOCK = r6['guided_style_lock_reference']; assert H(LOCK) == 'f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929'
SUFFIX_OLD = r6['chief_suffix']; assert H(SUFFIX_OLD) == '15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6'
HL = V6['unchanged_house_lines']; LANDSCAPE, LOOK, CORE_TAIL, HARD_REJECT = HL['landscape'], HL['look'], HL['core_tail'], HL['hard_reject']
assert H('\n'.join([r6['continuity_lock'], LANDSCAPE, LOOK, r6['brief'] + CORE_TAIL, HARD_REJECT])) == \
    r6['resolved_full_prompt_sha256'] == 'da8675fc92d1f285f84a5008da4d91122f161f9ed436863d8bb6086714ab89fc'

# --- C1 (accepted): continuity lock re-derived, not copied ---
SUBS = [(s['old'], s['new']) for s in r6['continuity_lock_substitutions']]; assert len(SUBS) == 3
LOCK_C = LOCK
for old, new in SUBS:
    assert LOCK_C.count(old) == 1, old
    LOCK_C = LOCK_C.replace(old, new)
back = LOCK_C
for old, new in reversed(SUBS):
    assert back.count(new) == 1, new
    back = back.replace(new, old)
assert H(back) == H(LOCK)
assert LOCK_C == r6['continuity_lock'] and H(LOCK_C) == 'ca602071d87d9735df9ccaac3054ef6bb64b052a462bcbe25b732376c9960bbe'

# --- C2: exact J5962 replacement of the suffix's first sentence ---
S1_OLD = 'The supplied schematic specifies placement and contact only.'
S1_NEW = "The supplied schematic specifies camera framing only; image 1 specifies the figures' pose and contact."
assert SUFFIX_OLD.startswith(S1_OLD + ' ')
REST = SUFFIX_OLD[len(S1_OLD):]                      # ' ' + sentences 2 and 3, byte-for-byte
assert REST == ' Rebuild every shape as a finished premium 3D cartoon scene in the supplied house style. Do not reproduce ' \
               'schematic lines, red or blue markings, circles, axes, borders, stick figures or flat diagram fills.'
SUFFIX = S1_NEW + REST
assert SUFFIX.endswith(REST) and 'placement and contact' not in SUFFIX

# --- C5: exact J5962 sentence inserted immediately before "Build it from the top down." ---
C5 = 'Image 1 controls the two figures; the capital below the slab must follow the explicit octagonal, flat-sided specification below.'
ANCHOR = 'Build it from the top down.'
assert P6.count(ANCHOR) == 1 and P6.count(' ' + ANCHOR) == 1
PROMPT = P6.replace(' ' + ANCHOR, ' ' + C5 + ' ' + ANCHOR)
assert PROMPT.replace(C5 + ' ', '', 1) == P6, 'prompt changed beyond the C5 insertion'
assert PROMPT.index(C5) + len(C5) + 1 == PROMPT.index(ANCHOR)

# --- C4 (accepted) and capital/slab spec (C5) still asserted ---
for bad in ["knees wide apart", "never on the viewer", "not mirrored", "knees are never level", "man's raised right knee",
            "man's left", "man's right", "elbow"]:
    assert bad not in PROMPT, bad
for k in ["SAME Ether Monument sculpture shown in image 1", "slopes LOW", "open blue sky above that low thigh", "HIGHEST point",
          "behind the youth's ribcage and hanging arm", "touching it", "octagonal in plan", "figure-8", "cut-off corners",
          "underside visible", "out of the bottom of the frame", "No inscriptions.", "oak-leaf", "autumn leaves"]:
    assert k in PROMPT, k

BRIEF = ' '.join((PROMPT + ' ' + SUFFIX).split())
FULL = '\n'.join([LOCK_C, LANDSCAPE, LOOK, BRIEF + CORE_TAIL, HARD_REJECT])
assert SUFFIX in FULL and LOCK_C in FULL and LOCK not in FULL and SUFFIX_OLD not in FULL and FULL.startswith('THREE ATTACHED IMAGES.')
assert 'Explorer' not in FULL and '[EXPLORER]' not in FULL
slot_refs = re.findall(r'[Ii]mages? \d(?: and \d)?', FULL)
assert all(s in ('image 1', 'Image 1', 'image 2', 'Image 2', 'image 3', 'Image 3') for s in slot_refs), slot_refs
assert 'schematic' in SUFFIX and 'image 3' not in SUFFIX   # "supplied schematic" can only mean slot 3 (the only schematic)

# --- inputs: same three files, same order, re-hashed from the NAS root given on the command line ---
INPUTS = [dict(i) for i in r6['attachment_order']]
assert [(i['slot'], i['sha256'][:8]) for i in INPUTS] == [(1, 'f622d648'), (2, 'cdb8b421'), (3, 'e20b07f6')]
for i in INPUTS:
    p = a.nas_root / i['file']; b = p.read_bytes()
    assert H(b) == i['sha256'], i['file']; assert len(b) == i['bytes'], i['file']
BANNED = ['fd8b27fd', '5d43fec6', 'c1b1d304', 'a26cf759', 'a97f61e8', '311fe7b8']
assert not any(i['sha256'].startswith(x) for i in INPUTS for x in BANNED)

row = dict(row_id='P4:09a', proposed_output='P4_09a_still_v07.png', n_images=3, exact_ref_count=True, detail_prefix='THREE ATTACHED IMAGES',
  attachment_order=INPUTS, image_slot_references_in_sent_text=slot_refs,
  prompt=PROMPT, prompt_sha256=H(PROMPT), prompt_v06_sha256=H(P6),
  prompt_change=dict(kind='insert (J5962 C5, exact wording)', inserted_sentence=C5, inserted_immediately_before=ANCHOR),
  suffix=SUFFIX, suffix_sha256=H(SUFFIX), suffix_is_verbatim_j5737=False,
  suffix_reference_j5737=SUFFIX_OLD, suffix_reference_j5737_sha256=H(SUFFIX_OLD),
  suffix_change=dict(kind='first sentence replaced (J5962 C2, exact wording); sentences 2 and 3 byte-for-byte from 15a9bea3',
                     old_first_sentence=S1_OLD, new_first_sentence=S1_NEW, unchanged_tail=REST, unchanged_tail_sha256=H(REST)),
  brief=BRIEF, brief_sha256=H(BRIEF), brief_v06_sha256=H(r6['brief']),
  guided_style_lock_reference=LOCK, guided_style_lock_sha256=H(LOCK), guided_style_lock_sent_literally=False,
  continuity_lock=LOCK_C, continuity_lock_sha256=H(LOCK_C), continuity_lock_substitutions=r6['continuity_lock_substitutions'],
  continuity_lock_derivation='J5962 C1 accepted: f64f0247 with the three substitutions, each old clause found exactly once; reverse re-hashes to f64f0247 (asserted)',
  resolved_full_prompt=FULL, resolved_full_prompt_sha256=H(FULL), resolved_full_prompt_v06_sha256=r6['resolved_full_prompt_sha256'],
  resolved_layout="continuity_lock \\n landscape \\n look \\n (prompt + ' ' + suffix, whitespace-collapsed) + core_tail \\n hard_reject")
doc = dict(job='J5968', producer='claudecode',
  status='PROPOSED v07 prep correction - P4:09a ONLY - for independent non-producer Chief review; 0 Creates; no Flow attachment or generation authorised',
  ruling='J5962 FIX (codex, elected acting Chief, 15 Dec 2026) on J5959 draft PR #1116 at 3bd346fa',
  revises='jobs/reviews/J5959/PROMPTS_v06.json (sha256 67144adc, kept unchanged as evidence)',
  excluded_rows=V6['excluded_rows'], never_attach=V6['never_attach'], unchanged_house_lines=HL, rows=[row])
out = (json.dumps(doc, indent=1, ensure_ascii=False) + '\n').encode()
if a.check:
    assert a.out.read_bytes() == out, 'on-disk manifest differs from rebuild'; print('CHECK OK')
else:
    a.out.write_bytes(out)
print('PROMPTS_v07.json', H(out)); print('prompt', H(PROMPT)); print('suffix', H(SUFFIX)); print('brief', H(BRIEF))
print('full', H(FULL)); print('lock_c', H(LOCK_C)); print('slot refs', len(slot_refs), slot_refs); print(len(FULL), 'chars')
