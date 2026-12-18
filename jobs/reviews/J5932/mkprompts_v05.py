#!/usr/bin/env python3
"""J5932: build PROMPTS_v05.json for HOS 011 P4:09a ONLY (J5931 Chief ruling, HOS PR #1103).
Copied from J5921 mkprompts_v04.py; argv[2] is now PROMPTS_v04.json. P4:08a and P5:15a texts are dropped (accepted).
--- v04 docstring ---
J5921: build PROMPTS_v04.json for HOS 011 P4:08a, P4:09a, P5:15a only (J5895 Chief ruling).
Shared constants, guided_style_lock and the J5737 suffix are copied verbatim from J5893 mkprompts.py; hashes asserted."""
import hashlib, json, sys
from pathlib import Path

def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()

OUT = Path(sys.argv[1])
v02 = json.load(open(sys.argv[2]))
v02p = {r["row_id"]: r for r in v02["rows"]}  # v05: this is PROMPTS_v04.json

# Base route text (HOS 006 _flow_still_v01.py STYLE_LOCK + still_prompt; 013 _mint_flow_v01_pass1.py look + core tail), unchanged there.
BASE_STYLE_LOCK = ("STYLE LOCK from the attached stills: the same premium Animistry-class 3D cartoon "
                   "look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light. "
                   "Use them for look only; do not copy their objects or layout.")
LANDSCAPE = "LANDSCAPE 16:9 wide single still frame, the opening frame of a shot."
LOOK = "History of Science locked look: premium Animistry-class 3D cartoon, finished materials, warm cinematic period light."
CORE_TAIL = " Opening frame only. No readable words, numbers, letters or text anywhere."
HARD_REJECT = ("HARD REJECT: photoreal photo, live-action, flat 2D, letterbox bars, watermark, text, "
               "captions, signs, UI, logos, Orbit orange robot, DNA helix.")
# J5737 Chief literal schematic / anti-leakage instruction, VERBATIM.
CHIEF_SUFFIX = ("The supplied schematic specifies placement and contact only. Rebuild every shape as a finished premium "
                "3D cartoon scene in the supplied house style. Do not reproduce schematic lines, red or blue markings, "
                "circles, axes, borders, stick figures or flat diagram fills.")

# v03 guide-assisted wrapper: replaces BASE_STYLE_LOCK for guide-assisted rows only (wrapper in the row driver,
# not an edit to the shared base). Attachment order fixed: 1-2 = house-style refs, 3 = clean v03 guide.
GUIDED_STYLE_LOCK = (
    "THREE ATTACHED IMAGES. Images 1 and 2 are house-style references only: match their premium Animistry-class "
    "3D cartoon look, rounded stylised shapes, soft finished materials and warm sunlit cinematic light. "
    "Use images 1 and 2 for look only; do not copy their objects or layout. "
    "Image 3 is NOT a style reference: it is the placement, shape and contact schematic for this shot. "
    "Follow image 3 for where each object sits, its outline shape, its proportions and which parts touch; "
    "do not take any colour, line or drawing style from image 3.")

MON_GROUP = ("a bearded man in a wrapped turban and a loose robe SITS facing us, knees wide apart, and his two knees are at clearly "
             "DIFFERENT heights: his knee on the viewer's RIGHT is drawn up HIGH, the highest point of his lap, a raised draped peak rising "
             "behind the youth's ribcage and hanging arm; his thigh on the viewer's LEFT slopes visibly DOWN so that knee sits LOW, near the "
             "slab's cut-off corner on the left. The high knee is on the viewer's right, never on the viewer's left; the knees are never level.")
MON_COLS = ("ONE single squat capital: a low, flat-sided horizontal stone block (octagonal in plan, straight vertical sides, no flare), "
            "wider than it is tall, its whole face covered in one dense continuous band of low carved oak-leaf relief that wraps both column "
            "tops together as one piece. Below it the shaft: ONE single solid monolith of polished warm red granite, a double-lobed "
            "shape like a figure-8 in section, carved from one block, lit evenly as one rounded mass with at most a faint soft "
            "mid-tone crease down its middle; it stands on ONE single unified stepped base collar. Never two separate columns, "
            "never twin base collars, never a dark vertical groove, line, stripe, notch, slit or cleft, and no sky or background "
            "visible anywhere inside the shaft.")
