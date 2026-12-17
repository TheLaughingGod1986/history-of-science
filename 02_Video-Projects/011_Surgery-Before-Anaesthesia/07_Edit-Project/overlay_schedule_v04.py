"""Unified overlay, baked-cue, and credit interval schedule (v04) for HOS 011 (J6252).

J6252 integration correction (Chief FIX, jobs/reviews/HOS011_GRAPHICS_DESK_2026-12-17):
v03 loaded GRAPHICS_REPAIRS_MANIFEST_v05.json and ARCHIVE_COMPOSITES_v10.json only, so it
still selected the four J5841-rejected hashes (P1:07a, P2:07b, P4:06a, P3:09a). v04 layers
the J5842 repair manifests GRAPHICS_REPAIRS_MANIFEST_v05c.json and ARCHIVE_COMPOSITES_v10c.json
on top, pins the four exact repaired hashes, and refuses to return any rejected J5841 hash.
Cue text and cue times are unchanged from v03. Timing remains legacy J2659 row timing: final
retime and combined cues stay with J5678, exact-window acceptance with J5669.
v03 and its output OVERLAY_CUE_SCHEDULE_v03.json are retained unchanged.

v03 description follows.

Reconciles ALL text/credit layers across the locked 535.30 s timeline into ONE
non-overlapping interval schedule (J5662):
  1. Baked-in code-graphic cues (v03 unchanged + v04 P1:04b + v05 repaired rows)
  2. Baked-in archive labels and corner credits (v06-v09 unchanged KEEP rows +
     v10 repaired P3:09a Ether Dome Google Art Project & P5:07a Snow L0058154)
  3. External overlays (WHO, WHEN, FACT, LABEL) with duplicate baked render paths
     removed (ETHER, PATENT, ANAESTHESIA, 7 years later, Two years earlier,
     1 in 100,000, 90,000 people)
  4. Approved Wellcome CC BY 4.0 portrait credits (Liston L0012831, Davy V0006497,
     Long M0003193) attached to their WHO name cards; all 7 held/unlicensed
     portraits remain strictly held.

Fixes:
  - 149.10-149.60 s Crawford Long WHO vs March 1842 baked timeline overlap
  - Duplicate external ETHER, PATENT, ANAESTHESIA, 7 years later, Two years earlier,
    1 in 100,000, 90,000 people render paths
  - Chapter heading overlaps (P1:09c/when held; P3:02a/when Hartford held;
    P2:01 clears 88.90 before 88.94 Bristol, 1800; P5:01 clears 369.86 before 370.46 London)
  - P3:05a Morton WHO trimmed 0.12 s (to 218.70 s) to clear P3:05b Wellcome credit
  - P3:06a '16 October 1846' shifted to 226.68 s (row start) to clear P3:05b Wellcome credit
  - P4:08a 'Public garden' held (P4:08b full row carries baked credit + MONUMENT)
  - P5:06b '1853' trimmed to 429.63 s (row boundary) before P5:07a archive photo
  - P5:07a Snow L0058154 Wellcome credit restored on screen (434.80-437.60 s) and
    stale Snow 1858 book source replaced
  - P3:09a Ether Dome credit reconciled from 'Getty / Commons' to
    'Southworth & Hawes (1847), Google Art Project / Public domain'
"""
import hashlib
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
WHO_S = 3.2
CARD_S = 2.0


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def sha_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load():
    plan = json.loads((HERE / "PICTURE_PLAN_v03.json").read_text())
    raw_path = HERE.parent / plan["vo_lock"]["stt_raw"]
    stt = json.loads(raw_path.read_text())
    words = [
        dict(word, raw_index=index)
        for index, word in enumerate(stt["words"])
        if word["type"] == "word"
    ]
    sources = json.loads((HERE / "ASSEMBLY_SOURCES_v01.json").read_text())
    return plan, words, raw_path, sources


