#!/usr/bin/env python3
"""J5712: build the v03 reference/continuity binding supplement for the twenty
J5707 FIX_REFERENCE_BINDING_BEFORE_GENERATION rows of HOS 011.

Reads the immutable v02 manifest (HOS PR1048 head 7e21ac23...) via git, the accepted
J5667 v02 continuity spec, and the hashed J5684 reference cache. Writes
BINDINGS_v03.json. Generates nothing. Run:
  python3 build_bindings_v03.py --repo <HOS checkout> --cache ~/_desk/J5684
"""
import argparse, hashlib, json, os, subprocess, sys

HEAD = "7e21ac2341e4c7b820cbd8dfbd154406a58a1269"
V02 = "02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5706_request_v02/ROW_MANIFEST_v02.json"
NAS_REF = ("/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/"
           "07_Edit-Project/J5712_bindings_v03/references")
STYLE = ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, rich period wood, brass and "
         "glass textures, no text, no letters, no numbers, no watermark, 16:9.")
BLANK = ("All paper, labels, books, bottles and documents blank and unlettered; any sourced wording is added in edit "
         "by J5662.")
CLEAR = ("Clear air: no smoke, steam, mist, vapour curls or visible gas anywhere (ether/chloroform depiction rule, "
         "J5684).")

# ---- reference files (J5667/J5684 accepted cache; Explorer from the HOS repo) -------------------------
REFS = {
    "wells": dict(file="packet/references/wells.jpg", sha256="34e7183c68009102da4f6091c4bf667a48c024937eb6fb268e4e2a13dfc502be",
                  source="Commons File:Horace_Wells_Portrait.jpg (posthumous 1870s oil by Charles Thomas Wells), SRC-20",
                  rights="Public domain"),
    "morton_M0010199": dict(file="source_cache/images/morton_M0010199.jpg", sha256="8ca6783f6884c0dd23c943242379d566e1142ffbabd1a6755a3ff49aef2d1ff1",
                  source="Wellcome M0010199 (bt6ygbx8), lithograph by J. H. Peirce after William Hudson Jr, undated; SRC-21",
                  rights="Wellcome Collection / CC BY 4.0"),
    "liston_L0012831": dict(file="source_cache/images/liston_L0012831.jpg", sha256="21abd4773153fa7703eff3a82ebbd76b8ce4480b650621be7b9bdaf0f0e7c575",
                  source="Wellcome L0012831, 1840 mezzotint by C. Turner; SRC-23",
                  rights="Wellcome Collection / CC BY 4.0 (J2659 credit text: 'Portrait: C. Turner (1840), Wellcome / CC BY 4.0')"),
    "simpson": dict(file="packet/references/simpson.jpg", sha256="55eb5c9bccbc86965e09cf67e0dc1cc3a192be51f417c4ee61238fc936d80b35",
                  source="Commons File:James_Young_Simpson.jpg, John Moffat photograph c.1860; SRC-24",
                  rights="Public domain"),
    "warren_1855": dict(file="source_cache/images/warren_1855.jpg", sha256="0dc12a3f1c024bade4b38516eb385030c2bfefc50837a235a75e43e5355099cc",
                  source="Commons File:John_Collins_Warren_daguerreotype_circa_1855.jpeg; SRC-27",
                  rights="Public domain"),
    "morton_globe_L0018234": dict(file="source_cache/images/morton_inhaler_L0018234.jpg", sha256="0331f382afdcf30a3c03a7f0d0d24a31594e5b810f63eb627e6343920a5bb882",
                  source="Wellcome L0018234, photograph of a c.1945 replica of Morton's 1846 two-necked ether inhaler (not an 1846 original); SRC-26",
                  rights="Wellcome Collection / CC BY 4.0 (never credit Wood Library-Museum)"),
    "squire_L0057829": dict(file="source_cache/images/squire_L0057829.jpg", sha256="3adae8ba8aed9bd5175019a5058a6b943fc4b35ff661e85e1dbd7968b0cf0665",
                  source="Wellcome L0057829, copy of the Squire-type 1846 ether inhaler (not an 1846 original); SRC-26",
                  rights="Wellcome Collection / CC BY 4.0",
                  canonical_path="/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J2563_archive_sources_v09/P5_03a_squire_L0057829.jpg",
                  canonical_sha256="749ef816af10cd35a5e43b84fa179f3ab150dcbbb075dfb167e635a61dbc52a5"),
}
EXPLORER = dict(repo_path="01_Character/05_Generation-References/hos-explorer-reference-v01.jpg",
                sheet_path="01_Character/01_Master-References/hos-explorer-character-sheet-v01.jpg",
                sha256="24659dc1d761e9371de9411ca8b56cd5ad3e2587674a8cbdf66a3b84e451476d",
                rights="Studio-owned channel character (locked sheet; CHANNEL_AUTHORITY.md rule 3)")

