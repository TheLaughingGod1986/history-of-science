"""J6868: map ASR word times onto the locked v03 script words -> WORD_TIMINGS.json + CHAPTER_TIMINGS.json (HOS 136 natural v03).
Script text is the spelling of record; times come from faster-whisper (may run 0.15-0.4 s early, J4773). Not a listening claim."""
import sys, json, re, difflib, hashlib, pathlib
film = pathlib.Path(sys.argv[1]); asr = json.load(open(sys.argv[2])); out = pathlib.Path(sys.argv[3])
scr = film/'01_Script/trinity_test_explained_script_master_v03.md'
assert hashlib.sha256(scr.read_bytes()).hexdigest() == '0e4702c4186a659b4449a97f9854367e901a84191ac424e8ec920cf3b55ec5cb'
DUR = [92.96, 142.16, 136.73, 146.545, 82.37]; GAP = 0.7
starts = [0.0]
for d in DUR[:-1]: starts.append(round(starts[-1] + d + GAP, 3))
parts = [{'part': i+1, 'start_s': starts[i], 'end_s': round(starts[i]+DUR[i], 3), 'duration_s': DUR[i]} for i in range(5)]
total = round(parts[-1]['end_s'], 3); assert abs(total - 603.565) < 1e-3, total
# spoken lines: not headers, not [..] directions, not blank
sw = []  # (word, part)
part = 0
for line in scr.read_text().splitlines():
    s = line.strip()
    if s.startswith('## PART'): part += 1; continue
    if not s or s.startswith('#') or s.startswith('[') or s.startswith('---') or s.startswith('>') or s.startswith('|'): continue
    if part == 0: continue
    for w in s.replace('—', ' ').replace('–', ' ').split():
        if re.search(r'[A-Za-z0-9]', w): sw.append((w, part))
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
A = asr['words']; a_n = [norm(w['text']) for w in A]; s_n = [norm(w) for w, _ in sw]
sm = difflib.SequenceMatcher(None, s_n, a_n, autojunk=False)
t = [None]*len(sw)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(i2-i1): t[i1+k] = (A[j1+k]['start'], A[j1+k]['end'], 'asr')
    elif op == 'replace' and j2 > j1:  # spread the ASR span over the script words
        a0, a1 = A[j1]['start'], A[j2-1]['end']; n = i2-i1
        for k in range(n): t[i1+k] = (round(a0+(a1-a0)*k/n, 3), round(a0+(a1-a0)*(k+1)/n, 3), 'asr_span')
matched = sum(1 for x in t if x and x[2] == 'asr')
# interpolate runs of script words with no ASR: spread them evenly between the neighbours
i = 0
while i < len(t):
    if t[i] is None:
        j = i
        while j < len(t) and t[j] is None: j += 1
        p = t[i-1][1] if i else 0.0; q = t[j][0] if j < len(t) else p
        n = j - i
        if i and q - p < 0.15*n:  # ASR stretched the word before over the missed words: give it 0.25 s and spread the rest
            a0 = t[i-1][0]; p = min(q, a0 + 0.25); t[i-1] = (a0, p, t[i-1][2] + '_trimmed')
        for k in range(n): t[i+k] = (round(p+(q-p)*k/n, 3), round(p+(q-p)*(k+1)/n, 3), 'interpolated')
        i = j
    else: i += 1
# RMS overrides (J6868 10 ms scan, speech > -45 dB): ASR dropped these words and mistimed their neighbour
RMS_FIX = {('So', 365.48): [('So', 363.42, 363.7), ('Oppenheimer', 363.7, 364.4), ('and', 364.4, 364.6), ('his', 364.6, 364.85), ('test', 364.85, 365.12), ('directors', 365.16, 365.85)],
           ('the', 523.86): [('the', 523.65, 523.91), ('vaporised', 523.99, 524.26)]}
for i in range(len(t)):
    key = (sw[i][0], t[i][0])
    if key in RMS_FIX:
        for k, (w_, a_, b_) in enumerate(RMS_FIX[key]):
            assert norm(sw[i+k][0]) == norm(w_), (sw[i+k], w_); t[i+k] = (a_, b_, 'rms_scan')
words = []
for (w, p), (a, b, src) in zip(sw, t):
    pt = parts[p-1]
    words.append({'text': w, 'start': round(a, 3), 'end': round(b, 3), 'part': p, 'source': src})
# every word inside its own part
bad = [(w['text'], w['start'], w['part']) for w in words if not (parts[w['part']-1]['start_s']-0.5 <= w['start'] <= parts[w['part']-1]['end_s']+0.5)]
out.mkdir(parents=True, exist_ok=True)
json.dump({'provenance': __doc__.strip(), 'script': '01_Script/trinity_test_explained_script_master_v03.md', 'script_sha256': '0e4702c4186a659b4449a97f9854367e901a84191ac424e8ec920cf3b55ec5cb',
           'wav': asr['wav'], 'wav_sha256': asr['wav_sha256'], 'duration_s': total, 'script_words': len(words), 'asr_words': len(A),
           'matched_exact': matched, 'by_source': {s: sum(1 for w in words if w['source'] == s) for s in ('asr', 'asr_span', 'interpolated', 'asr_trimmed', 'rms_scan')},
           'words_outside_their_part': bad, 'words': words}, open(out/'WORD_TIMINGS.json', 'w'), indent=1)
json.dump({'wav': asr['wav'], 'wav_sha256': asr['wav_sha256'], 'gap_s': GAP, 'duration_s': total, 'parts': parts}, open(out/'CHAPTER_TIMINGS.json', 'w'), indent=1)
print(len(words), 'script words;', len(A), 'asr;', matched, 'exact;', 'outside part:', bad[:5])