def load_baked_manifests():
    """Load the authoritative 26-row baked media manifests (17 KEEP + 9 J5662/J5842 repairs).

    J6252: v05c/v10c (J5842) override v05/v10 (J5662). Raises if any of the four
    J5841-rejected hashes is selected or any J5842 repaired row is not bound to its
    exact v05c/v10c hash.
    """
    v03 = json.loads((HERE / "FREE_GRAPHICS_MANIFEST_v03.json").read_text())
    v04 = json.loads((HERE / "REMAINING_GRAPHICS_MANIFEST_v04.json").read_text())
    v05 = json.loads((HERE / "GRAPHICS_REPAIRS_MANIFEST_v05.json").read_text())
    a06 = json.loads((HERE / "ARCHIVE_COMPOSITES_v06.json").read_text())
    a07 = json.loads((HERE / "ARCHIVE_COMPOSITES_v07.json").read_text())
    a08 = json.loads((HERE / "ARCHIVE_COMPOSITES_v08.json").read_text())
    a09 = json.loads((HERE / "ARCHIVE_COMPOSITES_v09.json").read_text())
    a10 = json.loads((HERE / "ARCHIVE_COMPOSITES_v10.json").read_text())
    v05c = json.loads((HERE / "GRAPHICS_REPAIRS_MANIFEST_v05c.json").read_text())
    a10c = json.loads((HERE / "ARCHIVE_COMPOSITES_v10c.json").read_text())

    by_row = {}
    for src_name, data in [
        ("FREE_GRAPHICS_MANIFEST_v03.json", v03),
        ("REMAINING_GRAPHICS_MANIFEST_v04.json", v04),
        ("ARCHIVE_COMPOSITES_v06.json", a06),
        ("ARCHIVE_COMPOSITES_v07.json", a07),
        ("ARCHIVE_COMPOSITES_v08.json", a08),
        ("ARCHIVE_COMPOSITES_v09.json", a09),
        # J5662 repairs override the 9 flagged rows
        ("GRAPHICS_REPAIRS_MANIFEST_v05.json", v05),
        ("ARCHIVE_COMPOSITES_v10.json", a10),
        # J5842 (J6252 binding): exact v05c/v10c repairs override the four J5841 failures
        ("GRAPHICS_REPAIRS_MANIFEST_v05c.json", v05c),
        ("ARCHIVE_COMPOSITES_v10c.json", a10c),
    ]:
        for r in data["rows"]:
            rec = dict(r)
            rec["_manifest"] = src_name
            if rec["path"].startswith("/Users/benjaminoats/_desk/J2563/free_graphics_v04/"):
                rec["path"] = (
                    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
                    "011_Surgery-Before-Anaesthesia/07_Edit-Project/J2563_free_graphics_v04/"
                    + pathlib.Path(rec["path"]).name
                )
            by_row[r["row_id"]] = rec
    check_binding(by_row)
    return by_row


# J5841 QA rejected these four J5662 renders (BINDING_PROBE.json, Chief review 17 Dec 2026).
REJECTED_J5841_SHA256 = {
    "P1:07a_cg_three_chapters_map": "8a4f63695e1955d93601edfd371a668f15c341becbd41b9f594c44a10ac43bc4",
    "P2:07b_cg_timeline_42yr": "e96a49eac4bf497804f47bffb853740939938f7d820997fc2df4269260c9d071",
    "P4:06a_cg_master_timeline": "b15c99308dab99db7bcf830e141b1f19dc75e4b032159eadacdecac86d9c0a2f",
    "P3:09a_arch_ether_dome_1847": "359df54fd7a9fdcbb10662d943e3bd4ae304f4b62a90f976da5ab65526bd80ef",
}
# Exact J5842 repaired hashes the loader must select for those rows.
REPAIRED_J5842_SHA256 = {
    "P1:07a_cg_three_chapters_map": "5c12298a3ab2577854784f0fce34691ec480b729100a0cf95abe4dba5e4893ef",
    "P2:07b_cg_timeline_42yr": "f624999f2e571fbf77839c3414e9642a88bf77ab84ceebf420b0eca3dec871f1",
    "P4:06a_cg_master_timeline": "d9e406f0cbc98ddb7dc99a6187533e7d3ae1997ffa76ff209a5297b40ba3ac87",
    "P3:09a_arch_ether_dome_1847": "036d9eab0169f1422349f3ee2b94b4f53a51461f4afc4930d2d2a1220ba0f98b",
}