MON_NEVER = ("Never two separate capitals, never a bell-shaped or flaring capital, never twin rounded capitals, no corner scrolls or volutes, "
             "no Corinthian or Ionic capital, never two separate column shafts, never twin base collars, never a dark line or groove down the shaft.")

# v05 (J5931): P4:09a-only group/column/never blocks. Knee asymmetry reinforced; the column matches DSC04197
# (fused figure-8 with a natural shaded crease); the base-collar sentence is removed for this cropped close-up.
MON_GROUP_09A = ("a bearded man in a wrapped turban and a loose robe SITS facing us, knees wide apart, and his two knees are at clearly "
             "DIFFERENT heights: his knee on the viewer's RIGHT is drawn up HIGH, the highest point of his lap, a raised rounded draped peak "
             "rising directly behind the youth's ribcage and hanging arm; his thigh on the viewer's LEFT lies LOW and almost flat, down at the "
             "level of the slab top, so that knee rests LOW by the slab's cut-off corner on the left, with open blue sky above his left thigh "
             "and hip. Nothing tall rises over his left thigh: his left elbow stays tucked in against his own side, over his body, not over "
             "his left leg. The high knee is on the viewer's right, never on the viewer's left; the knees are never level.")
MON_COLS_09A = ("ONE single squat capital: a low, flat-sided horizontal stone block (octagonal in plan, straight vertical sides, no flare), "
            "wider than it is tall, its whole face covered in one dense continuous band of low carved oak-leaf relief that wraps both column "
            "tops together as one piece. Below it the shaft: ONE single solid fused monolith of polished warm red granite, a double-lobed "
            "shape like a figure-8 in section, two rounded lobes carved together from one block, with a natural soft vertical shaded crease "
            "where the two touching lobes meet. No air gap between the lobes, never two detached cylinders, never a pitch-black cutout slit, "
            "and no sky or background visible anywhere inside the shaft. The shaft runs straight down and cleanly out of the bottom of the frame.")
MON_NEVER_09A = ("Never two separate capitals, never a bell-shaped or flaring capital, never twin rounded capitals, no corner scrolls or volutes, "
             "no Corinthian or Ionic capital, never two separate or detached column shafts, never a black slit or gap down the shaft.")

