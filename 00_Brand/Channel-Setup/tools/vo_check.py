#!/usr/bin/env python3
"""VO check — run on every narration take before Ben listens (STUDIO_PLAYBOOK.md §4).

Written 27 Sep 2026 from the HOS 004 VO rounds. Checks one audio file (a part or the whole
film) against the locked master script:

  FAIL  a spoken word is missing or added (after number/spelling normalisation; decimals, percent,
        currency, degrees and day-month dates match their written forms on both sides, J6032)
  FAIL  speech mean outside −19 to −28 dB, or peak above −1 dB
  FAIL  a silence longer than 1.5 s (part joins in a full listen file are reported, not failed)
  FAIL  endpoint incomplete (truncated MP3/WAV frames), last word missing/chopped, or high-level chop (> −18 dB last 10 ms)
  warn  pace under 145 words a minute (the v01 take ran ~140 wpm and 8:58 for 1,283 words)
  warn  endpoint last 10 ms RMS above −25 dB (flags for review; replaces retired ≥150 ms < −45 dB raw decay gate)
  info  duration, pace, loudness, native 10 ms endpoint metrics (stride 1), J2286 qsin delivery rule, and first-minute timings

Usage
  python3 vo_check.py <audio> --script <…/01_Script/<slug>_script_master_vNN.md> [--part 1] [--compare-wav <wav>] [--json]

--part N checks only that part's lines (Part 01 = everything before "## PART 02").
Without --part the whole script is used (for the all-parts listen file).

Needs ffmpeg/ffprobe. The word check needs `pip install faster-whisper` (downloads the
small.en model once). It listens to the audio; the text that was *sent* to ElevenLabs (an
align/timestamps JSON) never counts. If the word check can't run (faster-whisper missing, or
the PyAV crash on Python 3.14), the take FAILS: use `vo_check_py312.sh` (5 Oct 2026).
It cannot judge warmth or delivery: Ben still listens.
Exit code 0 = PASS, 1 = FAIL, 2 = tool error.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))
import vo_endpoint  # noqa: E402

MEAN_MIN, MEAN_MAX = -28.0, -19.0
PEAK_MAX = -1.0
SILENCE_DB, SILENCE_FAIL_S = -45, 1.5
WPM_WARN = 145

# Words a transcriber writes differently from the script. Cardinal numbers are dropped
# from both sides before the diff; ordinal words are retained after digit normalisation.
ALIASES = {"thompson": "thomson", "thompson's": "thomson's", "center": "centre", "st": "saint",
           "lyle": "lyell", "lyle's": "lyell's", "bedder": "better",
           "beta": "bethe", "beta's": "bethe's",
           "dimitri": "dmitri", "vandenbroek": "van den broek", "vandenbroek's": "van den broek's",
           "schoolteacher": "school teacher", "p": "pea", "pee": "pea", "dmitry": "dmitri", "leiden": "leyden"}
# The transcriber writes US spellings; the script is UK (008 Part 02: traveling, color).
ALIASES |= {us: uk for uk, us in (
    ("colour", "color"), ("colours", "colors"), ("coloured", "colored"), ("favour", "favor"),
    ("favourite", "favorite"), ("honour", "honor"), ("labour", "labor"), ("neighbour", "neighbor"),
    ("neighbours", "neighbors"), ("behaviour", "behavior"), ("humour", "humor"), ("rumour", "rumor"),
    ("vapour", "vapor"), ("harbour", "harbor"), ("armour", "armor"), ("splendour", "splendor"),
    ("travelling", "traveling"), ("travelled", "traveled"), ("traveller", "traveler"),
    ("travellers", "travelers"), ("modelled", "modeled"), ("labelled", "labeled"), ("signalled", "signaled"),
    ("grey", "gray"), ("theatre", "theater"), ("centre", "center"), ("metre", "meter"), ("metres", "meters"),
    ("fibre", "fiber"), ("litre", "liter"), ("sceptic", "skeptic"), ("sceptical", "skeptical"),
    ("mould", "mold"), ("plough", "plow"), ("jewellery", "jewelry"), ("aluminium", "aluminum"),
    ("sulphur", "sulfur"), ("defence", "defense"), ("offence", "offense"), ("programme", "program"),
    ("analyse", "analyze"), ("analysed", "analyzed"), ("realise", "realize"), ("realised", "realized"),
    ("recognise", "recognize"), ("recognised", "recognized"), ("organise", "organize"),
    ("organised", "organized"), ("apologise", "apologize"), ("criticise", "criticize"))}
NUMBER_WORDS = set(("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
                    "fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty "
                    "ninety hundred thousand oh").split())
# Whisper writes "the sixteen-hundreds" as "1600s"; drop both spellings.
NUMBER_WORDS |= {w + "s" for w in ("hundred", "thousand")}
# "the seventeen-forties" is heard as "1740s" (008 Part 02, 7 Oct 2026).
NUMBER_WORDS |= set("teens twenties thirties forties fifties sixties seventies eighties nineties".split())
NUMERAL = re.compile(r"^\d+s?$")
ORDINAL = re.compile(r"^(\d+)(?:st|nd|rd|th)$")
ORDINAL_SMALL = ("zeroth first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth "
                 "thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth").split()
ORDINAL_TENS = "twentieth thirtieth fortieth fiftieth sixtieth seventieth eightieth ninetieth".split()
ORDINAL_SCALES = ((10**12, "trillionth"), (10**9, "billionth"), (10**6, "millionth"),
                  (1000, "thousandth"), (100, "hundredth"))
ORDINAL_WORDS = set(ORDINAL_SMALL + ORDINAL_TENS + [word for _, word in ORDINAL_SCALES])


def ordinal_tail(word: str) -> str:
    """Keep the ordinal word: 23rd -> third (cardinal 'twenty' is already ignored).

    Unlike cardinals, retain ordinals on both sides so 'second' as a time unit,
    or a missing 'first', still participates in the word check.
    """
    match = ORDINAL.fullmatch(word)
    if not match:
        return word
    number = int(match[1])
    for scale, name in ORDINAL_SCALES:
        if number >= scale:
            if number % scale == 0:
                return name
            number %= scale
    if number < 20:
        return ORDINAL_SMALL[number]
    return ORDINAL_SMALL[number % 10] if number % 10 else ORDINAL_TENS[number // 10 - 2]


def run(cmd: list[str]) -> str:
    return subprocess.run(cmd, check=True, capture_output=True, text=True, errors="replace").stderr


def probe_duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         check=True, capture_output=True, text=True).stdout
    return float(out.strip())


def loudness(path: Path) -> tuple[float, float]:
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"])
    mean = float(re.search(r"mean_volume: (-?[\d.]+)", err).group(1))
    peak = float(re.search(r"max_volume: (-?[\d.]+)", err).group(1))
    return mean, peak


def silences(path: Path) -> list[tuple[float, float]]:
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af",
               f"silencedetect=n={SILENCE_DB}dB:d=1.0", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    lens = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", err)]
    return list(zip(starts, lens))


def script_lines(script: Path, part: int | None) -> list[str]:
    text = script.read_text(encoding="utf-8")
    if part:
        chunks = re.split(r"^## PART \d+.*$", text, flags=re.M)
        # chunks[0] is the title block; chunk N is part N
        text = chunks[part] if part < len(chunks) else ""
    lines = []
    for l in text.splitlines():
        if re.fullmatch(r"\s*(-{3,}|\*{3,}|_{3,})\s*", l):
            break  # everything after a horizontal rule (FACT_NOTES claims, sources) is notes, not spoken
        if l.strip() and not re.match(r"\s*(#|\[|<!--|\|)", l):
            lines.append(l)
    return lines


MONTHS = set("january february march april may june july august september october november december".split())
MONTH_ABBR = {"jan": "january", "feb": "february", "mar": "march", "apr": "april", "jun": "june", "jul": "july",
              "aug": "august", "sep": "september", "sept": "september", "oct": "october", "nov": "november",
              "dec": "december"}
CURRENCY = (("$", "dollars"), ("£", "pounds"), ("€", "euros"))
SCALE_WORDS = r"(?:\s*(?:thousand|million|billion|trillion)\b)?"


def written_numbers(text: str) -> str:
    """Spell out the written forms a transcriber uses so both sides keep the same words (J6032).

    $200,000 -> 200000 dollars, 90% -> 90 percent, 1.8 -> 1 point 8, 270°F -> 270 degrees fahrenheit.
    Cardinal digits themselves are still dropped later by norm(), exactly as before.
    """
    # The transcriber's word tokens arrive space-joined: "$200 ,000", "1 .8".
    text = re.sub(r"(?<=\d)\s?,(?=\d{3}\b)", "", text)  # 200,000 -> 200000
    for sign, word in CURRENCY:
        text = re.sub(re.escape(sign) + r"\s?(\d+(?:\.\d+)?" + SCALE_WORDS + ")", rf"\1 {word}", text, flags=re.I)
    text = re.sub(r"(\d)\s?%", r"\1 percent", text)
    text = re.sub(r"\bper\s+cent\b", "percent", text, flags=re.I)
    text = re.sub(r"(\d)\s?°\s?F\b", r"\1 degrees Fahrenheit", text)
    text = re.sub(r"(\d)\s?°\s?C\b", r"\1 degrees Celsius", text)
    text = re.sub(r"(\d)\s?°", r"\1 degrees", text)
    text = re.sub(r"(\d)\s?\.(?=\d)", r"\1 point ", text)  # 1.8 -> 1 point 8 ("one point eight")
    # 3rd September -> 3 September (a day-month date; canonical_dates() then writes 'the third of september')
    text = re.sub(r"\b(\d{1,2})(?:st|nd|rd|th)(?=,?\s+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b)",
                  r"\1", text, flags=re.I)
    return text


def _day_ordinal(piece: str) -> str | None:
    """A day of the month written as digits (3, 25) becomes its ordinal tail; None if not a day."""
    if re.fullmatch(r"\d{1,2}", piece) and 1 <= int(piece) <= 31:
        return ordinal_tail(f"{int(piece)}th")
    return None


def canonical_dates(pieces: list[str]) -> list[str]:
    """Write every day-month date as 'the <ordinal> of <month>' (J6032).

    'the third of September', 'September 3rd', 'September 3' and '3 September' all become
    'the third of september'; 'the twenty-fifth of May' keeps its 'twenty' (dropped later as a
    cardinal). Only the 'the' and 'of' that belong to the date are supplied; the ordinal and
    the month are always kept, so a missing or wrong one still differs.
    """
    p = [MONTH_ABBR.get(x, x) for x in pieces]
    out: list[str] = []
    i = 0
    while i < len(p):
        # [the] [cardinal words] ORDINAL of MONTH
        j = i + 1 if p[i] == "the" else i
        k = j
        while k < len(p) and p[k] in NUMBER_WORDS:
            k += 1
        if k + 2 < len(p) and p[k] in ORDINAL_WORDS and p[k + 1] == "of" and p[k + 2] in MONTHS:
            out += ["the"] + p[j:k + 1] + ["of", p[k + 2]]
            i = k + 3
            continue
        # digit day then month: 3 September
        day = _day_ordinal(p[i])
        if day and i + 1 < len(p) and p[i + 1] in MONTHS:
            out += ["the", day, "of", p[i + 1]]
            i += 2
            continue
        # month [the] day: September 3 / September 3rd / May the 25th
        if p[i] in MONTHS:
            j = i + 2 if i + 1 < len(p) and p[i + 1] == "the" else i + 1
            if j < len(p):
                day = _day_ordinal(p[j])
                k = j
                while day is None and k < len(p) and p[k] in NUMBER_WORDS:
                    k += 1
                if day:
                    out += ["the", day, "of", p[i]]
                    i = j + 1
                    continue
                # 'May the twenty-fifth' (a bare 'May second' may be the time unit: leave it alone)
                if k < len(p) and p[k] in ORDINAL_WORDS and (k > j or j > i + 1 or p[k] != "second"):
                    out += ["the"] + p[j:k + 1] + ["of", p[i]]
                    i = k + 1
                    continue
        out.append(p[i])
        i += 1
    return out


def norm(text: str) -> list[str]:
    text = written_numbers(text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()  # Röntgen -> Rontgen
    text = text.lower().replace("’", "'").replace("**", "")
    words = re.sub(r"[^a-z0-9' -]+", " ", text).replace("-", " ").split()
    pieces = canonical_dates([ordinal_tail(p.strip("'")) for w in words for p in ALIASES.get(w, w).split()])
    is_num = [bool(NUMERAL.match(p)) or p in NUMBER_WORDS for p in pieces]
    number_context = [is_num[i] or p in ORDINAL_WORDS for i, p in enumerate(pieces)]
    out: list[str] = []
    for i, piece in enumerate(pieces):
        if not piece or is_num[i]:
            continue
        nxt = i + 1 < len(pieces) and number_context[i + 1]
        # "a hundred and sixty-nine" is heard as "169": drop the "a"/"and" that only belong to the number.
        if piece in ("a", "an") and nxt:
            continue
        if piece == "and" and nxt and i > 0 and is_num[i - 1]:
            continue
        out.append(piece)
    return out


ASR_MODEL = "faster-whisper small.en"


def transcribe(path: Path):
    """Words heard in the audio, or an error string if the word check can't run."""
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        return "faster-whisper is not installed"
    try:
        model = WhisperModel("small.en", device="cpu", compute_type="int8")
        segs, _ = model.transcribe(str(path), word_timestamps=True)
        return [(round(w.start, 2), round(w.end, 2), w.word.strip()) for s in segs for w in s.words]
    except TypeError as exc:  # PyAV 19 on Python 3.14: open() got 'metadata_errors'
        return f"transcription crashed ({exc})" 