PORTRAIT_USE = ("Likeness reference for the still author and the independent still reviewer only. Per J5707 ('Do not "
                "feed archive pixels into the generated result; references constrain geometry') it is NOT attached as "
                "an image input to Nano Banana 2; the literal prompt carries the accepted textual spec. No on-screen "
                "reuse is created by this row; any on-screen use stays with the existing J2659 credited composites.")
APPARATUS_USE = ("Geometry reference for the still author and reviewer only; NOT attached as an image input (J5707). "
                 "Reference is a museum copy/replica, never to be described as an 1846 original.")

# ---- accepted full character specs (J5667 v02 CHARACTER_CONTINUITY.md + J5684 rulings) ------------------
SPEC = {
    "wells": ("Horace Wells reconstruction (J5684 ruling 1; J5667 v02 §1): age 29-30, medium build, medium-length wavy "
              "dark-brown hair fuller over the ears, naturally high forehead, trim dark side-whiskers along the upper and "
              "mid cheeks, bare clean-shaven upper lip and chin (no moustache, no chin beard), narrow dark-set eyes, "
              "straight medium nose; formal 1840s dark frock coat kept ON (never shirtsleeves), dark waistcoat, high white "
              "shirt collar, dark cravat. Identical face, hair and costume in P3:03a, P3:03b and P3:04b. Posthumous-portrait "
              "basis: reconstruction, not verified likeness."),
    "riggs": ("Dr John M. Riggs, consistent fictional period reconstruction (no portrait in the accepted cache; not a "
              "claimed likeness): Hartford dentist in his early thirties, visibly distinct from Wells - darker short "
              "straight hair combed flat, clean-shaven, slightly heavier build, plain grey-brown frock coat, buff "
              "waistcoat, white collar, black stock; holds period dental forceps. Identical in P3:03a and P3:03b; never "
              "morphs into Wells."),
    "morton25": ("W.T.G. Morton reconstruction anchored on Wellcome M0010199 (J5684 ruling 2; J5667 v02 §2): age 25, "
                 "clean energetic posture, full dark wavy hair parted cleanly on his left and curling near the ears, BARE "
                 "upper lip (no moustache), trim jawline/chin-strap beard framing lower cheeks and chin; formal 1840s dark "
                 "frock coat, dark waistcoat, high white shirt collar, broad dark cravat/stock tied in a full bow. Exact "
                 "1845 facial hair remains FLAG: reconstruction, not verified likeness."),
    "morton27": ("W.T.G. Morton reconstruction anchored on Wellcome M0010199 (J5684 ruling 2; J5667 v02 §2): age 27 on "
                 "16 Oct 1846, same face as the age-25 anchor two years older, full dark wavy hair parted cleanly on his "
                 "left and curling near the ears, BARE upper lip (no moustache), trim jawline/chin-strap beard framing "
                 "lower cheeks and chin; formal 1840s dark frock coat, dark waistcoat, high white shirt collar, broad dark "
                 "cravat/stock tied in a full bow. Costume 100% identical across P3:06a and P3:06b (same day). Exact "
                 "1846 facial hair remains FLAG: reconstruction, not verified likeness."),
    "abbott": ("Edward Gilbert Abbott, consistent adult fictional reconstruction (J5684 ruling 3; J5667 v02 §3): lean "
               "21-year-old working-class Boston printer with clearly adult proportions, never juvenile or childlike; "
               "medium-length natural messy brown hair, clean-shaven; plain open-collared pale off-white linen shirt "
               "unbuttoned to expose the LEFT side of the neck beneath the lower jaw, no coat or jacket, dark period "
               "trousers; seated UPRIGHT in the same 1840s red-upholstered wooden operating chair across P3:06b, P3:07a, "
               "P3:08a and P3:08b. Never a child, recliner or bed. Face, hair and upholstery colour are reconstruction "
               "choices, not a verified portrait."),
    "warren": ("John Collins Warren (J5667 v02 P3:08a finding; reference warren_1855.jpg, c.1855 daguerreotype, "
               "inspected): age 68 on 16 Oct 1846, elderly gaunt clean-shaven senior surgeon, thin straight grey-white "
               "hair across a high forehead, high white collar, dark cravat, dark frock coat (no white coat, no apron "
               "over modern dress). The c.1855 image is ~9 years later; exact 1846 appearance is an age-adjusted "
               "reconstruction."),
    "explorer": ("The Explorer, HOS channel side character on model (CHARACTER_BIBLE.md 'Look (lock)'; attach "
                 "hos-explorer-reference-v01.jpg as identity): young boy, messy wavy brown hair, large expressive eyes, "
                 "round thin gold wire-rim glasses, teal-blue long overcoat with gold atom pin on the lapel, tan "
                 "waistcoat, white shirt, dark brown floppy bow tie, brown trousers rolled at the cuffs, cream socks, "
                 "sturdy brown lace-up boots, brown leather satchel with brass compass on the strap. Single Explorer, "
                 "side character, silent picture; reject off-model (wrong coat colour, no glasses, adult redesign, Orbit "
                 "robot)."),
    "liston": ("Robert Liston (J5667 v02 §4, accepted with 6-year age adjustment; anchor Wellcome L0012831): age 52, tall "
               "and broad-shouldered commanding surgeon, high receding/balding domed forehead with dark-to-lightly-"
               "greying wavy hair curling around the temples and sides above the ears, trim dark-greying side-whiskers "
               "along the cheeks, bare clean-shaven upper lip and chin; formal 1840s dark double-breasted frock coat with "
               "wide lapels kept ON (never shirtsleeves), dark waistcoat, high white shirt collar, dark cravat/stock. "
               "Identical across P4:09b, P5:02a, P5:02b and P5:03b. Degree of greying is a reconstruction choice."),
    "squire_student": ("William Squire, medical student, consistent fictional period reconstruction (no portrait in the "
                       "accepted cache; not a claimed likeness): slim young man about 21, short light-brown hair, "
                       "clean-shaven, plain dark frock coat, white collar, dark stock; visibly distinct from Liston."),
    "churchill": ("Frederick Churchill, patient, consistent fictional adult reconstruction (J5667 v02 §4 supporting "
                  "continuity; no verified portrait): 36-year-old butler, medium build, short dark hair, clean-shaven, "
                  "plain white linen shirt, lying on the same wooden operating table; identical in P5:02a and P5:02b."),
    "simpson": ("James Young Simpson (J5684 ruling 6; J5667 v02 §5, age-adjusted from the c.1860 Moffat photograph): age "
                "36, broad-shouldered Scottish physician, slightly leaner and less grey than at 49, broad forehead, "
                "thick full wavy DARK hair to collar/nape length, moderate dark side-whiskers along the cheeks and jaw "
                "sides (never clean-shaven cheeks), bare upper lip and bare chin centre; formal 1847 dark frock coat, dark "
                "waistcoat, crisp white collar and white cravat; warm evening lamp-lit interior. Identical across P5:04b, "
                "P5:05a and P5:05b. Whisker fullness, hair colour and build remain FLAG reconstruction choices."),
    "keith_duncan": ("Drs George Keith and James Matthews Duncan, Simpson's two younger assistants (J5667 v02 §5 "
                     "supporting continuity), consistent fictional reconstructions, not claimed likenesses: KEITH - late "
                     "twenties, short straight mid-brown hair, clean-shaven, dark-green-black frock coat, grey waistcoat, "
                     "white collar, black cravat; DUNCAN - early twenties, slight build, curly dark-auburn hair, "
                     "clean-shaven, dark navy frock coat, black waistcoat, white collar, black cravat. Both clearly "
                     "distinct from Simpson and from each other; faces, hair and coats 100% identical between P5:05a "
                     "and P5:05b."),
    "long": ("Crawford W. Long, textual reconstruction scope only: country physician aged 26 in 1842 rural Georgia "
             "(fact already accepted in v02 brief), dark hair, clean-shaven, plain dark frock coat, white collar, dark "
             "stock. No portrait is bound in the accepted cache and no archive hunt is opened: reconstruction, not a "
             "claimed likeness."),
    "long_patient": ("Young male patient, fictional period reconstruction: early twenties, short brown hair, "
                     "clean-shaven, white shirt, brown waistcoat, seated on a plain wooden chair."),
    "holmes": ("Oliver Wendell Holmes Sr., textual reconstruction scope only (facts as in v02 brief: age 37 in Nov 1846, "
               "Boston study): slight build, clean-shaven face with dark sideburns, dark hair, dark frock coat, white "
               "collar, dark cravat. No portrait is bound in the accepted cache and no archive hunt is opened: "
               "reconstruction, not a claimed likeness."),
    "jackson": ("Charles T. Jackson, textual reconstruction scope only (facts as in v02 brief: age 41, Boston "
                "mineral-lined laboratory): wire-rimmed spectacles, dark receding hair, clean-shaven, dark frock coat, "
                "dark waistcoat, white collar. No portrait is bound in the accepted cache and no archive hunt is "
                "opened: reconstruction, not a claimed likeness."),
}

