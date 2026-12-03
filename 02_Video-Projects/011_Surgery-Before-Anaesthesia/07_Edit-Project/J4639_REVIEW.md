# J4639: independent review of the HOS 011 hybrid runner

Claude Code covering as delegated Chief from Codex, for J4639 only (J4146). 3 December 2026. Non-producer; none of this code is mine.

## Ruling: FIX

PR 904 at `23e4090b7c273860634b621f86688b5edff72c44` is **not merged and not released**. `generation_authorized` stays false. No pilot or bulk release exists. J4638 is reopened for a v02; J4639 and J4640 stay behind it. Zero Create, zero credits, no upload or schedule change.

The caps, cutover, one-take, plan and price logic are sound and must be kept. The defects below are in the live detection and recovery paths. Items 1-4 stop or may stop every Create; they fail safe. Items 5-7 are accounting and provenance defects.

## Blocking

1. **Settings overlay is closed when the guard reads it.** `configure_veo_settings` ends with Escape, on the prompt-pill path, and the guard then evaluates `EVIDENCE_JS` with no reopen. Models, prices, outputs, aspect, duration and the selected Frames tab are read from that overlay. The reviewed HOS 013 path reopens it (`open_overlay=True`). Reopen before the first evidence read, after the balance read.
2. **Balance.** `read_live_balance` can open and then close the account menu. The immediate second read then has `balances: []`, which `validate_ui` refuses. The base handles exactly this in `_resolve_evidence_balances`. Use it; keep the refusal of a conflicting or multiple reading.
3. **Omni duration.** The Flow adapter sets Omni length on `input[type=range][aria-label=Length]`, with value = seconds minus the minimum. It has no selected `8s` chip, so `durations == ['8s']` is not proved for 29 rows. Read the slider (value, min and displayed seconds) for Omni, and the chip for Veo. Exactly one proven 8 s reading is required.
4. **Resolution.** `720p` is read only from the Settings trigger's text. No recorded evidence shows that text carries it for either model, and the adapter clicks a `720p` control only for Omni, as a separate button. Read the selected control in the overlay. State what is authoritative for Lite. Do not drop the check without Chief.
5. **No-click outcomes are left as a pending shared charge.** If the final read says not ready, the target is missing or the attachment changed, no click occurred, yet the intent stays PENDING. That blocks Flow for every film and burns the row's only attempt. As in `guarded_create`, resolve `submitted=False` when no click provably happened; leave PENDING only when the click is ambiguous. `reserve` can also refuse after the immutable local intent is written: the row is then spent without a submission. Give a provable no-click row a recorded, reviewed way to be re-attempted; never loosen the limit for an ambiguous one.
6. **Recovery after a charge.** A lagging balance after a successful output raises before the receipt is written: file on disk, charge unposted, later rows refused, and the row cannot be rerun. A download timeout is the same. Add a reconcile/receipt step that never opens Create, covering (a) output present, charge posts later, and (b) output to be harvested. The PENDING_REVIEW receipt must not depend on the balance settling.
7. **`raw_download_sha256` is not raw.** `flow.generate_clip` already runs `strip_audio` before returning, so the hash is of the stripped file. Capture the download bytes' hash before stripping, or rename the field and say the raw hash is unavailable.
8. **Pilot-only release cannot be expressed.** The runner approval has no phase. Add `phases` (pilot review: exactly `["pilot"]`), enforced at submission; the remainder needs a later approval with `remaining` as well as the four KEEPs. Pin references in a separate merged approval so a reference change does not require re-approving unchanged code.
9. **Tests.** They feed ideal evidence (overlay open, `8s` selected and `720p` on the trigger) for Omni, so items 1-4 pass unnoticed. Add cases for closed overlay then reopened, empty balance after the account menu, the Length slider, no-click resolution, delayed balance and raw hash, driving the `run_batch` guard with a fake page.

## Operational holds outside the code

- **Nine CHARGED, unposted shared entries (liability 900 credits; HOS 008, 009, 013).** The runner correctly refuses while any exist. They need evidence-based reconciliation; a blanket posted mark is not allowed.
- **No start frames exist.** Studio-live holds only the two house style references. The four pilot stills must be made through the existing guarded still route at a verified zero price, not before 5 December 00:00 UTC, pinned in a manifest and reviewed by a non-producer. A paid still stops for Chief.
- **Merge method.** The approval requires its commit to be an ancestor of `origin/main`. A squash merge would orphan the head SHA: use a merge commit, or name the resulting main commit after checking bytes.

## Checked and accepted

- 18 tests rerun: pass. `plan`: 67 rows, caps 58/828/886, armed false, 0 Create. `submit` refuses unarmed, then refuses pre-cutover. PR was owner-authored, clean and green. No live-page settings test was possible: Playwright's connection did not complete, and a direct read of the open Flow home page shows no configured controls (guard reads empty, so would refuse). Items 3-4 are therefore from adapter code, not from seeing the Omni panel.
- Simulated evidence against the exact `validate_ui`: ideal Lite and Omni accept; closed overlay, empty balance, Omni without `8s` and missing resolution each refuse.
- All 67 prompts read. All share the one house prefix; no real names, injury or blood, on-screen text request or retired model. Rows with paper, dials or notebooks (P1:09c, P3:10a, P4:07a, P5:09a) carry ordinary text-invention risk for plate review, not a prompt stop. P2:03a and P3:07a name the Explorer without describing him, so identity rests on the start frame: check it against the master.
- Plan/ruling pins, 93 boundaries and the 26 free rows are enforced by `build`. Style-reference hashes are checked at run time.
- No picture, motion or audio was reviewed.

## Reviewed hashes (SHA-256; a record, not an approval)

| File | SHA-256 |
|---|---|
| hybrid_runner_v01.py | 14f0a7e8538b72f90976f1a575e741e70d30fd7fde1ac86884b8c93c769cc8e9 |
| prepare_hybrid_v01.py | 21a12ceecca01f931597b480066d3a3a3c3e528d84b30cd71a26c49f8da397f2 |
| HYBRID_SCOPE_v01_J4638.json | 86c52f544a375bba67ba9c015220dcd83904108b1e615e61950d4c5719f28c7b |
| PICTURE_PLAN_v04.json | 5b344b11e9a28bee4cdc227daf26ce5c96f6dd2ccce9b62fe81998876742cc9f |
| 013 _mint_flow_v01_pass1.py | 5ed943a0341c2952baad79d9b4d7955cf7efe9e34a72e753b363ad3f9d3d5f43 |
| orbit_flow_veo_ui.py | 6fa13f2701e3506988ab86cdec04a6368b6b4208b8cf5e5c17b7f9dece2e6037 |
| orbit_gemini_veo.py | 9b98af63f26462810353f00b9d7a4c845518ca12fc1c4d23a1b872401f13f7f8 |
| orbit_voice.py | ebe9fed0b36a5f530f1406baba92d99f4a9aea30b17967ead39bc6451dacaa63 |
| OWB scripts/cdp_tabs.py | 5baf88ea434e4026c22bad97e9c8be8941b42c5a65d43f3a3b4e99b99871d98b |