def _word_start_text(item) -> tuple[float, str]:
    """Accept either (start, word) or (start, end, word) tuples."""
    if len(item) == 3:
        return item[0], item[2]
    return item[0], item[1]


def _last_word_info(words) -> dict | None:
    if not words:
        return None
    item = words[-1]
    if len(item) == 3:
        start_s, end_s, text = item
        return {
            "word": text,
            "start_s": round(float(start_s), 3),
            "end_s": round(float(end_s), 3),
            "duration_s": round(float(end_s) - float(start_s), 3),
        }
    start_s, text = item
    return {"word": text, "start_s": round(float(start_s), 3)}


def recheck_window(path: Path, start: float, length: float) -> list[str] | None:
    """Transcribe just [start, start+length] and return its normalised words."""
    import tempfile
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        return None
    with tempfile.TemporaryDirectory() as td:
        clip = Path(td) / "clip.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.2f}", "-t", f"{length:.2f}", "-i", str(path), str(clip)],
                       check=True)
        segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(str(clip))
        return norm(" ".join(s.text for s in segs))


def contains_in_order(haystack: list[str], needle: list[str]) -> bool:
    it = iter(haystack)
    return all(any(w == h for h in it) for w in needle)


def first_time(words, phrase: str) -> float | None:
    p = norm(phrase)[:3]
    seq = [(t, norm(w)) for t, w in (_word_start_text(item) for item in words)]
    flat = [(t, x) for t, ws in seq for x in ws]
    for i in range(len(flat) - len(p) + 1):
        if [flat[i + j][1] for j in range(len(p))] == p:
            return flat[i][0]
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("audio", type=Path)
    ap.add_argument("--script", type=Path, required=True)
    ap.add_argument("--part", type=int, default=None)
    ap.add_argument("--compare-wav", type=Path, default=None,
                    help="Optional paired 48 kHz stereo WAV measured separately from native MP3")
    ap.add_argument("--json", action="store_true")
    ns = ap.parse_args()

    res: dict = {"file": str(ns.audio), "part": ns.part, "fails": [], "warns": []}
    dur = probe_duration(ns.audio)
    mean, peak = loudness(ns.audio)
    res.update(duration_s=round(dur, 2), duration=f"{int(dur // 60)}:{dur % 60:05.2f}", mean_db=mean, peak_db=peak)
    if not (MEAN_MIN <= mean <= MEAN_MAX):
        res["fails"].append(f"speech mean {mean} dB outside {MEAN_MIN} to {MEAN_MAX} dB")
    if peak > PEAK_MAX:
        res["fails"].append(f"peak {peak} dB above {PEAK_MAX} dB")
    long_gaps = [(round(s, 2), round(l, 2)) for s, l in silences(ns.audio)]
    res["pauses_over_1s"] = long_gaps
    for s, l in long_gaps:
        if l > SILENCE_FAIL_S:
            msg = f"silence {l}s at {int(s // 60)}:{s % 60:05.2f}"
            (res["warns"] if ns.part is None else res["fails"]).append(msg + (" (part join?)" if ns.part is None else ""))

    lines = script_lines(ns.script, ns.part)
    script_words = norm(" ".join(lines))
    words = transcribe(ns.audio)
    last_word: dict | None = None
    expected_last_word: str | None = None
    if isinstance(words, str):
        # No PASS without listening to the audio (Ben, 4 Oct 2026: align JSON only proves
        # what was sent; 007 Part 03 dropped a clause that the align file still held).
        res["fails"].append(f"word check did not run: {words}. Run vo_check_py312.sh")
        res["asr"] = None
    else:
        res["asr"] = ASR_MODEL
        heard = norm(" ".join(_word_start_text(item)[1] for item in words))
        last_word = _last_word_info(words)
        raw_script_tokens = re.findall(r"[A-Za-z0-9'-]+", " ".join(lines))
        raw_last_is_num = bool(raw_script_tokens and not norm(raw_script_tokens[-1]))
        if last_word and not norm(last_word["word"]) and raw_last_is_num:
            expected_last_word = None
        else:
            expected_last_word = script_words[-1] if script_words else None
        res["script_words"], res["heard_words"] = len(script_words), len(heard)
        spoken = len(re.findall(r"[A-Za-z0-9']+", " ".join(lines)))
        res["wpm"] = round(spoken / (dur / 60))
        if res["wpm"] < WPM_WARN:
            res["warns"].append(f"pace {res['wpm']} wpm (< {WPM_WARN}); expect a long film — see STUDIO_PLAYBOOK.md §4 speed")
        diffs = []
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, script_words, heard, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            where = _word_start_text(words[min(b1, len(words) - 1)])[0] if words else 0
            a, b = "".join(script_words[a1:a2]), "".join(heard[b1:b2])
            alike = op == "replace" and difflib.SequenceMatcher(None, a, b).ratio() >= 0.7
            diffs.append({"at": f"{int(where // 60)}:{where % 60:05.2f}", "op": op, "sounds_alike": alike,
                          "script": " ".join(script_words[max(a1 - 3, 0):a2 + 3]),
                          "heard": " ".join(heard[max(b1 - 3, 0):b2 + 3])})
        # A long transcription sometimes skips a stretch it heard fine. Before reporting a
        # missing run of 4+ words, re-transcribe a 40 s window around it and look again.
        kept = []
        for d, (op, a1, a2, b1, b2) in zip(diffs, [o for o in difflib.SequenceMatcher(None, script_words, heard, autojunk=False).get_opcodes() if o[0] != "equal"]):
            if (a2 - a1) - (b2 - b1) >= 4:
                where = _word_start_text(words[min(b1, len(words) - 1)])[0]
                start = max(where - 10.0, 0.0)
                clip = recheck_window(ns.audio, start, 40.0)
                span = script_words[a1:a2]
                if clip is not None and contains_in_order(clip, span):
                    res["warns"].append(f"re-checked {d['at']}: '{' '.join(span)}' is present (the full-file transcription skipped it)")
                    continue
            kept.append(d)
        diffs = kept
        res["word_diffs"] = diffs
        for d in diffs:
            msg = f"{d['op']} at ~{d['at']}: script '{d['script']}' / heard '{d['heard']}'"
            if d["sounds_alike"]:
                res["warns"].append(msg + " — sounds alike (likely the transcriber); listen")
            else:
                res["fails"].append(msg + " — listen, then regenerate that sentence alone if real")
        if ns.part in (None, 1):
            questions = [l for l in lines if "?" in l]
            marks = {}
            if questions:
                q = questions[1] if len(questions) > 1 else questions[0]
                marks["title_question"] = first_time(words, q.split("?")[0].split(".")[-1])
            by_end = next((l for l in lines if l.lower().startswith("by the end")), None)
            if by_end:
                marks["promise"] = first_time(words, by_end)
            because = next((l for l in lines if l.lower().startswith("because")), None)
            if because:
                marks["stakes"] = first_time(words, because)
            res["first_minute"] = marks

    # Raw endpoint check (J5705 / J5709): native decode, every 10 ms frame (stride 1),
    # file/frame completeness, last word present with plausible duration, no high-level chop.
    ep_metrics = vo_endpoint.measure_audio_endpoint(ns.audio)
    ep_gate = vo_endpoint.evaluate_endpoint_gate(
        ep_metrics,
        last_word=last_word,
        expected_last_word=expected_last_word,
        normalise_fn=norm,
    )
    res["endpoint"] = {**ep_metrics, "last_word": last_word, "gate": ep_gate}
    res["fails"].extend(ep_gate["fails"])
    res["warns"].extend(ep_gate["warns"])
    if ns.compare_wav is not None:
        wav_metrics = vo_endpoint.measure_audio_endpoint(ns.compare_wav)
        wav_gate = vo_endpoint.evaluate_endpoint_gate(
            wav_metrics,
            last_word=last_word,
            expected_last_word=expected_last_word,
            normalise_fn=norm,
        )
        res["compare_wav_endpoint"] = {**wav_metrics, "last_word": last_word, "gate": wav_gate}
        res["endpoint_rms_diff_db"] = round(ep_metrics["last_10ms_rms_db"] - wav_metrics["last_10ms_rms_db"], 2)
        res["fails"].extend(f"compare-wav: {m}" for m in wav_gate["fails"])
        res["warns"].extend(f"compare-wav: {m}" for m in wav_gate["warns"])

    res["verdict"] = "FAIL" if res["fails"] else "PASS"
    if ns.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"{res['verdict']}  {ns.audio.name}  {res['duration']}  mean {mean} dB  peak {peak} dB"
              + (f"  {res.get('wpm')} wpm" if "wpm" in res else ""))
        if res.get("first_minute"):
            print("   first minute: " + "  ".join(f"{k} {v}s" for k, v in res["first_minute"].items()))
        ep = res.get("endpoint")
        if ep:
            print(
                f"   endpoint ({ep['sample_rate']}Hz {ep['channels']}ch): "
                f"last_10ms {ep['last_10ms_rms_db']} dB  complete={ep['completeness']['complete']}  "
                f"verdict={ep['gate']['verdict']}"
            )
        for x in res["fails"]:
            print(f"   FAIL  {x}")
        for x in res["warns"]:
            print(f"   warn  {x}")
    return 1 if res["fails"] else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        sys.stderr.write(f"tool error: {exc}\n")
        raise SystemExit(2)