GLOBE = ("Morton's ether inhaler per Wellcome L0018234 geometry (c.1945 replica of the 1846 device; J5667 v02 SRC-26): "
         "a small hand-held clear glass globe with exactly TWO necks - an open/stoppered top air-inlet neck and a lateral "
         "neck with a dark valve collar and flanged glass mouthpiece - holding natural sea sponges damp with clear "
         "colourless liquid; no third neck, no long hose, no ring stand, nothing white or cloudy inside.")
SQUIRE = ("Squire-type ether inhaler per Wellcome L0057829 geometry (museum copy of the 1846 type): a pear-shaped glass "
          "upper chamber visibly packed with pale natural sponge, a brass cap with a small brass side tap, seated on a "
          "wide conical glass flask, a black flexible rubber tube running from the chamber to a dark wooden mouthpiece. "
          "The sponge is physically present; the glass and air are clear - no white cloud, vapour or mist inside or "
          "around the vessel. No spherical globe, no brass circulating loop, no cylindrical jar, no glass face cup.")

# ---- per-row bindings: (characters, apparatus, extra literal scene text, continuity group/order) ----------
ROWS = {
 "P2:08a": dict(chars=["long", "long_patient"], app=None, group="long", scene=None),
 "P3:03a": dict(chars=["wells", "riggs"], app=None, group="wells"),
 "P3:03b": dict(chars=["wells", "riggs"], app=None, group="wells"),
 "P3:04b": dict(chars=["wells"], app=None, group="wells"),
 "P3:05a": dict(chars=["morton25"], app=None, group="morton"),
 "P3:06a": dict(chars=["morton27"], app="globe", group="morton"),
 "P3:06b": dict(chars=["morton27", "abbott"], app="globe", group="morton+abbott"),
 "P3:07a": dict(chars=["explorer", "abbott"], app=None, group="abbott"),
 "P3:08a": dict(chars=["abbott", "warren"], app=None, group="abbott"),
 "P3:08b": dict(chars=["abbott", "warren"], app=None, group="abbott"),
 "P4:04a": dict(chars=["holmes"], app=None, group="holmes"),
 "P4:05a": dict(chars=[], app="globe", group="globe"),
 "P4:05b": dict(chars=["jackson"], app=None, group="jackson"),
 "P4:09b": dict(chars=["liston"], app="squire", group="liston"),
 "P5:02a": dict(chars=["liston", "squire_student", "churchill"], app="squire", group="liston"),
 "P5:02b": dict(chars=["liston", "churchill"], app="squire", group="liston"),
 "P5:03b": dict(chars=["liston"], app="squire", group="liston"),
 "P5:04b": dict(chars=["simpson"], app=None, group="simpson"),
 "P5:05a": dict(chars=["simpson", "keith_duncan"], app=None, group="simpson"),
 "P5:05b": dict(chars=["simpson", "keith_duncan"], app=None, group="simpson"),
}

