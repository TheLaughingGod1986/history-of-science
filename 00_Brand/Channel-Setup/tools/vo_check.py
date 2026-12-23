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
    numbers() then turns every digit run and number-word run into its value on both sides.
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


SMALL_VALUES = {w: n for n, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen".split())}
SMALL_VALUES["nought"] = 0
TENS_VALUES = {w: 10 * n for n, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)}
SCALE_VALUES = {"hundred": 100, "thousand": 10**3, "million": 10**6, "billion": 10**9, "trillion": 10**12}
ORDINAL_VALUES = {w: n for n, w in enumerate(ORDINAL_SMALL)}
ORDINAL_VALUES.update({w: 10 * n for n, w in enumerate(ORDINAL_TENS, 2)})
ORDINAL_VALUES.update({w: n for n, w in ORDINAL_SCALES})
DIGITS = re.compile(r"^(\d+)(s|st|nd|rd|th)?$")


def ordinal_suffix(n: int) -> str:
    return "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")


def _number_word(piece: str) -> tuple[str, int, str] | None:
    """(kind, value, suffix) for one number word: kind is small, tens, scale; suffix '', 's' or 'th'."""
    for suffix, table in (("", SMALL_VALUES), ("", TENS_VALUES), ("", SCALE_VALUES), ("th", ORDINAL_VALUES)):
        if piece in table:
            value = table[piece]
            kind = "scale" if value >= 100 and value in SCALE_VALUES.values() else "tens" if value >= 20 else "small"
            return kind, value, suffix
    if piece.endswith("ies") and piece[:-3] + "y" in TENS_VALUES:  # forties
        return "tens", TENS_VALUES[piece[:-3] + "y"], "s"
    if piece.endswith("s") and piece[:-1] in SCALE_VALUES:  # hundreds, thousands
        return "scale", SCALE_VALUES[piece[:-1]], "s"
    return None


def _is_number_piece(piece: str) -> bool:
    return bool(DIGITS.match(piece)) or _number_word(piece) is not None


class _Number:
    """One spoken or written number, built word by word: 'two hundred and seventy' -> 270."""

    def __init__(self, digits: bool):
        self.digits, self.total, self.low, self.last, self.scale = digits, 0, 0, None, None
        self.suffix, self.oh = "", False

    @property
    def value(self) -> int:
        return self.total + self.low

    def accepts(self, kind: str, value: int) -> bool:
        if self.suffix:
            return False  # an ordinal or plural ends the number
        if self.last is None:
            return True
        if kind == "small" and value < 10:
            return (self.last == "tens" and self.low % 10 == 0) or (self.last == "scale" and self.low % 100 == 0)
        if kind in ("small", "tens"):  # a teen or a tens word
            return self.last == "scale" and self.low % 100 == 0
        if value == 100:
            return self.last in ("small", "tens") and 0 < self.low < 100
        return (self.low > 0 or self.last == "scale") and (self.scale is None or value < self.scale)

    def add(self, kind: str, value: int, suffix: str) -> None:
        if value == 100:
            self.low = (self.low or 1) * 100
        elif kind == "scale":
            self.total += (self.low or 1) * value
            self.low, self.scale = 0, value
        else:
            self.low += value
        self.last = "scale" if kind == "scale" else kind
        self.suffix = suffix

    def text(self) -> str:
        n = self.value
        return f"{n}{ordinal_suffix(n)}" if self.suffix == "th" else f"{n}{self.suffix}"


def _year_pair(a: "_Number", b: "_Number") -> bool:
    """'nineteen twenty-eight' = 1928, 'nineteen oh five' = 1905, 'seventeen forties' = 1740s."""
    if a.digits or b.digits or a.suffix or a.scale or a.low >= 100 or not 10 <= a.value <= 99:
        return False
    return b.oh or (b.scale is None and b.low < 100 and (b.value >= 10 or b.suffix == "s"))


def numbers(pieces: list[str]) -> list[str | _Number]:
    """Collapse every run of number words or digits into its value (J6032, J6244 FIX).

    Both sides keep the number itself: 'one point eight' and '1.8' are both '1 point 8', so a missing
    'eight' still differs; 'the twenty-fifth' and '25th' are both '25th', so 5 and 25 differ.
    The 'a'/'and' that only belong to a number ('a hundred and sixty-nine' = 169) are dropped.
    """
    out: list[str | _Number] = []
    i = 0
    while i < len(pieces):
        p = pieces[i]
        nxt = pieces[i + 1] if i + 1 < len(pieces) else ""
        cur = out[-1] if out and isinstance(out[-1], _Number) else None
        if p in ("a", "an") and nxt and _is_number_piece(nxt):
            i += 1  # 'a hundred' = 100, 'a second' = second
            continue
        if p == "and" and cur is not None and nxt and _is_number_piece(nxt) and not cur.digits and not cur.suffix:
            i += 1
            continue
        if p == "oh" and cur is not None and nxt in SMALL_VALUES and 0 < SMALL_VALUES[nxt] < 10:
            num = _Number(False)
            num.add("small", SMALL_VALUES[nxt], "")
            num.oh = True
            out.append(num)
            i += 2
            continue
        m = DIGITS.match(p)
        if m:
            num = _Number(True)
            num.low, num.last = int(m[1]), "small"
            num.suffix = "th" if m[2] in ("st", "nd", "rd", "th") else (m[2] or "")
            out.append(num)
            i += 1
            continue
        word = _number_word(p)
        if word is None:
            out.append(p)
            i += 1
            continue
        kind, value, suffix = word
        if cur is not None and cur.digits and kind == "scale" and not cur.suffix and cur.scale is None:
            cur.digits = False  # '2 million', '200 thousand'
        if cur is not None and not cur.digits and cur.accepts(kind, value):
            cur.add(kind, value, suffix)
        else:
            num = _Number(False)
            num.add(kind, value, suffix)
            out.append(num)
        i += 1
    merged: list[str | _Number] = []
    for item in out:
        prev = merged[-1] if merged else None
        if isinstance(item, _Number) and isinstance(prev, _Number) and _year_pair(prev, item):
            prev.total, prev.low = 0, prev.value * 100 + item.value
            prev.suffix, prev.scale, prev.last = item.suffix, None, "year"
            continue
        merged.append(item)
    return merged


