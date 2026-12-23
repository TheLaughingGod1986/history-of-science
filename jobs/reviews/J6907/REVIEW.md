# J6907: non-maker KEEP/FIX review of J6855 start stills (HOS 011)

Reviewer: claudecode (non-maker; gemini made the stills in J6855). Reviewed 23 Dec 2026 UTC from full-size PNGs on the NAS plus zoomed crops (image input only; no audio or moving video claimed).
Folder: `02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J6855_start_stills_v01/` (NAS). No media in git.

## Receipts
- All four selected receipts: Nano Banana 2.1, 16:9, x1, High, "Generating will use 0 credits", `credits_debited` 0, balance 9980 -> 9980. GBP 0.
- No person names in any of the four prompts (roles only: surgeon, assistant, patient, monument).
- `shasum -a 256 -c SHA256SUMS`: every line OK. The four selected hashes match the J6907 brief.
- Attachments match the accepted references: P4:08a v05 `f622d64899af`, P4:09b v02 `031b750154e5`; P5:02b slot 2 = P5:02a t2 `a123d7ffa261`.

## Decisions

| Row | File | sha256 (12) | Decision | Notes |
|---|---|---|---|---|
| P4:09a | P4_09a_start_t2.png | 5384efc3d9a7 | KEEP | Same monument as P4:08a v05: turbaned robed kneeling figure holding the slumped figure, oak-leaf capital, twin red-brown granite shaft. Tighter, looking up; sculpture fills about 60 % of the frame height. No path, railings or pedestrians. No text or plaques. Two soft lampposts sit at the frame edges (the prompt asked for none), but they are out of focus and don't change the scene. Both takes used. |
| P5:02a | P5_02a_start_t2.png | a123d7ffa261 | KEEP | Same surgeon, theatre and inhaler as P4:09b v02. The take 1 fault is fixed: one continuous black tube plugged into the brass side fitting, running to the hourglass wooden mouthpiece. The assistant holds the mouthpiece against the sleeping patient's lower lip and chin. It sits a little below the mouth, but it still reads as giving ether. Hands and faces are clean. No vapour, text or gore. The gallery is all men in 1840s dress. Both takes used. |
| P5:02b | P5_02b_start_t1.png | fb049403b644 | FIX | The mouthpiece is the wrong prop. In P4:09b v02 and P5:02a t2 (the shot just before) it is a dark sculpted hourglass wooden mouthpiece. Here the assistant holds a narrow flared cup or trumpet. The mouthpiece is what this shot is about (lifted away from the patient), so the change is visible across the cut. Everything else passes: one tube, continuous, plugged into the fitting and running to the mouthpiece; the patient is the same man with eyes open looking up at the surgeon; the surgeon's face matches and his frock coat is on; no vapour, text or gore. 1 take left. t1 stays the fallback if t2 is worse. |
| P5:03b | P5_03b_start_t1.png | aba1d53157cc | KEEP | The surgeon's face, sideburns and coat match P4:09b v02. The inhaler, tube and hourglass mouthpiece on the stand match the anchor exactly. The open gesturing hand is clean, with five fingers. The gallery is all men in 1840s dress. No patient, vapour, text or gore. |

## FIX brief for J6855 P5:02b take 2
Keep everything in t1. Change one thing: the mouthpiece the assistant holds must be the same dark sculpted hourglass wooden mouthpiece as in Image 1 (P4:09b v02) and Image 2 (P5:02a t2), with its wide flat end and pinched waist. It must not be a narrow flared cup or trumpet. Same single continuous black tube from the brass side fitting into the mouthpiece.

Worker review only. The Chief rules on these; this is not a picture-stage PASS.