# Literal scene lines. v02 scene wording is kept; [EXPLORER] placeholder and abbreviated clauses are expanded.
SCENE = {
 "P2:08a": "1842 rural Georgia office, country physician Crawford Long (26) holds a damp white towel over a seated young patient's nose and mouth; plain unlabelled amber bottle on the table.",
 "P3:03a": "Hartford dental office morning, Wells seated in a red plush dental chair with an oiled-silk gas bag on his lap; colleague John Riggs steps back holding forceps; nothing visible escaping from the bag.",
 "P3:03b": "Same Hartford office and red plush chair as P3:03a, Wells opens his eyes and touches his jaw in amazement, smiling at Riggs.",
 "P3:04b": "Steep wooden Boston gallery tiers, students lean over the brass rail jeering and waving blank notebooks; below, Wells lowers his head over his gas bag.",
 "P3:05a": "Lower gallery row of the same Boston room, young Morton (25) stands watching with narrowed determined eyes, not laughing.",
 "P3:06a": "16 Oct 1846 morning, Morton (27) hurries through double doors into the hospital operating dome cradling the two-necked glass ether globe in both hands; one continuous room, no table or stand overlapping his body.",
 "P3:06b": "Abbott seated upright in the operating chair, collar open at the left neck; Morton holds the same two-necked globe and places its lateral valved glass mouthpiece to Abbott's lips.",
 "P3:07a": "Front-row gallery rail of the Ether Dome: the Explorer leans on the rail watching adult Abbott's hand relax on the chair armrest below as he sleeps; the Explorer lowers his open brass pocket watch (blank dial, no numerals).",
 "P3:08a": "Warren leans over adult Abbott seated upright, working at the left side of the neck beneath the jaw in complete silence; gallery watches.",
 "P3:08b": "Warren straightens beside calm waking Abbott (same upright chair, small neat white linen dressing at the left neck under the jaw) and speaks to the tiers under the dome; period frock coats only, no white coats, no stethoscopes, no modern tubing.",
 "P4:04a": "Book-lined Boston study, 37-year-old Holmes dips a steel nib and writes on blank cream paper by window light (nib touches, no legible marks).",
 "P4:05a": "Daylight marble table, blank pamphlets and sealed blank petitions pile beside the two-necked glass globe as a gloved hand slams down a blank sheet; one single continuous composition with no change of shot.",
 "P4:05b": "Boston mineral-lined laboratory, Charles Jackson (41) points insistently at a blank open notebook beside a plain unlabelled bottle.",
 "P4:09b": "Pale winter daylight in a wooden London operating theatre, Dec 1846; the Squire-type inhaler stands ready on a small table by the operating table while Liston looks on.",
 "P5:02a": "Packed London theatre 21 Dec 1846; Liston (52) stands beside the patient Frederick Churchill (36) lying on the wooden operating table while medical student William Squire holds the dark wooden mouthpiece on its black tube to the patient's face; the Squire-type inhaler stands on the side table.",
 "P5:02b": "Same London table: the patient lies relaxed, the wooden mouthpiece lifted away, and he opens his eyes calmly toward Liston; the same Squire-type inhaler on the side table.",
 "P5:03b": "Liston gestures toward the Squire-type inhaler on its side table and addresses the packed London tiers.",
 "P5:04b": "Evening Edinburgh townhouse dining room, 52 Queen Street, Nov 1847, Simpson (36) holds up a small cut-glass bottle of clear liquid toward the lamp-lit room (lamp glow allowed; no flame smoke).",
 "P5:05a": "Same dining room, Simpson and his two young assistants Keith and Duncan lean over small glass tumblers at the dining table, sniffing; nothing visible rising.",
 "P5:05b": "Same room, the same three men (Simpson, Keith, Duncan) slumped peacefully on the carpet beside carved chairs.",
}

