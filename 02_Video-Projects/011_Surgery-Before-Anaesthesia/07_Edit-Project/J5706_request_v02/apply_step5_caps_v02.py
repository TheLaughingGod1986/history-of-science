"""J5706 step 5: per-row route + one-take credit ceiling from the 13 Dec 2026 read-only Flow price read.
Run after build_request_v02.py (and its P3:04b/P3:05a Omni route patch). Idempotent."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
m = json.loads((HERE/"ROW_MANIFEST_v02.json").read_text())
ev = json.loads((HERE/"FLOW_PRICE_EVIDENCE_2026-12-13.json").read_text())
LITE, OMNI = "Veo 3.1 - Lite", "Omni 1.2 Flash"
price = {LITE: 5, OMNI: 24}
assert ev["displayed_prices"][LITE]["generate_line"] == ["Generating will use 5 credits"]
assert ev["displayed_prices"][OMNI]["generate_line"] == ["Generating will use 24 credits"]
LITE_FAIL = {"P3:04b", "P3:05a"}          # documented Lite failure: 190 < 192 native frames
NO_JUSTIFICATION = {"P4:02b", "P4:03b", "P4:05a", "P4:05b", "P5:07b", "P5:15a"}  # v01 Omni, no character / fragile-light / Lite-failure reason
for r in m["rows"]:
    rid, chars = r["row_id"], r["characters"]
    if rid in LITE_FAIL:
        model, why = OMNI, "documented Lite failure: Lite gave 190 native frames in 35/36 J4642 outputs, window needs >=192; Omni gave 192 in 27/27"
    elif r["current_plate"].get("model") == OMNI and chars:
        model, why = OMNI, "character consistency (" + ", ".join(c if isinstance(c, str) else c.get("name") for c in chars) + ") across a multi-row sequence"
    elif rid in NO_JUSTIFICATION:
        model, why = LITE, "v01 assigned Omni with no recorded reason; no named character, no fragile-light source in the brief; Lite default. Omni only after a documented Lite UAT failure, as a separately approved second take"
    else:
        model, why = LITE, "HOS default model"
    takes = 0 if r["v02_verdict"] == "REFERENCE_UNRESOLVED" else 1
    r["route_v02"] = {"tool": "Flow", "model": model, "why": why, "outputs": "x1", "duration_ui": "8s", "resolution": "720p", "aspect": "16:9"}
    r["cap_v02"] = {"video_takes_max": takes, "video_credits_max": price[model] * takes,
                    "still_takes_max": takes, "still_credits_max": 0,
                    "optional_if_P4_09a_option_B": ({"video_takes_max": 1, "video_credits_max": price[model], "still_takes_max": 1, "still_credits_max": 0} if takes == 0 else None),
                    "second_take": "not included; any retake needs a new Chief cap"}
rows = m["rows"]
base = sum(r["cap_v02"]["video_credits_max"] for r in rows)
optB = sum((r["cap_v02"]["optional_if_P4_09a_option_B"] or {}).get("video_credits_max", 0) for r in rows)
m["pricing"] = {
    "evidence": "FLOW_PRICE_EVIDENCE_2026-12-13.json",
    "read_at_utc": ev["read_at_utc"], "ultra": ev["ultra"], "balance_credits": ev["balance_credits"],
    "pending_charge": ev["pending_charges"]["pending"], "shared_liability": ev["pending_charges"]["liability"],
    "displayed_per_output": {LITE: 5, OMNI: 24},
    "rows_by_model": {LITE: sum(r["route_v02"]["model"] == LITE and r["cap_v02"]["video_takes_max"] == 1 for r in rows),
                      OMNI: sum(r["route_v02"]["model"] == OMNI for r in rows)},
    "proposed_total_ceiling_credits": base,
    "proposed_total_ceiling_with_P4_09a_option_B": base + optB,
    "still_ceiling_credits": 0,
    "one_take_limit": "one still and one video take per row; no automatic retake; a failed take returns to Chief",
    "cash_gbp": 0,
    "historical_426": "426 (18 Lite x5 + 14 Omni x24) is v01 arithmetic only, not a cap and not carried forward",
    "status": "PROPOSED for the elected Chief (J5707); not an authorisation",
}
(HERE/"ROW_MANIFEST_v02.json").write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(m["pricing"], indent=1))