class BindingError(RuntimeError):
    pass


def check_binding(by_row):
    rejected = set(REJECTED_J5841_SHA256.values())
    bad = sorted(rid for rid, r in by_row.items() if r["sha256"] in rejected)
    if bad:
        raise BindingError(f"J5841-rejected hash selected for {bad}")
    for rid, want in REPAIRED_J5842_SHA256.items():
        got = by_row.get(rid, {}).get("sha256")
        if got != want:
            raise BindingError(f"{rid} bound to {got}, expected J5842 repaired {want}")


def extract_baked_intervals(by_row):
    """Extract every burned-in text cue and burned-in credit interval across all 26 baked rows."""
    intervals = []
    for rid, r in by_row.items():
        for c in r.get("cues", []):
            if c.get("text"):
                intervals.append(
                    {
                        "layer": "baked_cue",
                        "render_path": "burned_in_media",
                        "row_id": rid,
                        "actual_row_id": rid,
                        "kind": c.get("kind") or "baked_label",
                        "text": c["text"],
                        "in_s": round(float(c["in_s"]), 3),
                        "out_s": round(float(c["out_s"]), 3),
                        "source_manifest": r["_manifest"],
                        "media_path": r["path"],
                        "media_sha256": r["sha256"],
                    }
                )
        if r.get("credit_cues"):
            for cc in r["credit_cues"]:
                intervals.append(
                    {
                        "layer": "baked_credit",
                        "render_path": "burned_in_media",
                        "row_id": rid,
                        "actual_row_id": rid,
                        "kind": "archive_credit",
                        "text": cc["text"],
                        "in_s": round(float(cc["in_s"]), 3),
                        "out_s": round(float(cc["out_s"]), 3),
                        "source_manifest": r["_manifest"],
                        "media_path": r["path"],
                        "media_sha256": r["sha256"],
                    }
                )
        elif r.get("credit_on_screen"):
            in_s = round(float(r["plan_in_s"]), 3)
            out_s = round(float(r["plan_in_s"]) + float(r["credit_seconds"]), 3)
            intervals.append(
                {
                    "layer": "baked_credit",
                    "render_path": "burned_in_media",
                    "row_id": rid,
                    "actual_row_id": rid,
                    "kind": "archive_credit",
                    "text": r["credit"],
                    "in_s": in_s,
                    "out_s": out_s,
                    "source_manifest": r["_manifest"],
                    "media_path": r["path"],
                    "media_sha256": r["sha256"],
                }
            )
    intervals.sort(key=lambda x: (x["in_s"], x["out_s"], x["row_id"]))
    return intervals


# Markers whose text is ALREADY rendered in baked graphic/archive media.
# They MUST NOT be emitted into external_overlays (removes duplicate render paths).
SUPERSEDED_BY_BAKED = {
    ("P2:07b_cg_timeline_42yr", "when"): (
        "P2:07b_cg_timeline_42yr",
        "March 1842",
        "Baked into J5842_graphics_v05c/P2_07b_cg_timeline_42yr.mp4 at 149.70-153.20 s (after Crawford Long WHO ends at 149.60 s). Unspoken 'Jefferson, Georgia, 30 March' stays held.",
    ),
    ("P2:09b_arch_long_1849", "when"): (
        "P2:09b_arch_long_1849",
        "7 years later",
        "Already baked into J2563_archive_composites_v06/P2_09b_arch_long_1849.mp4 at 168.68-170.68 s; external duplicate removed.",
    ),
    ("P3:05b", "label"): (
        "P3:05b",
        "ETHER",
        "Already baked into J2563_archive_composites_v07/P3_05b.mp4 at 222.44-223.94 s; external duplicate ETHER render path removed.",
    ),
    ("P4:02b", "fact"): (
        "P4:03a_arch_letheon_patent",
        "PATENT",
        "Already baked into J2563_archive_composites_v08/P4_03a_arch_letheon_patent.mp4 at 288.80-290.30 s; external duplicate PATENT render path removed. Unspoken 'No. 4,848' stays held.",
    ),
    ("P4:04c_cg_anesthesia_etymology", "label"): (
        "P4:04c_cg_anesthesia_etymology",
        "ANAESTHESIA",
        "Already baked into J2563_free_graphics_v03/P4_04c_cg_anesthesia_etymology.mp4 at 310.00-313.10 s (and 'Without feeling' 313.68-314.50 s); external duplicate ANAESTHESIA render path removed.",
    ),
    ("P4:06a_cg_master_timeline", "data"): (
        "P4:06a_cg_master_timeline",
        "1844 — Two years earlier / 1842 — Crawford Long",
        "Baked into J5842_graphics_v05c/P4_06a_cg_master_timeline.mp4 (dated master timeline: 328.42-330.70 s and 331.30-333.90 s); external duplicate render path removed.",
    ),
    ("P5:09b_cg_safety_stadium", "data"): (
        "P5:09b_cg_safety_stadium",
        "1 in 100,000 / 90,000 people",
        "Already baked into J2563_free_graphics_v03/P5_09b_cg_safety_stadium.mp4 (460.58-462.20 s and 464.16-465.74 s); external duplicate render path removed.",
    ),
}

