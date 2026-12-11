#!/usr/bin/env python3
"""One ElevenLabs VO take, the house way. Use this instead of copying a `_generate_*.py` per take.

  # a long, straight from the script master (prose only; a 0.7 s gap at each CHAPTER CARD)
  python3 04_Audio/tools/vo_take.py --script 02_Video-Projects/007_The-First-Vaccine/01_Script/vaccine_script_master_v01.md \
      --out 02_Video-Projects/007_The-First-Vaccine/02_Voiceover --stem hos_007_vo_v01 --order CLAUDE_COMMENT_ID

  # a Short or a pickup line
  python3 04_Audio/tools/vo_take.py --text "Next week: why did Franklin fly a kite in a storm?" \
      --out 02_Video-Projects/008_Lightning-Franklin/02_Voiceover --stem hos_008_pickup_nextweek_v01 --order CLAUDE_COMMENT_ID

  add --dry-run to print the plan and character count and spend nothing.

It always:
- uses the locked voice from `hos_voice.py` (Ben Orbit Narrator, eleven_v3; channel long preset or legacy speed 1.04). There is no voice option.
- calls the API only (never the ElevenLabs website) and makes one take. It refuses if the stem already exists, unless
  you pass --retake with Claude's comment id.
- stops before spending if the pool is under --floor characters (default 0: no floor, Ben 9 Oct 2026).
- runs Scribe and diffs the transcript against the script words.
- writes one `<stem>_TAKE.json` (take, loudness, Scribe diff, vo_check verdict and credits) next to the audio, plus
  `stt/<stem>/`. Audio stays out of git.
- spends only through `el_client`, so `el_guard.py` holds the one-recorder lock, honours the pause file and the
  floor, and writes one ledger line per request to `~/_desk/elevenlabs/ledger.jsonl`. Don't wrap it in another lock.
"""
from __future__ import annotations

import argparse, hashlib, json, re, subprocess, sys, time, unicodedata
from difflib import SequenceMatcher
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
LEDGER = TOOLS.parent / "elevenlabs_ledger.jsonl"
sys.path.insert(0, str(TOOLS))

from hos_voice import MODEL_ID, VOICE_ID, VOICE_NAME, VOICE_SETTINGS  # noqa: E402


from orbit_voice import CHANNEL_LONG_SETTINGS, LEGACY_VOICE_SETTINGS

DEFAULT_CHANNEL = 'hos'

# ---------- pure helpers (tested in test_vo_take.py) ----------

def infer_channel(out: Path, explicit: str | None = None) -> str:
    if explicit:
        return explicit
    parts = {p.lower() for p in out.resolve().parts}
    if parts & {"ww2", "ww2-channel", "field-order-history", "field order history", "foh"}:
        return "ww2"
    if parts & {"history of science", "history-of-science", "hos"}:
        return "hos"
    return DEFAULT_CHANNEL


def select_voice_preset(out: Path, *, script: bool, channel: str,
                        override: str | None = None) -> tuple[str, dict]:
    """Keep an already voiced film on its original pace; explicit overrides win.

    Scan only this film's voice directory, including nested chapter receipts,
    never neighbouring films or the entire media store.
    """
    name = override or ("long" if script else "legacy")
    film_out = out
    for parent in (out, *out.parents):
        if parent.parent.name == "02_Video-Projects":
            film_out = parent
            break
    if script and not override and film_out.exists():
        for path in sorted(film_out.rglob("*_TAKE.json")):
            try:
                take = json.loads(path.read_text())
            except (OSError, ValueError) as err:
                raise ValueError(f"Cannot read existing take {path}; resolve it before recording") from err
            if take.get("sample_preset"):
                continue
            settings = take.get("settings_sent") or take.get("settings") or {}
            # v3 snaps legacy stability 0.34 to 0.5; speed identifies its pace.
            if settings.get("speed") == LEGACY_VOICE_SETTINGS["speed"]:
                name = "legacy"
                break
    settings = LEGACY_VOICE_SETTINGS if name == "legacy" else CHANNEL_LONG_SETTINGS[channel]
    return name, dict(settings)



