#!/usr/bin/env python3
"""HOS 013 take-3 retake receipt and 0.5 s / 0.25 s contact sheets (J3760). Spends nothing.

Reads the take-3 runner's ledger (~/_desk/state/flow/hos013-retake2/ledger.jsonl),
re-hashes both take-3 clips in raw/v01_retake2 and their copies in archive_v01_retake2,
verifies approved Stage-1 _t3.png start stills (never _t1.png), builds 0.5 s full-clip
contact sheets + 0.25 s used-window close sheets under archive_v01_retake2/sheets/,
and writes jobs/reviews/J3760/RETAKE2_RECEIPT.json and SHEETS_INDEX.json (plus copies
in archive_v01_retake2/). Every row stays keep: false / PENDING_REVIEW: keep marks are
the Chief's. Never writes into archive_v01_pass1 or archive_v01_retake1 and never
touches REVIEW_STATE.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

JOB = "J3760"
ROWS = [
    ("P4:12_lyell_hooker_bundle", 5.36, "edb4234efac204a067fc2213e83eff3e1f09bf977c098c956498759f1a4b4059", 5.50, "4x6"),
    ("P6:06a_origin_fifth_edition", 4.96, "70d54069375bd809ca10125f016f1e3b292d3a83bcb524728f003235beeceba5", 5.00, "4x5"),
]
ARCHIVE_NAME = "archive_v01_retake2"
DEFAULT_MEDIA = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution")
DEFAULT_LEDGER = Path.home() / "_desk/state/flow/hos013-retake2/ledger.jsonl"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def latest_by_row(ledger: Path) -> dict[str, dict]:
    latest: dict[str, dict] = {}
    for line in ledger.read_text().splitlines():
        if line.strip():
            entry = json.loads(line)
            latest[entry["row_id"]] = entry
    return latest


def build_sheet(clip: Path, sheet: Path, *, fps: int = 2, grid: str = "4x4", duration_s: float | None = None) -> None:
    sheet.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clip)]
    if duration_s is not None:
        cmd += ["-t", f"{duration_s:.2f}"]
    cmd += ["-vf", f"fps={fps},scale=480:-2,tile={grid}", "-frames:v", "1", "-q:v", "3", str(sheet)]
    subprocess.run(cmd, check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument("--media", default=str(DEFAULT_MEDIA))
    ap.add_argument("--ledger", default=str(DEFAULT_LEDGER))
    args = ap.parse_args()
    media, repo = Path(args.media), Path(args.repo)
    archive = media / "04_Generated-Clips" / ARCHIVE_NAME
    if archive.name != ARCHIVE_NAME or not archive.is_dir():
        raise SystemExit(f"STOP missing take-3 archive: {archive}")
    latest = latest_by_row(Path(args.ledger))
    rows, sheets, credits = [], [], 0
    for row_id, use_s, approved_t3_sha, close_window_s, close_grid in ROWS:
        entry = latest.get(row_id)
        if entry is None:
            rows.append({"row_id": row_id, "take": 3, "status": "NOT_SUBMITTED", "keep": False})
            continue
        if entry.get("take") != 3 or entry.get("keep") is not False:
            raise SystemExit(f"STOP {row_id}: ledger line is not a take-3 keep:false line")
        inp = entry.get("input") or {}
        if not str(inp.get("file", "")).endswith("_t3.png") or inp.get("sha256") != approved_t3_sha:
            raise SystemExit(f"STOP {row_id}: start still is not the Stage-1 Chief-approved _t3.png")
        out = {
            "row_id": row_id,
            "take": 3,
            "use_s": use_s,
            "status": entry.get("status"),
            "file_state": entry.get("file_state"),
            "review": "PENDING_REVIEW",
            "keep": False,
            "flow_model": entry.get("flow_model"),
            "prompt_sha256": entry.get("prompt_sha256"),
            "start_still": inp,
            "shared_charge": entry.get("shared_charge"),
            "credits_used": entry.get("credits_used", 0),
        }
        clip = Path(entry.get("file", ""))
        if entry.get("file_state") == "GENERATED" and clip.is_file():
            copy = archive / clip.name
            raw_sha = sha256_file(clip)
            copy_sha = sha256_file(copy) if copy.is_file() else None
            if not (raw_sha == copy_sha == entry.get("sha256")):
                raise SystemExit(f"STOP {row_id}: sha256 mismatch between ledger, raw clip and archive copy")
            technical = entry.get("technical") or {}
            sheet_05 = archive / "sheets" / (clip.stem + "_sheet_0.5s.jpg")
            build_sheet(copy, sheet_05, fps=2, grid="4x4")
            sheet_025 = archive / "sheets" / f"{clip.stem}_sheet_0.25s_0-{close_window_s:g}s.jpg"
            build_sheet(copy, sheet_025, fps=4, grid=close_grid, duration_s=close_window_s)
            out.update(
                file=str(clip),
                archive=str(copy),
                sha256=raw_sha,
                sha256_verified=True,
                technical_ok=technical.get("ok"),
                duration_s=technical.get("duration_s"),
            )
            sheets.append({
                "row_id": row_id,
                "clip": clip.name,
                "clip_sha256": raw_sha,
                "sheet": str(sheet_05),
                "sheet_sha256": sha256_file(sheet_05),
                "step_s": 0.5,
                "grid": "4x4",
                "window_s": "0.00-8.00",
            })
            sheets.append({
                "row_id": row_id,
                "clip": clip.name,
                "clip_sha256": raw_sha,
                "sheet": str(sheet_025),
                "sheet_sha256": sha256_file(sheet_025),
                "step_s": 0.25,
                "grid": close_grid,
                "window_s": f"0.00-{close_window_s:.2f}",
            })
            credits += int(entry.get("credits_used") or 0)
        rows.append(out)
    if credits > 200:
        raise SystemExit("STOP credits over the 200 cap")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    generated = sum(1 for r in rows if r.get("sha256_verified"))
    receipt = {
        "job": JOB,
        "film": "HOS:013",
        "ref": "J3757",
        "stage1_pass_ref": "J3759 / HOS #694 comment 7180256469",
        "option": "A",
        "built_at": now,
        "model": "Veo 3.1 - Quality",
        "take": 3,
        "rows_authorised": 2,
        "rows_generated": generated,
        "flow_credits_used": credits,
        "flow_credit_cap": 200,
        "gbp": 0,
        "archive": str(archive),
        "keep": False,
        "review": "PENDING_REVIEW (keep marks are the Chief's)",
        "rows": rows,
    }
    sheets_payload = {"job": JOB, "film": "HOS:013", "built_at": now, "sheets": sheets}
    receipt_text = json.dumps(receipt, indent=2) + "\n"
    sheets_text = json.dumps(sheets_payload, indent=2) + "\n"
    out_dir = repo / "jobs" / "reviews" / JOB
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "RETAKE2_RECEIPT.json").write_text(receipt_text)
    (out_dir / "SHEETS_INDEX.json").write_text(sheets_text)
    (archive / "RETAKE2_RECEIPT.json").write_text(receipt_text)
    (archive / "SHEETS_INDEX.json").write_text(sheets_text)
    print(f"{generated}/2 take-3 clips verified, {credits} credits, {len(sheets)} sheets -> {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