def _day(item) -> _Number | None:
    return item if isinstance(item, _Number) and 1 <= item.value <= 31 and item.suffix in ("", "th") else None


def canonical_dates(items: list) -> list[str]:
    """Write every day-month date as 'the <Nth> of <month>' with the full day (J6032, J6244 FIX).

    'the third of September', 'September 3rd', 'September 3' and '3 September' all become
    'the 3rd of september'; 'the twenty-fifth of May' becomes 'the 25th of may' and never
    equals 'the 5th of may'. A spoken ordinal straight after 'may' or 'march' with no 'the'
    is not read as a date ('We may first inspect'): only digits ('May 25') are.
    """
    p = [MONTH_ABBR.get(x, x) if isinstance(x, str) else x for x in items]
    out: list = []
    i = 0
    while i < len(p):
        x = p[i]
        # [the] ORDINAL of MONTH
        j = i + 1 if x == "the" else i
        d = _day(p[j]) if j < len(p) else None
        if d and d.suffix == "th" and j + 2 < len(p) and p[j + 1] == "of" and p[j + 2] in MONTHS:
            out += ["the", f"{d.value}{ordinal_suffix(d.value)}", "of", p[j + 2]]
            i = j + 3
            continue
        # digit day then month: 3 September, 3rd September
        d = _day(x)
        if d and d.digits and i + 1 < len(p) and p[i + 1] in MONTHS:
            out += ["the", f"{d.value}{ordinal_suffix(d.value)}", "of", p[i + 1]]
            i += 2
            continue
        # MONTH [the] DAY: September 3, September 3rd, May the 25th, May the twenty-fifth
        if isinstance(x, str) and x in MONTHS:
            the = i + 1 < len(p) and p[i + 1] == "the"
            j = i + 2 if the else i + 1
            d = _day(p[j]) if j < len(p) else None
            if d and (d.digits or (d.suffix == "th" and (the or x not in ("may", "march")))):
                out += ["the", f"{d.value}{ordinal_suffix(d.value)}", "of", x]
                i = j + 1
                continue
        out.append(x.text() if isinstance(x, _Number) else x)
        i += 1
    return out


def norm(text: str) -> list[str]:
    text = written_numbers(text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()  # Röntgen -> Rontgen
    text = text.lower().replace("’", "'").replace("**", "")
    # J6751: colloquial hundreds, before hyphens/punctuation are discarded.
    # A comma or sentence boundary deliberately cannot join two separate numbers.
    unit = r"(?:one|two|three|four|five|six|seven|eight|nine)"
    tens = r"(?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)"
    short = rf"(?<![\w-])({unit})[ -]+({tens}(?:[ -]+{unit})?|oh[ -]+{unit})(?![\w-])"

    def short_value(match):
        head, tail = match.groups()
        parts = tail.replace("-", " ").split()
        value = sum(SMALL_VALUES.get(w, TENS_VALUES.get(w, 0)) for w in parts)
        return str(SMALL_VALUES[head] * 100 + value)

    def bounded_short_value(match):
        # Do not take a suffix/prefix out of a larger spoken number or ordinal.
        before = re.search(r"([a-z]+)[ -]+$", text[:match.start()])
        after = re.match(r"[ -]+([a-z]+)", text[match.end():])
        if (before and before[1] in NUMBER_WORDS) or (
                after and (after[1] in NUMBER_WORDS or after[1] in ORDINAL_WORDS)):
            return match[0]
        return short_value(match)

    text = re.sub(short, bounded_short_value, text)
    words = re.sub(r"[^a-z0-9' -]+", " ", text).replace("-", " ").split()
    pieces = [p.strip("'") for w in words for p in ALIASES.get(w, w).split()]
    return [p for p in canonical_dates(numbers([p for p in pieces if p])) if p]


def number_values(tokens: list[str]) -> list[str]:
    """The number and date values in normalised tokens, in order (1928, 25th, 200000, 1920s, ...)."""
    return [t for t in tokens if any(c.isdigit() for c in t)]


def is_number_text(text: str) -> bool:
    """True if every word of text is a number (the endpoint check allows a number for the last word)."""
    toks = norm(text)
    return bool(toks) and all(DIGITS.match(t) for t in toks)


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
        raw_last_is_num = bool(raw_script_tokens and is_number_text(raw_script_tokens[-1]))
        if last_word and is_number_text(last_word["word"]) and raw_last_is_num:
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
            # J6246: a changed or missing number/date value is never "sounds alike" (1928 vs 1929,
            # 25th vs 24th): the >= 0.7 spelling ratio only forgives words with the same values.
            values_differ = number_values(script_words[a1:a2]) != number_values(heard[b1:b2])
            alike = op == "replace" and not values_differ and difflib.SequenceMatcher(None, a, b).ratio() >= 0.7
            diffs.append({"at": f"{int(where // 60)}:{where % 60:05.2f}", "op": op, "sounds_alike": alike,
                          "number_values_differ": values_differ,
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
                if d.get("number_values_differ"):
                    msg += " — number/date value differs"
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