# Continuity order: first accepted NEW still per group is the hashed anchor for siblings.
ORDER = [
 dict(group="wells", anchor_row="P3:03a", siblings=["P3:03b", "P3:04b"], extra=["riggs: P3:03a anchor for P3:03b"]),
 dict(group="morton", anchor_row="P3:05a", siblings=["P3:06a"], extra=["P3:06a accepted still then anchors Morton27 costume + globe for P3:06b"]),
 dict(group="abbott", anchor_row="P3:06b", siblings=["P3:07a", "P3:08a", "P3:08b"], extra=["P3:06b also takes the P3:06a accepted still (Morton27 + globe)", "warren: P3:08a anchor for P3:08b", "chair: P3:06b anchor for all Abbott rows"]),
 dict(group="liston", anchor_row="P4:09b", siblings=["P5:02a", "P5:02b", "P5:03b"], extra=["P4:09b anchors Liston + Squire apparatus + theatre", "churchill/squire_student: P5:02a anchor for P5:02b"]),
 dict(group="simpson", anchor_row="P5:04b", siblings=["P5:05a", "P5:05b"], extra=["keith_duncan: P5:05a anchor for P5:05b"]),
 dict(group="globe", anchor_row="P3:06a", siblings=["P4:05a"], extra=["P4:05a globe matches the accepted P3:06a globe"]),
 dict(group="single", anchor_row=None, siblings=["P2:08a", "P4:04a", "P4:05b"], extra=["single-row characters: textual reconstruction only, no sibling chain"]),
]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "BINDINGS_v03.json"))
    a = ap.parse_args()
    raw = subprocess.check_output(["git", "-C", a.repo, "show", f"{HEAD}:{V02}"])
    v02_sha = hashlib.sha256(raw).hexdigest()
    v02 = {r["row_id"]: r for r in json.loads(raw)["rows"]}

    refs = {}
    for k, r in REFS.items():
        p = os.path.join(a.cache, r["file"])
        got = sha(p)
        if r["sha256"] and got != r["sha256"]:
            sys.exit(f"hash mismatch {k}: {got}")
        e = dict(r, sha256=got, cache_path="~/_desk/J5684/" + r["file"],
                 nas_copy=f"{NAS_REF}/{os.path.basename(r['file'])}",
                 use=APPARATUS_USE if k in ("morton_globe_L0018234", "squire_L0057829") else PORTRAIT_USE)
        e.pop("file")
        refs[k] = e
    ex = os.path.join(a.repo, EXPLORER["repo_path"])
    if sha(ex) != EXPLORER["sha256"]:
        sys.exit("explorer hash mismatch")
    refs["explorer"] = dict(EXPLORER, use=("Identity reference ATTACHED as an image input to the P3:07a still call "
                                           "(CHARACTER_BIBLE.md 'Prompt attach'): studio-owned character, not archive pixels."))

    char_refs = {"wells": ["wells"], "morton25": ["morton_M0010199"], "morton27": ["morton_M0010199"],
                 "liston": ["liston_L0012831"], "simpson": ["simpson"], "warren": ["warren_1855"], "explorer": ["explorer"]}
    app_refs = {"globe": ["morton_globe_L0018234"], "squire": ["squire_L0057829"]}
    app_text = {"globe": GLOBE, "squire": SQUIRE}
    anchor_of = {}
    for o in ORDER:
        for s in o["siblings"]:
            anchor_of.setdefault(s, []).append(o["anchor_row"])
    anchor_of["P3:06b"] = ["P3:06a"]  # Morton27 costume + globe from the accepted P3:06a still
    # supporting-figure anchors: the first accepted still showing them anchors later rows
    anchor_of["P3:08b"] = anchor_of["P3:08b"] + ["P3:08a"]   # Warren
    anchor_of["P5:02b"] = anchor_of["P5:02b"] + ["P5:02a"]   # Churchill
    anchor_of["P5:05b"] = anchor_of["P5:05b"] + ["P5:05a"]   # Keith + Duncan

    rows = []
    for rid, b in ROWS.items():
        v = v02[rid]
        parts = [STYLE, SCENE[rid]]
        parts += [SPEC[c] for c in b["chars"]]
        if b["app"]:
            parts.append(app_text[b["app"]])
        parts.append(BLANK)
        if v["clear_air_applies"]:
            parts.append(CLEAR)
        prompt = " ".join(parts)
        assert "[EXPLORER]" not in prompt
        bound = sorted({r for c in b["chars"] for r in char_refs.get(c, [])} | set(app_refs.get(b["app"], [])))
        textual = [c for c in b["chars"] if c not in char_refs]
        anchors = [x for x in anchor_of.get(rid, []) if x]
        rows.append(dict(
            row_id=rid,
            v02_source_sha256=v["current_plate"]["sha256"],
            v02_used_window_s=v["used_window_s"],
            v02_timeline_s=v["timeline_s"],
            j2659_window_unchanged=True,
            clear_air_applies=v["clear_air_applies"],
            characters=b["chars"],
            bound_reference_keys=bound,
            image_inputs_at_still_call=(["explorer"] if "explorer" in b["chars"] else []) +
                                       [f"ACCEPTED_STILL:{x}" for x in anchors],
            textual_reconstruction_only=textual,
            continuity_group=b["group"],
            sibling_of_anchor_rows=anchors,
            gate_before_call=("none: this row is a group anchor; its still is reviewed before any sibling call"
                              if not anchors else
                              f"STOP unless the NEW still for {', '.join(anchors)} is independently accepted and its sha256 is "
                              "recorded here; attach that accepted still as the continuity image input. A rejected original "
                              "plate or a rejected new still is never an anchor."),
            v02_prompt_sha256=hashlib.sha256(v["start_still"]["brief"].encode()).hexdigest(),
            prompt_v03=prompt,
            generate_in_this_job=False,
        ))
    out = dict(job="J5712", version="v03-bindings", supplements=dict(manifest=V02, head=HEAD, sha256=v02_sha),
               v02_unchanged=True, generation_done=False, credits_spent=0, cash_gbp=0,
               scope_rows=len(rows), references=refs, continuity_order=ORDER, rows=rows)
    with open(a.out, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(a.out, len(rows), "rows; v02", v02_sha)


if __name__ == "__main__":
    main()
