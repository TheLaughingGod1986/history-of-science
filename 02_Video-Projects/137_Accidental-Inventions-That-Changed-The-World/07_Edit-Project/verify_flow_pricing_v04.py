#!/usr/bin/env python3
"""Reproducible arithmetic verifier for HOS 137 live Flow pricing (J6232 / J6601).

Recomputes every row count, duration, alternative first-attempt mix, cumulative
escalation total, 5-row pilot scenario, and pilot-first full-build routing total
directly from the 7 raw v04 plate boards and checks them against:
  - 07_Edit-Project/FLOW_PRICING_LIVE_2026-12-22_J6232.json
  - 07_Edit-Project/PICTURE_PLAN_v04.json
  - 07_Edit-Project/COST_MANIFEST_v04.md
  - status.json

Exit 0 = PASS; non-zero = FAIL with exact mismatch details.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

EDIT_DIR = Path(__file__).resolve().parent
FILM_DIR = EDIT_DIR.parent

SEGMENT_FILES = [
    ("Part 01", "part-01", EDIT_DIR / "parts/part-01_plates_v04.json"),
    ("Part 02", "part-02", EDIT_DIR / "parts/part-02_plates_v04.json"),
    ("Part 03", "part-03", EDIT_DIR / "parts/part-03_plates_v04.json"),
    ("Part 04", "part-04", EDIT_DIR / "parts/part-04_plates_v04.json"),
    ("Part 05", "part-05", EDIT_DIR / "parts/part-05_plates_v04.json"),
    ("Short S01", "S01", FILM_DIR / "10_Shorts/S01_plates_v04.json"),
    ("Short S02", "S02", FILM_DIR / "10_Shorts/S02_plates_v04.json"),
]

PILOT_IDS = ["P1:01", "P1:04a.1", "P2:04.1", "S01:R1", "S02:R1"]
PILOT_OMNI_IDS = ["P1:01", "P2:04.1", "S01:R1"]
LITE_FLAT_CR = 5


def omni_720p_price(sec: int) -> int:
    """Observed live Flow UI piecewise schedule for Omni 1.2 Flash (720p, x1)."""
    if 3 <= sec <= 10:
        return 3 * sec
    if 11 <= sec <= 15:
        return 30 + 6 * (sec - 10)
    raise ValueError(f"Unsupported Omni duration: {sec}s")


def tight_crossfade_s(hold_s: float) -> int:
    return max(3, math.ceil(hold_s + 0.5 - 1e-9))


def hardcut_s(hold_s: float) -> int:
    return max(3, math.ceil(hold_s - 1e-9))


def check(cond: bool, msg: str, errors: list[str]) -> None:
    if not cond:
        errors.append(msg)



ACTIVE_SCENARIO = "alt_d_99_lite_plus_33_v04_as_is_omni"


def verify_active_costs(plan: dict, live: dict, segments: list[tuple[str, list[dict]]], errors: list[str]) -> None:
    """Price active segments from raw rows; historical LP labels are not prices.

    Only Alt D is the active accounting baseline. Other alternatives remain
    separate scenarios, with no production routing or spend authorization.
    """
    active = plan.get("active_cost_scenario", {})
    pt = plan["totals"]
    ui = live["live_ui_prices_x1"]
    check(active.get("id") == ACTIVE_SCENARIO, "active scenario must explicitly select available Alt D", errors)
    check(active.get("available") is True, "active scenario must be available", errors)
    check(active.get("generation_authorized") is False and active.get("authorized_spend_cap_credits") == 0,
          "active scenario must not authorize generation/spend", errors)
    check(active.get("lite_model") == "Veo 3.1 - Lite" and active.get("lite_credits_per_attempt") == LITE_FLAT_CR,
          "active scenario must use standard 5-credit Lite", errors)
    check(active.get("omni_model") == "Omni 1.2 Flash" and active.get("omni_resolution") == "720p",
          "active scenario must use recorded 720p Omni", errors)
    check(ui.get("veo_3_1_lite_lower_priority_present") is False and pt.get("veo_lite_lower_priority_available") is False,
          "Lower Priority availability must agree with recorded absent UI", errors)
    check(pt.get("cost_scenario") == ACTIVE_SCENARIO and pt.get("selected_scenario_available") is True,
          "active totals scenario/availability mismatch", errors)
    check(pt.get("combined_credits_confirmed") is True and pt.get("still_credits_confirmed") is True
          and pt.get("unknown_pricing_items") == [], "active price confirmation flags mismatch", errors)
    # No unavailable estimates may be reintroduced alongside confirmed active totals.
    check(not any("_lp" in k or "lower_priority" in k for k in pt if k != "veo_lite_lower_priority_available"),
          "unavailable LP field in active confirmed totals", errors)
    historical = plan.get("historical_unavailable_lower_priority", {})
    check(historical.get("available") is False and historical.get("confirmed") is False,
          "historical Lower Priority estimates must be explicitly unavailable/unconfirmed", errors)

    expected_keys = [key for key, _ in segments]
    records = plan["per_part"] + plan["shorts"]
    record_keys = ["part-" + r["part"] if "part" in r else r["short"] for r in records]
    check(record_keys == expected_keys, "active segment membership/order mismatch", errors)
    total = 0
    historical_total = 0
    total_lite = 0
    for key, rows in segments:
        matches = [r for r, rk in zip(records, record_keys) if rk == key]
        check(len(matches) == 1, f"{key}: expected exactly one active cost record", errors)
        if len(matches) != 1:
            continue
        rec = matches[0]
        lite = [r for r in rows if r["source_kind"] == "flow_veo_3_1_lite_lower_priority"]
        omni = [r for r in rows if r["source_kind"] == "flow_omni_1_2_flash"]
        omni_cost = sum(omni_720p_price(int(r["clip_seconds"])) for r in omni)
        total_lite += len(lite)
        historical_total += omni_cost
        expected = len(lite) * LITE_FLAT_CR + omni_cost
        total += expected
        aspect = "9:16" if key.startswith("S") else "16:9"
        check(ui["veo_3_1_lite"][aspect] == {"4s": 5, "6s": 5, "8s": 5},
              f"{key}: recorded Lite prices differ from active standard price", errors)
        check(rec.get("cost_scenario") == ACTIVE_SCENARIO, f"{key}: explicit cost scenario mismatch", errors)
        for field, value in {
            "rows": len(rows), "flow_veo_3_1_lite": len(lite),
            "flow_omni_1_2_flash": len(omni), "start_stills_needed": len(lite) + len(omni),
            "video_credits_try1_planned": expected, "video_credits_try1_standard_lite_ref": expected,
            "still_credits_try1_provisional_if_0cr": 0,
        }.items():
            check(rec.get(field) == value, f"{key}.{field}: got {rec.get(field)}, expected {value}", errors)
        check("flow_veo_3_1_lite_lower_priority" not in rec, f"{key}: historical LP model count in active record", errors)
        group, ident = ("shorts", "short") if key.startswith("S") else ("per_part", "part")
        old = [r for r in historical.get(group, []) if r.get(ident) == rec[ident]]
        check(len(old) == 1 and old[0].get("video_credits_try1_planned") == omni_cost
              and old[0].get("flow_veo_3_1_lite_lower_priority") == len(lite),
              f"{key}: historical LP estimate not preserved", errors)
    check(sum(r.get("video_credits_try1_planned", 0) for r in records) == total,
          "active segment sum mismatch", errors)
    for field in ("video_credits_try1_planned", "combined_credits_try1_planned",
                  "video_credits_try1_standard_lite_reference_only", "alt_d_upfront_99_lite_33_v04_as_is_scenario_credits"):
        check(pt.get(field) == total, f"active totals.{field}: got {pt.get(field)}, expected {total}", errors)
    for field in ("still_credits_try1_provisional_if_0cr_confirmed", "still_credits_try1_live_confirmed"):
        check(pt.get(field) == 0, f"active totals.{field} must be zero", errors)
    check(pt.get("veo_lite_rows") == total_lite, "active Lite row count mismatch", errors)
    check(historical.get("totals") == {
        "video_credits_try1_planned_lp": historical_total,
        "video_planning_estimate_1_5x_bounded_retry_lp": math.ceil(historical_total * 1.5),
        "video_planning_estimate_2x_retry_lp": historical_total * 2,
        "veo_lite_lower_priority_rows": total_lite,
    }, "historical LP totals not preserved", errors)


def verify_segment_table(markdown: str, expected_rows: list[tuple[str, list[list[int]]]], errors: list[str]) -> None:
    """Check each published numeric cell, including composite counts and totals.

    Expected values come from raw boards, never from the live-price JSON or
    other Markdown numbers. Formatting markers and thousands separators are
    allowed; malformed, missing, duplicate or extra table rows fail closed.
    """
    headers = [line for line in markdown.splitlines() if line.startswith("| Segment | Rows (Gen) |")]
    check(len(headers) == 1, "Markdown segment table: expected exactly one header", errors)
    if len(headers) != 1:
        return
    lines = markdown.splitlines()
    start = lines.index(headers[0]) + 2  # skip header and separator
    table = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        table.append([re.sub(r"[*`]", "", cell).strip() for cell in line.strip().strip("|").split("|")])
    labels = [row[0] for row in table]
    check(labels == [label for label, _ in expected_rows], "Markdown segment table: row membership/order mismatch", errors)
    columns = ["Rows (Gen)", "Cards / Loop", "v04 Lite", "v04 Omni Tight",
               "Alt A", "Alt B", "Alt C", "Alt D", "Cum B", "Cum C", "Cum D"]
    number = r"(?:[1-9][0-9]{0,2}(?:,[0-9]{3})+|0|[1-9][0-9]*)"
    patterns = [rf"{number} \({number}\)", number, rf"{number} \({number}\)",
                rf"{number} \({number}/{number}/{number} = {number}\)"] + [number] * 7
    for label, expected_cells in expected_rows:
        matches = [row for row in table if row[0] == label]
        if len(matches) != 1:
            continue
        row = matches[0]
        check(len(row) == 12, f"Markdown {label}: expected 12 cells, got {len(row)}", errors)
        if len(row) != 12:
            continue
        for column, cell, pattern, expected in zip(columns, row[1:], patterns, expected_cells):
            numbers = [int(n.replace(",", "")) for n in re.findall(number, cell)]
            check(re.fullmatch(pattern, cell) is not None and numbers == expected,
                  f"Markdown {label}.{column}: got {cell!r}, expected numbers {expected}", errors)


def main() -> int:
    errors: list[str] = []

    live = json.loads((EDIT_DIR / "FLOW_PRICING_LIVE_2026-12-22_J6232.json").read_text())
    plan = json.loads((EDIT_DIR / "PICTURE_PLAN_v04.json").read_text())
    manifest_md = (EDIT_DIR / "COST_MANIFEST_v04.md").read_text()
    status_doc = json.loads((FILM_DIR / "status.json").read_text())

    # 1. Verify no generation is authorized anywhere
    check(live["generation_authorized"] is False, "live JSON generation_authorized must be false", errors)
    check(live["authorized_spend_cap_credits"] == 0, "live JSON cap must be 0", errors)
    check(plan["generation_authorized"] is False, "PICTURE_PLAN_v04 generation_authorized must be false", errors)
    check(plan["authorized_spend_cap_credits"] == 0, "PICTURE_PLAN_v04 cap must be 0", errors)

    # 2. Verify Omni piecewise slider table (3s-15s) in both 16:9 and 9:16
    expected_slider = {f"{s}s": omni_720p_price(s) for s in range(3, 16)}
    omni_ui = live["live_ui_prices_x1"]["omni_1_2_flash"]
    check(omni_ui["16:9_720p_credits_by_seconds"] == expected_slider, "16:9 Omni slider mismatch", errors)
    check(omni_ui["9:16_720p_credits_by_seconds"] == expected_slider, "9:16 Omni slider mismatch", errors)
    check(expected_slider["10s"] == 30 and expected_slider["11s"] == 36 and expected_slider["15s"] == 60, "Piecewise kink check", errors)

    # 3. Recompute everything directly from the 7 raw v04 plate boards
    raw_segments: list[tuple[str, list[dict]]] = []
    all_gen: list[dict] = []
    all_rows = 0
    all_non_gen = 0
    seg_by_key = {row["key"]: row for row in live["per_segment_breakdown"]}
    markdown_rows: list[tuple[str, list[list[int]]]] = []

    for seg_name, seg_key, path in SEGMENT_FILES:
        board = json.loads(path.read_text())
        plates = board["plates"]
        raw_segments.append((seg_key, plates))
        gen = [r for r in plates if r["source_kind"] in ("flow_omni_1_2_flash", "flow_veo_3_1_lite_lower_priority")]
        non_gen = [r for r in plates if r not in gen]
        lite_rows = [r for r in gen if r["source_kind"] == "flow_veo_3_1_lite_lower_priority"]
        omni_rows = [r for r in gen if r["source_kind"] == "flow_omni_1_2_flash"]
        exp_rows = [r for r in gen if r.get("explorer")]

        all_rows += len(plates)
        all_non_gen += len(non_gen)
        for r in gen:
            all_gen.append(r)

        lite_all = LITE_FLAT_CR * len(gen)
        exp_tight = sum(omni_720p_price(tight_crossfade_s(r["hold_s"])) for r in exp_rows)
        omni_tight = sum(omni_720p_price(tight_crossfade_s(r["hold_s"])) for r in omni_rows)
        omni_hard = sum(omni_720p_price(hardcut_s(r["hold_s"])) for r in omni_rows)
        omni_asis = sum(omni_720p_price(int(r["clip_seconds"])) for r in omni_rows)

        # All 11 numeric columns, including count/cost and duration composites.
        markdown_rows.append((seg_name, [
            [len(plates), len(gen)], [len(non_gen)],
            [len(lite_rows), LITE_FLAT_CR * len(lite_rows)],
            [len(omni_rows), *[sum(tight_crossfade_s(r["hold_s"]) == seconds for r in omni_rows)
                              for seconds in (5, 6, 7)], omni_tight],
            [lite_all], [LITE_FLAT_CR * (len(gen) - len(exp_rows)) + exp_tight],
            [LITE_FLAT_CR * len(lite_rows) + omni_tight],
            [LITE_FLAT_CR * len(lite_rows) + omni_asis],
            [lite_all + exp_tight], [lite_all + omni_tight], [lite_all + omni_asis],
        ]))

        seg_rec = seg_by_key.get(seg_key)
        check(seg_rec is not None, f"Missing segment {seg_key}", errors)
        if seg_rec:
            checks = {
                "rows": len(plates),
                "generated_video_rows": len(gen),
                "v04_lite_rows": len(lite_rows),
                "v04_omni_rows": len(omni_rows),
                "explorer_rows": len(exp_rows),
                "cards_or_loop": len(non_gen),
                "omni_tight_only_cr": omni_tight,
                "omni_hardcut_only_cr": omni_hard,
                "omni_v04_as_is_only_cr": omni_asis,
                "explorer_omni_tight_only_cr": exp_tight,
                "alt_a_132_lite_cr": lite_all,
                "alt_b_upfront_explorer_omni_cr": LITE_FLAT_CR * (len(gen) - len(exp_rows)) + exp_tight,
                "alt_c_upfront_v04_tight_omni_cr": LITE_FLAT_CR * len(lite_rows) + omni_tight,
                "alt_c_upfront_v04_hardcut_omni_cr": LITE_FLAT_CR * len(lite_rows) + omni_hard,
                "alt_d_upfront_v04_as_is_cr": LITE_FLAT_CR * len(lite_rows) + omni_asis,
                "cum_b_lite_then_explorer_omni_cr": lite_all + exp_tight,
                "cum_c_lite_then_v04_tight_omni_cr": lite_all + omni_tight,
                "cum_c_lite_then_v04_hardcut_omni_cr": lite_all + omni_hard,
                "cum_d_lite_then_v04_as_is_cr": lite_all + omni_asis,
            }
            for k, expected_v in checks.items():
                check(seg_rec.get(k) == expected_v, f"{seg_key}.{k}: got {seg_rec.get(k)}, expected {expected_v}", errors)

    total_cells = [[sum(cells[column][item] for _, cells in markdown_rows)
                    for item in range(len(markdown_rows[0][1][column]))]
                   for column in range(11)]
    verify_segment_table(manifest_md, markdown_rows + [("Total", total_cells)], errors)

    by_id = {r["id"]: r for r in all_gen}
    v04_lite = [r for r in all_gen if r["source_kind"] == "flow_veo_3_1_lite_lower_priority"]
    v04_omni = [r for r in all_gen if r["source_kind"] == "flow_omni_1_2_flash"]
    exp_all = [r for r in all_gen if r.get("explorer")]

    check(all_rows == 139 and len(all_gen) == 132 and all_non_gen == 7, f"Row count mismatch: {all_rows}/{len(all_gen)}/{all_non_gen}", errors)
    check(len(v04_lite) == 99 and len(v04_omni) == 33 and len(exp_all) == 4, "Model/Explorer count mismatch", errors)
    check(all(r in v04_omni for r in exp_all), "Every Explorer row must be in v04 Omni set", errors)
    check(all(3 <= tight_crossfade_s(r["hold_s"]) <= 10 and 3 <= int(r["clip_seconds"]) <= 10 for r in v04_omni), "All HOS 137 Omni rows must sit inside 3s-10s 3 cr/s band", errors)

    # Full-film computed totals
    all_lite = LITE_FLAT_CR * len(all_gen)
    exp_tight_sum = sum(omni_720p_price(tight_crossfade_s(r["hold_s"])) for r in exp_all)
    omni_tight_sum = sum(omni_720p_price(tight_crossfade_s(r["hold_s"])) for r in v04_omni)
    omni_hard_sum = sum(omni_720p_price(hardcut_s(r["hold_s"])) for r in v04_omni)
    omni_asis_sum = sum(omni_720p_price(int(r["clip_seconds"])) for r in v04_omni)

    alt_a = all_lite
    alt_b = LITE_FLAT_CR * (len(all_gen) - len(exp_all)) + exp_tight_sum
    alt_c = LITE_FLAT_CR * len(v04_lite) + omni_tight_sum
    alt_c_hard = LITE_FLAT_CR * len(v04_lite) + omni_hard_sum
    alt_d = LITE_FLAT_CR * len(v04_lite) + omni_asis_sum

    cum_b = all_lite + exp_tight_sum
    cum_c = all_lite + omni_tight_sum
    cum_c_hard = all_lite + omni_hard_sum
    cum_d = all_lite + omni_asis_sum

    # Pilot & pilot-first routing computed totals
    pilot_lite = LITE_FLAT_CR * len(PILOT_IDS)
    pilot_omni_3 = sum(omni_720p_price(tight_crossfade_s(by_id[i]["hold_s"])) for i in PILOT_OMNI_IDS)
    pilot_exp_1 = omni_720p_price(tight_crossfade_s(by_id["P2:04.1"]["hold_s"]))
    pilot_alt_mixed = LITE_FLAT_CR * (len(PILOT_IDS) - len(PILOT_OMNI_IDS)) + pilot_omni_3
    pilot_cum_exp = pilot_lite + pilot_exp_1
    pilot_cum_3 = pilot_lite + pilot_omni_3

    rem_rows = len(all_gen) - len(PILOT_IDS)
    rem_exp_3 = sum(omni_720p_price(tight_crossfade_s(r["hold_s"])) for r in exp_all if r["id"] != "P2:04.1")
    rem_omni_30 = sum(omni_720p_price(tight_crossfade_s(r["hold_s"])) for r in v04_omni if r["id"] not in PILOT_OMNI_IDS)

    route_p1 = pilot_lite + LITE_FLAT_CR * rem_rows
    route_p2a = pilot_cum_exp + LITE_FLAT_CR * (rem_rows - 3) + rem_exp_3
    route_p2b = pilot_cum_3 + LITE_FLAT_CR * (rem_rows - 3) + rem_exp_3
    route_p3a = pilot_cum_3 + LITE_FLAT_CR * (rem_rows - 30) + rem_omni_30
    route_p3b = pilot_alt_mixed + LITE_FLAT_CR * (rem_rows - 30) + rem_omni_30

    # Assert fundamental identities
    check(cum_b == alt_b + LITE_FLAT_CR * len(exp_all), "Cum B identity failed", errors)
    check(cum_c == alt_c + LITE_FLAT_CR * len(v04_omni), "Cum C identity failed", errors)
    check(cum_d == alt_d + LITE_FLAT_CR * len(v04_omni), "Cum D identity failed", errors)
    check(pilot_cum_3 == pilot_alt_mixed + LITE_FLAT_CR * len(PILOT_OMNI_IDS), "Pilot cumulative identity failed", errors)
    check(route_p2a == alt_b + LITE_FLAT_CR, "Route P2a sunk-cost identity failed", errors)
    check(route_p3a == alt_c + LITE_FLAT_CR * len(PILOT_OMNI_IDS), "Route P3a sunk-cost identity failed", errors)
    check(route_p3b == alt_c, "Route P3b mixed-pilot identity failed", errors)

    # 4. Cross-check FLOW_PRICING_LIVE JSON
    alts = live["alternative_first_attempt_mixes_132_rows"]
    cums = live["cumulative_escalation_scenarios_after_132_lite"]
    ps = live["recommended_first_rows_pilot"]["pilot_scenarios"]
    pf = live["recommended_first_rows_pilot"]["pilot_first_routing_full_132_rows"]

    json_checks = [
        ("live alt_a", alts["alt_a_132_lite"]["scenario_credits"], alt_a),
        ("live alt_b", alts["alt_b_128_lite_plus_4_explorer_omni"]["scenario_credits"], alt_b),
        ("live alt_c", alts["alt_c_99_lite_plus_33_tight_omni"]["scenario_credits"], alt_c),
        ("live alt_c_hard", alts["alt_c_99_lite_plus_33_tight_omni"]["hardcut_exact_ceil_variant_scenario_credits"], alt_c_hard),
        ("live alt_d", alts["alt_d_99_lite_plus_33_v04_as_is_omni"]["scenario_credits"], alt_d),
        ("live cum_0", cums["cum_0_no_escalations"]["cumulative_scenario_credits"], all_lite),
        ("live cum_b", cums["cum_b_4_explorer_replacements_after_132_lite"]["cumulative_scenario_credits"], cum_b),
        ("live cum_c", cums["cum_c_33_tight_omni_replacements_after_132_lite"]["cumulative_scenario_credits"], cum_c),
        ("live cum_c_hard", cums["cum_c_33_tight_omni_replacements_after_132_lite"]["hardcut_exact_ceil_cumulative_credits"], cum_c_hard),
        ("live cum_d", cums["cum_d_33_v04_as_is_replacements_after_132_lite"]["cumulative_scenario_credits"], cum_d),
        ("live pilot_lite", ps["pilot_lite_only_5_attempts"]["credits"], pilot_lite),
        ("live pilot_alt_mixed", ps["pilot_alt_mixed_first_attempt_5_attempts"]["credits"], pilot_alt_mixed),
        ("live pilot_cum_exp", ps["pilot_cumulative_5_lite_plus_1_explorer_omni"]["credits"], pilot_cum_exp),
        ("live pilot_cum_3", ps["pilot_cumulative_5_lite_plus_3_omni_comparisons"]["credits"], pilot_cum_3),
        ("live route_p1", pf["route_p1_pilot_5_lite_pass_then_127_lite"]["total_scenario_credits"], route_p1),
        ("live route_p2a", pf["route_p2a_pilot_5_lite_plus_1_explorer_omni_then_rem_alt_b"]["total_scenario_credits"], route_p2a),
        ("live route_p2b", pf["route_p2b_pilot_5_lite_plus_3_omni_comp_then_rem_alt_b"]["total_scenario_credits"], route_p2b),
        ("live route_p3a", pf["route_p3a_pilot_5_lite_plus_3_omni_then_rem_alt_c"]["total_scenario_credits"], route_p3a),
        ("live route_p3b", pf["route_p3b_pilot_mixed_first_64_then_rem_alt_c"]["total_scenario_credits"], route_p3b),
    ]
    for label, got, exp in json_checks:
        check(got == exp, f"{label}: got {got}, expected {exp}", errors)

    # Check every pilot row's hold_s against raw v04 board
    for prow in live["recommended_first_rows_pilot"]["pilot_5_rows"]:
        raw = by_id[prow["id"]]
        check(abs(prow["hold_s"] - raw["hold_s"]) < 1e-6, f"Pilot {prow['id']} hold_s mismatch: {prow['hold_s']} vs {raw['hold_s']}", errors)

    # 5. Cross-check PICTURE_PLAN_v04.json totals
    pt = plan["totals"]
    plan_checks = [
        ("plan alt_a", pt["alt_a_upfront_132_lite_scenario_credits"], alt_a),
        ("plan alt_b", pt["alt_b_upfront_128_lite_4_explorer_omni_scenario_credits"], alt_b),
        ("plan alt_c", pt["alt_c_upfront_99_lite_33_tight_omni_scenario_credits"], alt_c),
        ("plan alt_c_hard", pt["alt_c_upfront_99_lite_33_hardcut_omni_scenario_credits"], alt_c_hard),
        ("plan alt_d", pt["alt_d_upfront_99_lite_33_v04_as_is_scenario_credits"], alt_d),
        ("plan cum_b", pt["cum_b_132_lite_then_4_explorer_omni_scenario_credits"], cum_b),
        ("plan cum_c", pt["cum_c_132_lite_then_33_tight_omni_scenario_credits"], cum_c),
        ("plan cum_c_hard", pt["cum_c_132_lite_then_33_hardcut_omni_scenario_credits"], cum_c_hard),
        ("plan cum_d", pt["cum_d_132_lite_then_33_v04_as_is_scenario_credits"], cum_d),
        ("plan pilot_lite", pt["pilot_5_lite_only_scenario_credits"], pilot_lite),
        ("plan pilot_alt_mixed", pt["pilot_5_alt_mixed_first_attempt_scenario_credits"], pilot_alt_mixed),
        ("plan pilot_cum_exp", pt["pilot_5_cum_lite_plus_1_explorer_omni_scenario_credits"], pilot_cum_exp),
        ("plan pilot_cum_3", pt["pilot_5_cum_lite_plus_3_omni_comparisons_scenario_credits"], pilot_cum_3),
        ("plan route_p1", pt["pilot_first_route_p1_all_lite_132_scenario_credits"], route_p1),
        ("plan route_p2a", pt["pilot_first_route_p2a_explorer_escalated_132_scenario_credits"], route_p2a),
        ("plan route_p2b", pt["pilot_first_route_p2b_full_pilot_then_explorer_132_scenario_credits"], route_p2b),
        ("plan route_p3a", pt["pilot_first_route_p3a_full_pilot_then_30_tight_omni_132_scenario_credits"], route_p3a),
        ("plan route_p3b", pt["pilot_first_route_p3b_mixed_pilot_then_30_tight_omni_132_scenario_credits"], route_p3b),
    ]
    for label, got, exp in plan_checks:
        check(got == exp, f"{label}: got {got}, expected {exp}", errors)

    verify_active_costs(plan, live, raw_segments, errors)

    # 6. Ledger reconciliation arithmetic
    bal = live["live_balance_and_ledger_reconciliation"]
    res_sum = sum(r["remaining_reserved_credits"] for r in bal["open_shared_pool_reservations"])
    check(res_sum == bal["open_shared_pool_reservations_total_credits"] == 15, "Open reservations sum mismatch", errors)
    check(bal["flow_ui_credits"] - res_sum == bal["effective_unreserved_headroom_credits"] == 9965, "Unreserved headroom mismatch", errors)
    check(bal["flow_ui_credits"] - bal["prior_posted_ledger_left_credits"] == bal["unexplained_balance_delta_credits"] == 15, "Delta mismatch", errors)
    check(plan["totals"]["effective_unreserved_headroom_credits"] == 9965, "Plan unreserved headroom mismatch", errors)

    # 7. Ensure no file calls a scenario total a "worst-case ceiling" or "ceiling 1,062"
    bad_patterns = [
        r"worst[- ]case\s+ceiling",
        r"ceiling\s+(?:if|of|=)?\s*1,?062",
        r"ceiling\s+709",
    ]
    for name, text in [
        ("FLOW_PRICING_LIVE JSON", json.dumps(live)),
        ("PICTURE_PLAN_v04 JSON", json.dumps(plan)),
        ("COST_MANIFEST_v04.md", manifest_md),
        ("status.json", json.dumps(status_doc)),
    ]:
        for pat in bad_patterns:
            check(re.search(pat, text, re.I) is None, f"{name} still contains prohibited ceiling phrasing matching /{pat}/", errors)

    # 8. Verify key corrected numbers appear in COST_MANIFEST_v04.md and status.json
    for token in ("660", "709", "729", "1,062", "1,227", "1,131", "1,296", "25", "64", "79", "714", "1,077", "9,980", "9,965", "3.16", "15s=60"):
        check(token in manifest_md, f"COST_MANIFEST_v04.md missing expected verified figure '{token}'", errors)
    # The status line quotes the plan only while the clips are still to be made. Once the picture stage is done
    # (J6992, 24 Dec 2026) it moves on to the edit, and reading its old wording here turned every run red.
    picture = status_doc["stages"]["picture"]
    if picture.get("state") != "done":
        status_str = picture.get("waiting", "") + " " + status_doc["next"]
        for token in ("729", "1,227", "79", "714", "1,077", "9,980", "9,965", "584ccd690f"):
            check(token in status_str, f"status.json missing expected verified token '{token}'", errors)

    if errors:
        print("FAIL — HOS 137 Flow pricing arithmetic check found errors:")
        for e in errors:
            print("  -", e)
        return 1

    print("PASS — HOS 137 Flow pricing arithmetic verified directly from all 7 raw v04 boards:")
    print(f"  Rows: {all_rows} total = {len(all_gen)} generated ({len(v04_lite)} Lite + {len(v04_omni)} Omni; {len(exp_all)} Explorer) + {all_non_gen} non-generated")
    print(f"  Stills: 132 (124 16:9 + 8 9:16) = 0 cr")
    print(f"  Omni 720p piecewise UI: 3s-10s = 3 cr/s (9-30 cr); 11s-15s = +6 cr/s (36, 42, 48, 54, 60 cr)")
    print("  Active available Alt D: parts=298/207/208/183/169; Shorts=46/20; sum=1131 cr; historical LP excluded")
    print(f"  Alternative upfront mixes (132 attempts): Alt A={alt_a} | Alt B={alt_b} | Alt C={alt_c} (hard={alt_c_hard}) | Alt D={alt_d}")
    print(f"  Cumulative after 132 Lite ({all_lite}): +4 Exp={cum_b} | +33 Tight={cum_c} (hard={cum_c_hard}) | +33 As-Is={cum_d}")
    print(f"  5-row pilot: Lite-only={pilot_lite} | Alt mixed={pilot_alt_mixed} | Cum +Exp={pilot_cum_exp} | Cum +3 Omni={pilot_cum_3}")
    print(f"  Pilot-first full 132 rows (5 clips reused, consumed pilot counted): P1={route_p1} | P2a={route_p2a} | P2b={route_p2b} | P3a={route_p3a} | P3b={route_p3b}")
    print(f"  Ledger: live={bal['flow_ui_credits']} cr (584ccd690f), prior={bal['prior_posted_ledger_left_credits']} cr (+{bal['unexplained_balance_delta_credits']} unexplained), open_res={res_sum} cr -> {bal['effective_unreserved_headroom_credits']} cr unreserved")
    print("  Authorization: generation_authorized=false, authorized_spend_cap_credits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