ROWS_V04 = {
 "P4:08a": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, no text, no letters, no numbers, no watermark, 16:9. "
   "Morning in Boston Public Garden: a tree-lined gravel path leads to the Ether Monument, small in the centre of the frame with its whole "
   "height visible, framed by trees, lamp posts and low iron railings, a few distant strollers in period dress. Build the monument from the "
   "top down. 1) Crowning group in grey stone, one compact pyramid shape: " + MON_GROUP + " A limp, nearly nude youth with short curly hair "
   "KNEELS on the slab in the gap between the man's knees, in the centre of the group; the youth's body is upright but sagging backward "
   "against the man's chest, head dropped back toward the viewer's right, his head joined to his neck and shoulders in one continuous line, "
   "one arm hanging straight down over the man's raised right knee. The man looks down at him; one of the man's hands presses a small cloth "
   "flat against the youth's chest, touching it, and the man's other hand grips the youth's shoulder, touching it. The youth is vertical, "
   "never lying sideways across the man's lap; nobody stands, no hand floating in the air, the group is not mirrored. 2) Under the group, "
   "a flat grey stone slab with cut-off corners. 3) Directly under the slab, " + MON_COLS + " 4) A plain stone base with no inscriptions "
   "or reliefs, one stepped block under the single collar. " + MON_NEVER + " All signs and paper blank and unlettered."),
 "P4:09a": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, no text, no letters, no numbers, no watermark, 16:9. "
   "Option B: close daylight shot from a low angle looking up at the top of the Ether Monument against blue sky, autumn leaves on branches "
   "in the corners. Render the sculpture as a premium stylised 3D cartoon stone carving from an animated film: softly simplified rounded "
   "forms, smooth matte grey stone; not a photograph. Build it from the top down. 1) Crowning group, one compact pyramid shape: " + MON_GROUP +
   " A limp, nearly nude youth with short curly hair KNEELS on the slab between the man's knees, at the centre of the group: his body runs "
   "downward from his head at upper right to his knees at the centre of the slab, torso upright but sagging back against the man's chest, "
   "head dropped back toward the viewer's right, his head joined to his neck and shoulders in one continuous line, one arm hanging straight "
   "down over the man's raised right knee. The man looks down; one of his hands presses a small cloth flat against the youth's chest, "
   "touching it, and his other hand grips the youth's shoulder, touching it. The youth never reclines sideways, his legs are never folded "
   "across the slab, nobody stands, no hand floating in the air, the group is not mirrored. 2) A flat grey slab with cut-off corners, its "
   "underside visible from this low angle. 3) Under it " + MON_COLS + " The columns run out of the bottom of the frame. " + MON_NEVER +
   " No inscriptions."),
 "P5:15a": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, rich period wood, brass and glass textures, no text, "
   "no letters, no numbers, no watermark, 16:9. Sunlit Victorian hospital bench (no decade or city cue), a window behind at the far left, a brass compound "
   "microscope at the far right end. Build the Lister carbolic spray at the near left in this order. 1) An upright cylindrical brass boiler "
   "on its flat base, about as tall as the microscope, a straight wooden handle sticking out sideways from its left side, a small square cap "
   "on top. 2) A smaller clear glass solution bottle standing on the same bench line, tucked tight against the boiler's right side and "
   "partly behind it, the two round vessels overlapping in depth so no bench or background shows between them. 3) ONE small brass nozzle "
   "body held in the air just above the bottle: a short straight metal steam pipe runs sideways from the top of the boiler and ends inside "
   "this nozzle body, and a thin straight tube rises vertically out of the bottle's neck and ends inside the same nozzle body; both feeds "
   "join inside that single nozzle, with no T-joint outside it. 4) A shallow white enamel tray with a few steel instruments sits on the "
   "bench just to the right of the bottle, directly beneath the nozzle and the spray path, standing on the SAME midground bench line "
   "and the same depth as the boiler and bottle: its front edge level with their bases, never pulled forward toward the camera, "
   "never set back behind them. 5) The spray: a fine, tight, narrow cone of faint straight lines that begins exactly at the tip of the "
   "nozzle, as a point touching the metal, and angles steeply down and to the right, landing on the tray's bed among the instruments; its "
   "left and right edges land a little inside the tray's left and right rims, so the whole spray stays within the tray, with clear air "
   "above and past the tray's right rim. No gap between the nozzle and the spray, no spray starting in empty air, no second spray, no "
   "rays or mist beyond the tray, no billowing cloud, no spherical boiler, no bent pipe dipping into the bottle, no gap between boiler and "
   "bottle, no mist or rays touching the window sill, the back of the bench or the wall, and nothing in the air past the tray's right rim. "
   "The window is at the far left, well away from the spray. The bench is plain clean wood and the window sill is bare: NO green "
   "leaves, NO mint, NO plants, NO herbs, NO jars of leaves or herbs anywhere in the scene; at most one or two plain blank clear or "
   "amber bottles set far aside, or none. All labels and paper blank."),
}

ROWS = {
 "P4:09a": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, no text, no letters, no numbers, no watermark, 16:9. "
   "Option B: close daylight shot from a low angle looking up at the top of the Ether Monument against blue sky, autumn leaves on branches "
   "in the corners. Render the sculpture as a premium stylised 3D cartoon stone carving from an animated film: softly simplified rounded "
   "forms, smooth matte grey stone; not a photograph. Build it from the top down. 1) Crowning group, one compact pyramid shape: " + MON_GROUP_09A +
   " A limp, nearly nude youth with short curly hair KNEELS on the slab between the man's knees, at the centre of the group: his body runs "
   "downward from his head at upper right to his knees at the centre of the slab, torso upright but sagging back against the man's chest, "
   "head dropped back toward the viewer's right, his head joined to his neck and shoulders in one continuous line, one arm hanging straight "
   "down over the man's raised right knee. The man looks down; one of his hands presses a small cloth flat against the youth's chest, "
   "touching it, and his other hand grips the youth's shoulder, touching it. The youth never reclines sideways, his legs are never folded "
   "across the slab, nobody stands, no hand floating in the air, the group is not mirrored. 2) A flat grey slab with cut-off corners, its "
   "underside visible from this low angle. 3) Under it " + MON_COLS_09A + " " + MON_NEVER_09A +
   " No inscriptions."),
}
assert ROWS["P4:09a"] != ROWS_V04["P4:09a"]
assert "stepped base collar" not in ROWS["P4:09a"] and "stepped base collar" in ROWS_V04["P4:09a"]

def resolved(core_row):
    core = " ".join((core_row + " " + CHIEF_SUFFIX).split())
    return f"{GUIDED_STYLE_LOCK}\n{LANDSCAPE}\n{LOOK}\n{core}{CORE_TAIL}\n{HARD_REJECT}"

