#!/usr/bin/env python3
"""J5969 exact oak correction only; portable offline rebuild, never opens Flow."""
import argparse, copy, hashlib, json
from pathlib import Path
H = lambda v: hashlib.sha256(v if isinstance(v, bytes) else v.encode()).hexdigest()
HERE = Path(__file__).resolve().parent
V07 = HERE.parent / 'J5968/PROMPTS_v07.json'
OLD = 'autumn leaves on branches in the corners'
NEW = 'autumn oak leaves on branches in the corners'

def build(nas_root):
    raw = V07.read_bytes()
    assert H(raw) == 'df2e70614b11f8550161f1becc58372d8c6850a16f453c9ec1fe225c03e3c0e2'
    old = json.loads(raw); doc = copy.deepcopy(old); r = doc['rows'][0]
    assert len(doc['rows']) == 1 and r['row_id'] == 'P4:09a'
    for key in ('prompt', 'brief', 'resolved_full_prompt'):
        text = r[key]
        assert text.count(OLD) == 1 and NEW not in text
        r[key] = text.replace(OLD, NEW)
        assert r[key].replace(NEW, OLD) == text
        assert H(text) == r[key + '_sha256']
        r[key + '_v07_sha256'] = H(text)
        r[key + '_sha256'] = H(r[key])
    r['prompt_change'] = dict(kind='single reversible replacement (J5969)', old=OLD, new=NEW)
    # Preparation revision is v08; proposed future still name remains v07. No still exists.
    r['resolved_full_prompt_v07_sha256'] = old['rows'][0]['resolved_full_prompt_sha256']
    for item in r['attachment_order']:
        b = (nas_root / item['file']).read_bytes()
        assert H(b) == item['sha256'] and len(b) == item['bytes'], item['file']
    for key in ('suffix', 'continuity_lock', 'attachment_order'):
        assert r[key] == old['rows'][0][key]
    assert doc['unchanged_house_lines'] == old['unchanged_house_lines']
    doc.update(job='J5972', producer='codex', status='OFFLINE PREPARATION ONLY; no attachments, Create or live arming authorised',
               ruling='J5969 exact oak correction and offline guarded driver preparation',
               revises='jobs/reviews/J5968/PROMPTS_v07.json; preserved unchanged')
    return (json.dumps(doc, indent=1, ensure_ascii=False) + '\n').encode()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--nas-root', required=True, type=Path)
    ap.add_argument('--out', type=Path, default=HERE / 'PROMPTS_v08.json'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args(); raw = build(a.nas_root)
    if a.check: assert a.out.read_bytes() == raw; print('CHECK OK')
    else: a.out.write_bytes(raw)
    print('manifest', H(raw))
    for k in ('prompt','brief','resolved_full_prompt','suffix','continuity_lock'):
        print(k, json.loads(raw)['rows'][0][k + '_sha256'])
if __name__ == '__main__': main()