def spoken_chapters(markdown: str) -> list[dict]:
    """Split a script master into spoken chapters. Keeps prose only: drops headings, [MARKER] lines, table rows and
    comments, and stops at the first `---` rule (the notes and FACT_NOTES claims below it are never spoken).
    A new chapter starts at each [CHAPTER CARD: …]; the text before the first card is the open. Paragraphs are
    joined with a blank line."""
    markdown = re.sub(r"<!--.*?-->", "", markdown, flags=re.S)
    chapters = [{"title": "open", "paras": [[]]}]
    for raw in markdown.splitlines():
        line = raw.strip()
        if re.fullmatch(r"-{3,}|\*{3,}|_{3,}", line):
            break
        card = re.match(r"\[CHAPTER CARD:\s*(.+?)\]\s*$", line)
        if card:
            chapters.append({"title": card.group(1).strip(), "paras": [[]]})
        elif not line or line.startswith(("#", "[", "|")):
            chapters[-1]["paras"].append([])  # markers and blanks end a paragraph
        else:
            chapters[-1]["paras"][-1].append(line)
    out = []
    for ch in chapters:
        text = "\n\n".join(" ".join(p) for p in ch["paras"] if p)
        if text:
            out.append({"title": ch["title"], "text": text})
    return out


def norm_words(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = text.lower().replace("\u2019", "'")
    text = re.sub(r"[^a-z0-9' ]+", " ", text)
    return [w for w in text.split() if w]


def script_diff(script: str, heard: str) -> dict:
    sw, ww = norm_words(script), norm_words(heard)
    ops = SequenceMatcher(None, sw, ww, autojunk=False).get_opcodes()
    equal = sum(i2 - i1 for tag, i1, i2, _, _ in ops if tag == "equal")
    return {
        "script_words": len(sw),
        "scribe_words": len(ww),
        "match_rate_pct": round(100.0 * equal / max(len(sw), 1), 2),
        "exact_match": sw == ww,
        "mismatches": [{"op": t, "script": sw[i1:i2], "scribe": ww[j1:j2]} for t, i1, i2, j1, j2 in ops if t != "equal"],
    }


def verdict(diff: dict, lufs: float | None) -> str:
    """PASS needs ≥95% word match and a non-silent file. Claude still reads the mismatches before Locked."""
    if lufs is None or lufs < -35:
        return "FAIL (silent or near-silent)"
    return "PASS" if diff["exact_match"] or diff["match_rate_pct"] >= 95 else "REVIEW"


def spend_check(remaining: int | None, chars: int, floor: int) -> str | None:
    if remaining is None:
        return None
    if remaining - chars < floor:
        return f"STOP: {remaining} left, this take needs {chars}, floor is {floor}"
    return None


# ---------- audio and API ----------

def ff(*args, **kw):
    return subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True, **kw)


def duration(path: Path) -> float:
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "default=noprint_wrappers=1:nokey=1", str(path)], text=True))


def parse_loudness(err: str) -> dict:
    """ebur128 logs a running `I:` on every frame before its Summary; only the last one is the integrated value."""
    last = lambda rx: (lambda ms: float(ms[-1]) if ms else None)(re.findall(rx, err))
    return {"lufs_integrated": last(r"I:\s+(-?[\d.]+)\s+LUFS"), "mean_volume_db": last(r"mean_volume: (-?[\d.]+)"),
            "max_volume_db": last(r"max_volume: (-?[\d.]+)")}


def loudness(path: Path) -> dict:
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "volumedetect,ebur128",
                          "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
    return parse_loudness(err)


def credits(token, mode):
    from el_client import request
    code, body, _ = request("GET", "/v1/user/subscription", token, mode, accept="application/json", timeout=60)
    if code != 200:
        raise SystemExit(f"subscription check failed {code}")
    d = json.loads(body)
    used, limit = d.get("character_count"), d.get("character_limit")
    return {"used": used, "limit": limit, "remaining": None if used is None or limit is None else limit - used}


def fetch_applied_settings(token, mode, history_item_id: str, *, retries: int = 4, delay_s: float = 2.0) -> dict:
    """Query ElevenLabs /v1/history/{id} to capture the exact settings the API actually applied."""
    if not history_item_id:
        return {}
    from el_client import request
    last_code = None
    for attempt in range(retries):
        code, body, _ = request(
            "GET",
            f"/v1/history/{history_item_id}",
            token,
            mode,
            accept="application/json",
            timeout=60,
        )
        last_code = code
        if code == 200:
            item = json.loads(body)
            chg_from = item.get("character_count_change_from")
            chg_to = item.get("character_count_change_to")
            return {
                "history_item_id": history_item_id,
                "request_id": item.get("request_id"),
                "model_id": item.get("model_id"),
                "output_format": item.get("output_format"),
                "settings": item.get("settings"),
                "character_count_change": None
                if None in (chg_from, chg_to)
                else chg_to - chg_from,
            }
        if code in (400, 404) and attempt + 1 < retries:
            time.sleep(delay_s)
            continue
        break
    return {"history_item_id": history_item_id, "history_fetch_status": last_code}