ANCHORS = {
    ("P1:01a", "when"): "Before 1846",
    ("P1:01b", "label"): "fastest",
    ("P1:02a", "when"): "Europe and America",
    ("P1:03a", "who"): "Robert Liston",
    ("P1:04a", "when"): "autumn of 1846",
    ("P1:05a", "label"): "glass globe",
    ("P1:08a", "when"): "1840",
    ("P2:02a", "who"): "Humphry Davy",
    ("P2:02a", "when"): "1800 in Bristol",
    ("P2:02b", "label"): "nitrous oxide",
    ("P2:06a", "when"): "next morning",
    ("P2:07a", "who"): "Crawford Long",
    ("P3:02a", "who"): "Horace Wells",
    ("P3:03a", "when"): "The next day",
    ("P3:05a", "who"): "William Morton",
    ("P3:08a", "who"): "John Collins Warren",
    ("P4:04a", "who"): "Oliver Wendell Holmes",
    ("P4:05b", "who"): "Charles Jackson",
    ("P4:09a", "fact"): "doesn't name a single one of them",
    ("P5:02a", "when"): "21st of December 1846 in London",
    ("P5:04b", "who"): "James Young Simpson",
    ("P5:05a", "label"): "chloroform",
    ("P5:06b", "who"): "John Snow",
    ("P5:09a", "when"): "Today",
    ("P5:11a", "label"): "anesthetist",
}

TEXT = {
    ("P1:01a", "when"): "Before 1846",
    ("P1:01b", "label"): "FASTEST",
    ("P1:02a", "when"): "Europe & America",
    ("P1:04a", "when"): "Autumn 1846",
    ("P1:05a", "label"): "GLASS GLOBE",
    ("P2:06a", "when"): "The next morning",
    ("P3:03a", "when"): "The next day",
    ("P4:09a", "fact"): "No claimant named",
    ("P5:02a", "when"): "London, 21 December 1846",
}

EXTRAS = {
    ("P3:06a", "when"): [
        {
            "phrase": "sixteenth of October 1846",
            "text": "16 October 1846",
            "min_in_s": 226.68,
            "note": "16 October 1846 is spoken at 225.14-226.42 s during P3:05b, whose baked Wellcome credit runs to 226.68 s. Card starts cleanly at 226.68 s (P3:06a start) to preserve one-label-at-a-time with zero premature reveal.",
        }
    ],
    ("P4:04a", "when"): [
        {
            "phrase": "a month after",
            "text": "A month after",
            "note": "The narration says a month after the operation. 21 November 1846 is not spoken.",
        }
    ],
    ("P5:04b", "when"): [
        {
            "phrase": "next year in Edinburgh",
            "text": "Next year, Edinburgh",
            "note": "4 November 1847 is not spoken.",
        }
    ],
    ("P5:06b", "when"): [
        {
            "phrase": "1853",
            "text": "1853",
            "max_out_s": 429.63,
            "note": "7 April is not spoken. Ends cleanly at 429.63 s (P5:06b boundary) before P5:07a Snow inhaler archive plate.",
        }
    ],
}