guides = json.load(open(sys.argv[3]))  # {file: sha256}
rows = []
for rid, p in ROWS.items():
    t = rid.replace(":", "_")
    full = resolved(p)
    rows.append(dict(row_id=rid, prompt=p, prompt_sha256=sha(p), prompt_v04_sha256=v02p[rid]["prompt_sha256"],
                     resolved_full_prompt_v04_sha256=v02p[rid]["resolved_full_prompt_sha256"],
                     chief_suffix=CHIEF_SUFFIX, brief=p + " " + CHIEF_SUFFIX, brief_sha256=sha(p + " " + CHIEF_SUFFIX),
                     resolved_full_prompt=full, resolved_full_prompt_sha256=sha(full),
                     guide=f"{t}_guide_v05.png", guide_sha256=guides[f"{t}_guide_v05.png"],
                     clean_guide=f"{t}_guide_clean_v05.png", clean_guide_sha256=guides[f"{t}_guide_clean_v05.png"],
                     attachment_order=["04_sunny_window_v01.jpg (house style)", "10_mint_jar_v01.jpg (house style)", f"{t}_guide_clean_v05.png (placement/shape/contact schematic)"]))
assert sha(GUIDED_STYLE_LOCK) == "f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929"
assert sha(CHIEF_SUFFIX) == "15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6"
doc = dict(job="J5932", producer="claudecode",
  status="PROPOSED v05 - P4:09a ONLY - for independent non-producer Chief review; no Create authorised; guide NOT to be attached to Flow until a Chief rules",
  revises="J5921 PROMPTS_v04.json (HOS PR #1096 head 1b6b6f9e, sha256 08356917) for row P4:09a only",
  ruling="HOS jobs/reviews/J5931/CHIEF_REVIEW.md + STILL_DECISION.json (gemini acting Chief, HOS PR #1103 f29123b8)",
  excluded_rows={"P5:07b": "v04 still 5f9d1ba7 ACCEPTED KEEP_START_ONLY (J5895)", "P4:08a": "v05 still f622d648 ACCEPTED KEEP_START_ONLY (J5931)",
                 "P5:15a": "v05 still a7c33f14 ACCEPTED KEEP_START_ONLY (J5931)"},
  never_attach=["P4_09a_still_v04.png fd8b27fd", "P4_09a_still_v05.png 5d43fec6", "any labelled guide", "any archive photo (incl. DSC04197)"],
  changes_vs_v04=["MON_GROUP -> MON_GROUP_09A: viewer-LEFT thigh LOW and almost flat at slab-top level, open sky above left thigh/hip, left elbow tucked in over his body; high viewer-RIGHT knee kept",
                  "MON_COLS -> MON_COLS_09A: fused figure-8 red-granite monolith with natural soft shaded crease where the lobes meet (DSC04197); no air gap / detached cylinders / pitch-black slit / background inside; runs cleanly out of the bottom of the frame; sentence 'it stands on ONE single unified stepped base collar' REMOVED",
                  "MON_NEVER -> MON_NEVER_09A: twin-base-collar and 'dark line or groove' bans dropped (no base in this crop; DSC04197 has a natural crease); bans black slit/gap and detached shafts instead",
                  "duplicate sentence 'The columns run out of the bottom of the frame.' folded into MON_COLS_09A"],
  base_route_unchanged=dict(style_lock=BASE_STYLE_LOCK, landscape=LANDSCAPE, look=LOOK, core_tail=CORE_TAIL, hard_reject=HARD_REJECT,
    note="Shared base _mint_flow_v01_pass1.py / _flow_still_v01.py are NOT edited. A future guide-assisted driver must send resolved_full_prompt literally (its own wrapper), replacing only the STYLE LOCK line with guided_style_lock."),
  guided_style_lock=GUIDED_STYLE_LOCK, guided_style_lock_sha256=sha(GUIDED_STYLE_LOCK),
  chief_suffix_verbatim=CHIEF_SUFFIX, chief_suffix_sha256=sha(CHIEF_SUFFIX),
  resolved_layout="guided_style_lock \\n landscape \\n look \\n (prompt + ' ' + chief_suffix, whitespace-collapsed) + core_tail \\n hard_reject",
  rows=rows)
OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print(OUT, sha(OUT.read_bytes()))