def speak(token, mode, text: str, dest: Path, voice_settings: dict | None = None) -> dict:
    from el_client import request
    sent = dict(voice_settings if voice_settings is not None else VOICE_SETTINGS)
    code, body, hdrs = request("POST", f"/v1/text-to-speech/{VOICE_ID}", token, mode,
                               data={"text": text, "model_id": MODEL_ID, "voice_settings": sent},
                               query="output_format=mp3_44100_128", accept="audio/mpeg", timeout=600)
    if code != 200:
        raise SystemExit(f"TTS failed {code}: {body[:300]!r}")
    dest.write_bytes(body)
    history_id = hdrs.get("history-item-id") or ""
    applied = fetch_applied_settings(token, mode, history_id) if history_id else {}
    return {
        "settings_sent": sent,
        "history_item_id": history_id or None,
        "request_id": hdrs.get("request-id") or applied.get("request_id"),
        "character_cost_header": hdrs.get("character-cost"),
        "applied_settings": applied.get("settings"),
        "history_char_delta": applied.get("character_count_change"),
        "history_model_id": applied.get("model_id"),
        "history_record": applied or None,
    }


def scribe(token, mode, audio: Path, stt_dir: Path) -> str:
    from el_client import multipart_post
    from transcribe_vo import words_to_srt
    code, body = multipart_post("/v1/speech-to-text", token, mode,
                                fields={"model_id": "scribe_v2", "language_code": "eng",
                                        "timestamps_granularity": "word", "diarize": "false"},
                                files=[("file", audio)], timeout=900)
    if code != 200:
        raise SystemExit(f"Scribe failed {code}: {body[:300]!r}")
    data = json.loads(body)
    stt_dir.mkdir(parents=True, exist_ok=True)
    (stt_dir / "stt_raw.json").write_text(json.dumps(data, indent=2) + "\n")
    (stt_dir / "words.srt").write_text(words_to_srt(data.get("words") or []))
    return (data.get("text") or "").strip()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--script", type=Path, help="script master .md (prose only, chapters at CHAPTER CARD)")
    src.add_argument("--text")
    src.add_argument("--text-file", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--stem", required=True)
    ap.add_argument("--order", action="append", default=[], help="Claude comment id(s) that cleared this take")
    ap.add_argument("--gap", type=float, default=0.7, help="seconds of silence between chapters")
    ap.add_argument("--floor", type=int, default=0)
    ap.add_argument("--retake", metavar="CLAUDE_COMMENT_ID", help="allow replacing an existing stem")
    ap.add_argument("--channel", choices=("owb", "ww2", "hos"), help="channel; otherwise inferred from output path")
    ap.add_argument("--voice-preset", choices=("long", "legacy"), help="explicit pace override")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    channel = infer_channel(a.out, a.channel)
    if channel != "hos":
        ap.error("Use Orbit's vo_take.py for owb or ww2; this copy is HOS only")
    try:
        preset_name, active_settings = select_voice_preset(a.out, script=bool(a.script), channel=channel, override=a.voice_preset)
    except ValueError as err:
        ap.error(str(err))
    if a.script:
        chapters = spoken_chapters(a.script.read_text())
    else:
        chapters = [{"title": "take", "text": (a.text if a.text is not None else a.text_file.read_text()).strip()}]
    full = "\n\n".join(c["text"] for c in chapters)
    if not chapters or not full.strip():
        ap.error("No spoken text found; nothing will be recorded")
    chars = sum(len(c["text"]) for c in chapters)
    print(f"{VOICE_NAME} / {MODEL_ID} / speed {active_settings['speed']} [channel:{channel} preset:{preset_name}]: {len(chapters)} chapter(s), "
          f"{chars} chars, {len(full.split())} words -> {a.out / a.stem}.wav")
    for c in chapters:
        print(f"  {c['title'][:40]:<40} {len(c['text']):>5} chars  {c['text'][:60]!r}")
    if not a.order:
        print("vo_take: give --order <Claude comment id> (the Locked: VO or PASS that cleared this take)", file=sys.stderr)
        return 2
    mp3, wav = a.out / f"{a.stem}.mp3", a.out / f"{a.stem}.wav"
    if (mp3.exists() or wav.exists()) and not a.retake:
        print(f"vo_take: {a.stem} already exists; one take only (pass --retake <Claude id> if cleared)", file=sys.stderr)
        return 2
    if a.dry_run:
        print("dry run: nothing spent")
        return 0

    from el_auth import load_token
    token, mode = load_token(prefer_api_key=True)
    before = credits(token, mode)
    stop = spend_check(before["remaining"], chars, a.floor)
    if stop:
        print(f"vo_take: {stop}", file=sys.stderr)
        return 3

    parts = a.out / "parts" / a.stem
    parts.mkdir(parents=True, exist_ok=True)
    gap = parts / "gap.wav"
    ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(a.gap), "-c:a", "pcm_s16le", str(gap))
    pieces, meta = [], []
    api_calls = []
    for i, c in enumerate(chapters):
        cm, cw = parts / f"ch{i:02d}.mp3", parts / f"ch{i:02d}.wav"
        receipt = parts / f"ch{i:02d}_CALL.json"
        text_sha = hashlib.sha256(c["text"].encode()).hexdigest()
        call_meta = json.loads(receipt.read_text()) if receipt.exists() else None
        cached = cm.exists() and cm.stat().st_size > 10_000
        if cached:
            if call_meta and (call_meta.get("settings_sent") != active_settings or call_meta.get("text_sha256") != text_sha):
                raise SystemExit("Cached chapter has different text or voice settings; use a new stem")
            if not call_meta and active_settings != LEGACY_VOICE_SETTINGS:
                raise SystemExit("Cached chapter has no settings receipt; use legacy or a new stem")
        else:
            call_meta = speak(token, mode, c["text"], cm, voice_settings=active_settings)
            call_meta["text_sha256"] = text_sha
            receipt.write_text(json.dumps(call_meta, indent=2) + "\n")
        if call_meta:
            api_calls.append(call_meta)
        ff("-i", str(cm), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(cw))
        meta.append({"title": c["title"], "chars": len(c["text"]), "duration_s": round(duration(cw), 3)})
        pieces += [cw] + ([gap] if i < len(chapters) - 1 else [])
    (parts / "concat.txt").write_text("".join(f"file '{p.name}'\n" for p in pieces))
    ff("-f", "concat", "-safe", "0", "-i", "concat.txt", "-c:a", "pcm_s16le", str(wav.resolve()), cwd=str(parts))
    ff("-i", str(wav), "-c:a", "libmp3lame", "-b:a", "128k", str(mp3))

    heard = scribe(token, mode, mp3, a.out / "stt" / a.stem)
    diff = script_diff(full, heard)
    loud = loudness(wav)
    time.sleep(4)
    after = credits(token, mode)
    applied_list = [c["applied_settings"] for c in api_calls if c.get("applied_settings") is not None]
    applied_summary = applied_list[0] if len(applied_list) == 1 else (applied_list or None)
    take = {
        "stem": a.stem, "channel": channel, "voice_preset": preset_name, "voice": VOICE_NAME, "voice_id": VOICE_ID, "model_id": MODEL_ID, "settings": active_settings, "settings_sent": active_settings,
        "settings_applied": applied_summary, "api_calls": api_calls,
        "orders": a.order, "retake_of": a.retake, "chapters": meta, "gap_s": a.gap,
        "spoken_chars": chars, "words": len(full.split()), "duration_s": round(duration(wav), 3), "loudness": loud,
        "sha256_mp3": hashlib.sha256(mp3.read_bytes()).hexdigest(),
        "scribe": {"transcript": heard, **diff}, "vo_check": verdict(diff, loud["lufs_integrated"]),
        "credits": {"before": before, "after": after, "counter_delta": None if None in (before["used"], after["used"])
                    else after["used"] - before["used"]},
        "text": full, "made_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (a.out / f"{a.stem}_TAKE.json").write_text(json.dumps(take, indent=2, ensure_ascii=False) + "\n")
    ledger_row = {"at": take["made_at"], "stem": a.stem, "chars": chars,
                  "orders": a.order, "voice_preset": preset_name, "channel": channel,
                  "settings_sent": active_settings, "settings_applied": applied_summary, "api_calls": api_calls}
    with LEDGER.open("a") as f:
        f.write(json.dumps(ledger_row) + "\n")
    print(f"{take['vo_check']}: {a.stem} {take['duration_s']} s, LUFS {loud['lufs_integrated']}, "
          f"Scribe {diff['match_rate_pct']}% ({len(diff['mismatches'])} mismatch runs), {chars} chars spent")
    return 0 if take["vo_check"] != "FAIL (silent or near-silent)" else 1


if __name__ == "__main__":
    sys.exit(main())