# Explicit end-time clamps to clear adjacent baked credits cleanly while keeping >= 3.0 s WHO legibility
OUT_CLAMPS = {
    ("P3:05a", "who"): (218.70, "Ends cleanly at 218.70 s (3.08 s visible) so P3:05b baked Wellcome credit has zero overlap."),
}

HOLDS = {
    ("P1:03b", "fact"): "The narration says a few minutes. It does not say under 3 minutes, so that number stays off the card.",
    ("P1:04b_cg_stopwatch_scale", "data"): "The stopwatch line is not spoken. Three minutes and the egg comparison are not in the narration.",
    ("P1:05a", "when"): "Boston is spoken here, but 16 October 1846 is not. That date is scheduled when it is spoken later.",
    ("P1:09c", "when"): "One card at a time: 'nearly fifty years earlier' lands at 86.38 s, leaving only 0.42 s before the Chapter II card (P2:01_card_p02 at 86.80 s) — under the 0.8 s readability floor.",
    ("P2:05a_arch_laughing_gas_broadside", "when"): "Early 1800s is not spoken in this row.",
    ("P2:07b_cg_timeline_42yr", "data"): "The 42-year span and the working-lifetime comparison are not spoken.",
    ("P2:08a", "fact"): "The two-dollar price is not spoken.",
    ("P3:02a", "when"): "One card at a time: 'Hartford' is spoken at 176.66 s inside the 2.42 s Chapter III card (P3:01_card_p03, 175.66-178.08 s), and 'December 1844' is spoken during the Horace Wells WHO card (179.64-182.84 s).",
    ("P3:04a", "when"): "January 1845 is not spoken. Boston alone is not this date.",
    ("P4:02b", "when"): "12 November 1846 is not spoken. 'PATENT' is baked into P4:03a.",
    ("P4:08a", "when"): "One card at a time: 1868 is not spoken, and 'public garden' lands at 350.72 s during P4:08b_arch_ether_monument (349.50-354.80 s), which already carries baked Ether Monument credit and MONUMENT label across the full row.",
}

SCALE_HELD = {
    "P1:04b_cg_stopwatch_scale": "Boiling an egg is not spoken.",
    "P2:07b_cg_timeline_42yr": "A working lifetime is not spoken.",
    "P4:06a_cg_master_timeline": "Four years from the Georgia towel to the Ether Dome is not spoken.",
    "P5:09b_cg_safety_stadium": "Wembley is not spoken. The spoken comparison (90,000 people) is baked into P5:09b_cg_safety_stadium.mp4.",
}


def find_phrase(tokens, phrase):
    target = [norm(part) for part in phrase.split()]
    hits = [
        index
        for index in range(len(tokens) - len(target) + 1)
        if tokens[index : index + len(target)] == target
    ]
    return target, hits


def cue_from_phrase(plan, words, tokens, row, kind, phrase, text, note, extra):
    target, hits = find_phrase(tokens, phrase)
    if not hits:
        return None, {
            "row_id": row["row_id"],
            "kind": kind,
            "planned_text": row["markers"].get(kind, text),
            "status": "held",
            "reason": f"Exact spoken phrase not found: {phrase}",
        }
    start_at = hits[0] if kind == "who" else min(hits, key=lambda idx: abs(words[idx]["start"] - row["in_s"]))
    chosen = words[start_at : start_at + len(target)]
    reveal = chosen[-1]
    spoken_in_s = round(reveal["start"], 3)
    in_s = round(max(spoken_in_s, extra.get("min_in_s", spoken_in_s)), 3)
    item = {
        "layer": "external_overlay",
        "render_path": "external_overlay",
        "row_id": row["row_id"],
        "kind": kind,
        "planned_text": row["markers"].get(kind, text),
        "text": text,
        "anchor_text": " ".join(w["text"] for w in chosen),
        "word_indices": list(range(start_at, start_at + len(target))),
        "raw_stt_indices": [w["raw_index"] for w in chosen],
        "spoken_in_s": spoken_in_s,
        "in_s": in_s,
        "evidence_end_s": reveal["end"],
        "row_window_s": [row["in_s"], row["out_s"]],
        "status": "scheduled",
        "note": note,
    }
    if extra.get("max_out_s") is not None:
        item["_max_out_s"] = extra["max_out_s"]
    item["actual_row_id"] = next(
        other["row_id"]
        for other in plan["rows"]
        if other["in_s"] <= item["in_s"] < other["out_s"]
    )
    if item["actual_row_id"] != row["row_id"]:
        item["reconciliation"] = "Follows spoken word timing without changing J2659 row boundaries."
    return item, None


def build():
    plan, words, raw_path, sources = load()
    by_row = load_baked_manifests()
    baked_intervals = extract_baked_intervals(by_row)
    tokens = [norm(w["text"]) for w in words]
    rows = {r["row_id"]: r for r in plan["rows"]}

    proposed = []
    held = []
    superseded = []
    seen = set()

    for row in plan["rows"]:
        for kind, planned in row["markers"].items():
            if kind not in ("who", "when", "data", "fact", "label"):
                continue
            key = (row["row_id"], kind)
            seen.add(key)

            if key in SUPERSEDED_BY_BAKED:
                baked_row, baked_text, reason = SUPERSEDED_BY_BAKED[key]
                superseded.append(
                    {
                        "row_id": row["row_id"],
                        "kind": kind,
                        "planned_text": planned,
                        "baked_row_id": baked_row,
                        "baked_text": baked_text,
                        "status": "rendered_in_baked_media",
                        "reason": reason,
                    }
                )
                continue

            if key in HOLDS:
                held.append(
                    {
                        "row_id": row["row_id"],
                        "kind": kind,
                        "planned_text": planned,
                        "status": "held",
                        "reason": HOLDS[key],
                    }
                )
                continue

            extras = EXTRAS.get(key)
            if extras:
                for extra in extras:
                    item, missing = cue_from_phrase(
                        plan, words, tokens, row, kind, extra["phrase"], extra["text"], extra["note"], extra
                    )
                    if missing:
                        held.append(missing)
                    else:
                        proposed.append(item)
                continue

            phrase = ANCHORS.get(key)
            if phrase is None:
                held.append(
                    {
                        "row_id": row["row_id"],
                        "kind": kind,
                        "planned_text": planned,
                        "status": "held",
                        "reason": "No exact spoken phrase for this planned line.",
                    }
                )
                continue

            item, missing = cue_from_phrase(
                plan,
                words,
                tokens,
                row,
                kind,
                phrase,
                TEXT.get(key, planned),
                "Spoken phrase. Card starts on its last anchor word.",
                {},
            )
            if missing:
                held.append(missing)
            else:
                proposed.append(item)

    duration = plan["vo_lock"]["duration_s"]
    for item in proposed:
        length = WHO_S if item["kind"] == "who" else CARD_S
        out_s = round(min(item["in_s"] + length, duration), 3)
        if "_max_out_s" in item:
            out_s = round(min(out_s, item.pop("_max_out_s")), 3)
        clamp = OUT_CLAMPS.get((item["row_id"], item["kind"]))
        if clamp:
            clamp_t, clamp_note = clamp
            out_s = round(min(out_s, clamp_t), 3)
            item["note"] = (item["note"].rstrip() + " " + clamp_note).strip()
        item["out_s"] = out_s

    proposed.sort(key=lambda item: (item["in_s"], 0 if item["kind"] == "who" else 1, item["row_id"]))
    external_overlays = []
    for item in proposed:
        # Check against already scheduled external overlays
        conflict = next(
            (o for o in external_overlays if o["in_s"] < item["out_s"] and item["in_s"] < o["out_s"]),
            None,
        )
        if conflict and item["kind"] == "who" and conflict["kind"] != "who":
            visible = round(item["in_s"] - conflict["in_s"], 3)
            if visible >= 0.8:
                conflict["out_s"] = round(item["in_s"], 3)
                conflict["note"] = (conflict["note"].rstrip() + " Ends when the name card starts.").strip()
                conflict = None
        if conflict:
            item["status"] = "held"
            item["reason"] = (
                f"One card at a time. Overlaps external {conflict['row_id']}/{conflict['kind']} ({conflict['text']})."
            )
            held.append(item)
            continue

        # Check against ALL baked-in cues & baked-in credits
        baked_conflict = next(
            (b for b in baked_intervals if b["in_s"] < item["out_s"] and item["in_s"] < b["out_s"]),
            None,
        )
        if baked_conflict:
            raise RuntimeError(
                f"Unresolved conflict between external {item['row_id']}/{item['kind']} "
                f"[{item['in_s']}-{item['out_s']}] ({item['text']}) and baked "
                f"{baked_conflict['row_id']}/{baked_conflict['layer']} "
                f"[{baked_conflict['in_s']}-{baked_conflict['out_s']}] ({baked_conflict['text']})"
            )
        external_overlays.append(item)

    # Reconciled archive & portrait credits table (replaces stale Snow book & Ether Dome Getty wording)
    reconciled_overrides = {
        "archive_P3_09a_arch_ether_dome_1847": {
            "page_url": "https://commons.wikimedia.org/wiki/File:Southworth_%26_Hawes_(American,_active_1844_-_1862)_-_Use_of_Ether_for_Anesthesia_-_Google_Art_Project.jpg",
            "credit": "Southworth & Hawes (1847), Google Art Project / Public domain",
            "licence": "Public domain (PD-Art / PD-US-expired). Google Art Project 4147x3280 scan.",
            "reconciliation": "Reconciled from stale 'Getty / Commons' wording to approved Google Art Project file required by J2659.",
        },
        "archive_P5_07a_arch_snow_chloroform_1858": {
            "page_url": "https://commons.wikimedia.org/wiki/File:Snow-type_chloroform_inhaler,_London,_England,_1848-1870_Wellcome_L0058154.jpg",
            "credit": "Snow-type chloroform inhaler (1848-1870), Wellcome L0058154 / CC BY 4.0",
            "licence": "CC BY 4.0. Wellcome Collection photograph L0058154.",
            "reconciliation": "Replaced stale Snow 1858 book (Countway) source with approved JSON alternate Wellcome L0058154 inhaler photograph; restored on-screen credit at 434.80-437.60 s (after John Snow WHO ends at 434.74 s).",
        },
    }

    credits = []
    for asset in sources["assets"]:
        if asset["role"] not in ("archive", "portrait"):
            continue
        aid = asset["asset_id"]
        rid = asset["row_id"]
        ov = reconciled_overrides.get(aid, {})
        credit_text = ov.get("credit", asset.get("credit"))
        page_url = ov.get("page_url", asset.get("page_url"))

        if asset["role"] == "portrait":
            if not credit_text:
                credits.append(
                    {
                        "row_id": rid,
                        "kind": "portrait_credit",
                        "source_asset": aid,
                        "status": "held",
                        "render_path": "none_held",
                        "reason": "Held/unlicensed portrait — no approved credit/licence metadata; do not add.",
                    }
                )
                continue
            who = next((c for c in external_overlays if c["kind"] == "who" and c["row_id"] == rid), None)
            assert who is not None, f"Missing WHO card for approved portrait {aid}"
            credits.append(
                {
                    "row_id": rid,
                    "actual_row_id": who["actual_row_id"],
                    "kind": "portrait_credit",
                    "text": credit_text,
                    "in_s": who["in_s"],
                    "out_s": who["out_s"],
                    "source_asset": aid,
                    "page_url": page_url,
                    "status": "scheduled_with_name_card",
                    "render_path": "attached_to_who_card_when_portrait_used",
                    "parent_who_row_id": who["row_id"],
                    "word_indices": who["word_indices"],
                }
            )
            continue

        # Archive credit: take exact baked intervals from the authoritative 26-row manifests
        row_baked_credits = [b for b in baked_intervals if b["row_id"] == rid and b["layer"] == "baked_credit"]
        assert row_baked_credits, f"Archive row {rid} has no on-screen baked credit interval!"
        entry = {
            "row_id": rid,
            "kind": "archive_credit",
            "text": row_baked_credits[0]["text"],
            "intervals_s": [[b["in_s"], b["out_s"]] for b in row_baked_credits],
            "in_s": row_baked_credits[0]["in_s"],
            "out_s": row_baked_credits[-1]["out_s"],
            "source_asset": aid,
            "page_url": page_url,
            "status": "baked_on_screen",
            "render_path": "burned_in_media",
            "source_manifest": row_baked_credits[0]["source_manifest"],
            "media_sha256": row_baked_credits[0]["media_sha256"],
        }
        if ov.get("reconciliation"):
            entry["reconciliation"] = ov["reconciliation"]
        credits.append(entry)

    # Unified single interval schedule: ALL baked cues + ALL baked credits + ALL external overlays
    unified_timeline = sorted(
        baked_intervals + external_overlays,
        key=lambda item: (item["in_s"], item["out_s"], item["row_id"]),
    )
    overlaps = []
    for a_it, b_it in zip(unified_timeline, unified_timeline[1:]):
        if a_it["out_s"] > b_it["in_s"] + 1e-6:
            overlaps.append((a_it, b_it))
    assert not overlaps, f"Unified timeline has overlaps: {overlaps}"

    scales = [
        {
            "row_id": row["row_id"],
            "planned_text": row["markers"]["scale"],
            "status": "held" if row["row_id"] in SCALE_HELD else "scheduled",
            "reason": SCALE_HELD.get(row["row_id"], "Spoken with its data card."),
        }
        for row in plan["rows"]
        if "scale" in row["markers"]
    ]

    wellcome_archive_credits_on_screen = [
        c["text"]
        for c in credits
        if c["kind"] == "archive_credit" and "Wellcome" in c.get("text", "") and c["status"] == "baked_on_screen"
    ]

    return {
        "job": "J6252",
        "supersedes": "OVERLAY_CUE_SCHEDULE_v03.json",
        "timing_status": "legacy_J2659_row_timing_not_final_retime; final retime and combined cues stay with J5678, exact-window acceptance with J5669",
        "status": "unified_interval_schedule_requires_independent_review",
        "generation_authorized": False,
        "film_stage_approved": False,
        "spend_gbp": 0,
        "credits_used": 0,
        "plan_sha256": sha_file(HERE / "PICTURE_PLAN_v03.json"),
        "stt_sha256": sha_file(raw_path),
        "word_index_basis": "zero-based filtered type=word list; raw_stt_indices also recorded",
        "reveal_rule": "in_s >= start of last anchor word; never premature",
        "external_overlays": external_overlays,
        "baked_intervals": baked_intervals,
        "unified_timeline": unified_timeline,
        "superseded_by_baked": superseded,
        "held": held,
        "credits": credits,
        "scales": scales,
        "checks": {
            "unified_overlaps": 0,
            "external_overlaps": 0,
            "baked_overlaps": 0,
            "duplicate_external_render_paths": 0,
            "no_card_before_its_last_word": True,
            "max_external_card_s": max(round(c["out_s"] - c["in_s"], 3) for c in external_overlays),
            "wellcome_archive_credits_on_screen_count": len(wellcome_archive_credits_on_screen),
            "held_unlicensed_portraits_count": sum(
                1 for c in credits if c["kind"] == "portrait_credit" and c["status"] == "held"
            ),
            "film_stage_pass": False,
            "moving_video_review": False,
            "audio_review": False,
        },
        "render_notes": [
            "Render ONLY items in external_overlays on top of assembled video; never re-draw superseded_by_baked or baked_intervals.",
            "Portrait credits apply ONLY to the 3 approved Wellcome CC BY 4.0 portraits when portrait inserts are included on their parent WHO cards; never add the 7 held portraits.",
            "P1:07a opening timing remains dependent on J5663 Chief ruling; J4644 remains blocked until independent acceptance.",
        ],
    }


def main():
    result = build()
    out_path = HERE / "OVERLAY_CUE_SCHEDULE_v04.json"
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(
        f"Wrote unified schedule v04 — {len(result['unified_timeline'])} unified intervals "
        f"({len(result['external_overlays'])} external, {len(result['baked_intervals'])} baked), "
        f"{len(result['superseded_by_baked'])} superseded duplicates removed, "
        f"{len(result['held'])} held, {result['checks']['unified_overlaps']} overlaps, "
        f"{result['checks']['wellcome_archive_credits_on_screen_count']} Wellcome archive credits on screen."
    )


if __name__ == "__main__":
    main()
