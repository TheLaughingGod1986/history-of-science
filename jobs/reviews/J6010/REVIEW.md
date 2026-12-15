# J6010: Independent non-producer review of J6009 oak attribution quarantine repair

Gemini (`gemini`), specialist worker, 15 December 2026.

- **Independence:** `codex` produced the original J5972 oak driver (HOS draft PR #1120 at `4e960a2d7d70fbd69208f4cbeb7ac266764a45c8`); `claudecode` produced the J6009 quarantine correction (HOS draft PR #1133 at `2e55b5732dcca9113954ebcc47afe7e368aa079f`). `gemini` is independent of both producers.
- **Scope and authority:** Text/code review and offline test execution only (no audio or moving-video perception claimed). As a specialist worker, this is a recommendation only — not acceptance, not a merge, not a film-stage PASS, and not commissioning authority. Separate acceptance by a currently elected non-producer Chief (J6011) remains required. **J5972 stays held.** Zero browser attachment, zero Create, zero generation credit, zero NAS write, zero upload, and zero scheduling occurred.

## Recommendation: ACCEPT (offline preparation only)

HOS draft PR #1133 at exact head `2e55b5732dcca9113954ebcc47afe7e368aa079f` fully satisfies the J6008 elected-Chief FIX ruling (OWB PR #2020 merged at `0b41d76b530cd243a0d366951eae27f8d4592d2e`) and the J5978 independent review finding (OWB draft PR #2016 at `3d69cef1a9d58ec40d8ff8d612832dab4607c2f9`). Every post-Create balance, navigation, snapshot, original download/decode/hash, tile click, detail prompt readback, and attribution-evidence exception now quarantines any saved still via no-clobber hard-link + verify + unlink + directory sync, or fails closed preserving both paths and hashes when quarantine itself fails, then stops with `STOP`, zero success receipt, and zero automatic retry.

Nothing in this recommendation authorises arming `LIVE_AUTHORIZED`, attaching inputs, calling Create, spending credits, marking any still KEEP, passing any film stage, uploading, or scheduling. All eight J5968 image criteria, accepted stills (`P5:07b` `5f9d1ba7`, `P4:08a` `f622d648`, `P5:15a` `a7c33f14`), and existing holds remain unchanged.

---

## Exact commits, PR states, and file hashes verified

| Artefact | Exact commit / SHA-256 | Verified status |
|---|---|---|
| HOS PR #1133 (`claudecode/J6009-oak-quarantine` -> `main`) | `2e55b5732dcca9113954ebcc47afe7e368aa079f` (parent `78832a27b1aa0ed74e845e3daf928097c95b4036`) | OPEN draft, main-based, 26 files added (`jobs/reviews/{J5959,J5968,J5972,J6009}/` only) |
| HOS PR #1120 (`codex/J5972-oak-driver` -> `claudecode/J5968-p4-09a-prep-fix`) | `4e960a2d7d70fbd69208f4cbeb7ac266764a45c8` | OPEN draft, unmerged; `J5959`/`J5968`/`J5972` in #1133 match byte-for-byte (0-byte diff) |
| HOS PR #1118 (`claudecode/J5968-p4-09a-prep-fix` -> `claudecode/J5959-p4-09a-continuity-prep`) | `59ac2cb1c78350c3b73d60502389390e016a50f6` | OPEN draft, unmerged; `J5959`/`J5968` in #1133 match byte-for-byte (0-byte diff) |
| HOS PR #1116 (`claudecode/J5959-p4-09a-continuity-prep` -> `main`) | `3bd346fa72bf5f4c32bcba3ec3b0aad5401989bf` | OPEN draft, unmerged; `J5959` in #1133 matches byte-for-byte (0-byte diff) |
| OWB PR #2016 (`jobs/reviews/J5978/REVIEW.md`) | `3d69cef1a9d58ec40d8ff8d612832dab4607c2f9` | OPEN draft (J5978 FIX review) |
| OWB PR #2020 (`jobs/reviews/J6008/CHIEF_DECISION.md`) | `0b41d76b530cd243a0d366951eae27f8d4592d2e` | MERGED (J6008 Chief FIX ruling) |
| Shared base `_mint_flow_v01_pass1.py` | `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec` | Pinned and verified |
| `jobs/reviews/J5953/still_driver.py` @ `257e360e` | `780e52271346975a7a1481e9b6e8d8264f05b38f631c50d128a55113732d5e29` | 15/15 AST definitions match directly |
| `jobs/reviews/J5959/PROMPTS_v06.json` | `67144adc065d588e7ae0436c2ea9a8589f43d4d655340f191338de62e2d3800f` | Unchanged |
| `jobs/reviews/J5968/PROMPTS_v07.json` | `df2e70614b11f8550161f1becc58372d8c6850a16f453c9ec1fe225c03e3c0e2` | Unchanged |
| `jobs/reviews/J5972/PROMPTS_v08.json` | `761b10503fc793e88ea06e4b0d8af5a12c9206a6eef864a6f198d660b8bb198a` | Immutable original, pinned in J6009 |
| `jobs/reviews/J5972/still_driver.py` | `c064dbdc9cda628923075f494c39a75ecc4b381d4cddccfaff729a4fb61135a5` | Immutable original |
| `jobs/reviews/J5972/attrib.py` | `d7647c76a429863df76fd91e61fcac12545953aac9616def7cc4bf69d3e6225a` | Immutable original |
| `jobs/reviews/J6009/still_driver.py` | `c95a1c2df0f120988293f8871824e8a03fcd0455ad27c7ce0f3e308a43d5a4f6` | Reviewed repair |
| `jobs/reviews/J6009/attrib.py` | `d7647c76a429863df76fd91e61fcac12545953aac9616def7cc4bf69d3e6225a` | Byte-identical to J5972 |
| `jobs/reviews/J6009/test_offline.py` | `c364f3c567afb4c121d6077e07783b8ff93d7195f97967cb0a09544f6a88c56e` | 30/30 OK |
| `jobs/reviews/J6009/AST_LINEAGE.json` | `3ec190d315482ae34e59c6811c3805386fe22de9932cc9395700486420a3ff05` | 24/24 J5972 + 15/15 J5953 verified |
| `jobs/reviews/J6009/CHECKS_v09.md` | `ee34b37ac832e4bf25430dd1b2099e3bda86161129f5d72e97d9395e2b71a816` | Verified accurate |
| `jobs/reviews/J6009/DRY_RUN.json` | `4825d0526599f5fecc21cbe08f93e86a3a020d00e2a52380b466068fa2cd4ae6` | Exact match to fresh `dry-run` |
| `jobs/reviews/J6009/REBUILD.txt` | `6eb22ea1222ed486a8ce313c00a4eece30a2975827dba8c4a4b5a3f11a4f3468` | Exact match to fresh `mkprompts_v08.py --check` |

### Oak-only manifest and ordered NAS inputs (read-only verification)

- `prompt`: `b29dceaed24c8fb3d187e2cda9e01e0b814236246453050c58e2095fae46adb4`
- `brief`: `cb401596b6303a48b63bacda391150892066ac7101bffdb9816ed7df91bc3394`
- `resolved_full_prompt`: `82b1c3d79c8be70c128093699fb31dae6e3d408599bae75a79f5cbeeb1401b78`
- `suffix`: `1c0ad4774592ff98a9e533e0664ebb3b4b27878ba960fad3d0f8d64a92205d0f`
- `continuity_lock`: `ca602071d87d9735df9ccaac3054ef6bb64b052a462bcbe25b732376c9960bbe`
- Slot 1 (`J5931_guided_stills_v05/P4_08a_still_v05.png`): `f622d64899afce7b2501bc3a002ecec1cdfce372f8f079a9dff3ae9f6bd13294`
- Slot 2 (`_style_refs/04_sunny_window_v01.jpg`): `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45`
- Slot 3 (`J5932_geometry_guides_v05/P4_09a_guide_clean_v05.png`): `e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578`

---

## Independent verification results (detached worktree at `2e55b5732dcca9113954ebcc47afe7e368aa079f`)

All tests were executed offline with `/opt/homebrew/bin/python3` in an isolated detached worktree checked out at exact head `2e55b5732dcca9113954ebcc47afe7e368aa079f`:

1. **`jobs/reviews/J6009/test_offline.py`**: **Ran 30 tests — OK** (11 J5972 baseline tests + 19 post-Create quarantine fault-injection tests).
2. **`jobs/reviews/J5972/test_offline.py`**: **Ran 11 tests — OK** (immutable original test suite still passes).
3. **8 additional independent adversarial fault-injection probes** (in-memory / `tempfile.TemporaryDirectory`, zero repo or NAS writes) — **8/8 PASS**:
   - `os.unlink` failure after `os.link` succeeds -> `QUARANTINE_FAILED`, both `dest` and `.REJECTED_ATTRIBUTION.png` preserved with identical SHA-256, `STOP`, no receipt, `creates == 1`.
   - `_sync_dir` failure inside `quarantine()` after `os.unlink` -> `QUARANTINE_FAILED`, `.REJECTED_ATTRIBUTION.png` preserved with exact SHA-256, `STOP`, no receipt, `creates == 1`.
   - `page.evaluate('()=>document.body.innerText')` exception on detail page -> `QUARANTINED`, `STOP`, no receipt, `creates == 1`.
   - `page.wait_for_timeout` exception post-Create before snapshot -> `QUARANTINED`, `STOP`, no receipt, `creates == 1`.
   - `attrib.new_ids` returning `[]` (0 new media IDs) -> `attribution.json` `ok=false`, `QUARANTINED`, `STOP`, no receipt, `creates == 1`.
   - HTTP error (`ok=False`, HTML body) on `=s0` download -> `UnidentifiedImageError` -> `QUARANTINED`, `STOP`, no receipt, `creates == 1`.
   - Missing `ev['ui']['balances']` after `make_still` saves `dest` -> `KeyError` -> `QUARANTINED`, `STOP`, no receipt, `creates == 1`.
   - Upfront quarantine guard in `submit()` (tested in-memory with patched `LIVE_AUTHORIZED=True` and existing `.REJECTED_ATTRIBUTION.png`, no `attempt.json`) -> raises `SystemExit('STOP: quarantined output exists ...')` before writing `attempt.json` or entering `SharedFlowAccounting` / Playwright.
4. **Manifest rebuild (`mkprompts_v08.py --nas-root ... --check`)**: `CHECK OK`, byte-identical to `jobs/reviews/J6009/REBUILD.txt`.
5. **Offline dry-run (`J6009/still_driver.py dry-run`)**: byte-identical to `jobs/reviews/J6009/DRY_RUN.json` (`mode: "OFFLINE ONLY"`, `live_authorized: false`, `creates: 0`, `attachments: 0`).
6. **Env-arming refusal (`J5972_STILLS_SUBMIT=1 J6009/still_driver.py submit`)**: exit code `1`, `STOP: offline preparation only; independent review and separate Create authority required` before `setup_paths`, browser import, or `post_create_guarded`.
7. **Direct AST lineage audit**:
   - `J5972/still_driver.py` -> `J6009/still_driver.py`: 24/24 preserved function/class AST hashes match verbatim; only `submit` changed; exactly 4 new definitions added (`quarantine_path`, `quarantine`, `post_create_guarded`, `create_and_attribute`).
   - `J5953/still_driver.py` @ `257e360e` -> `J6009/still_driver.py`: 15/15 preserved function/class AST hashes match directly from git object `780e5227…`.
8. **Repository checks (`00_Brand/Channel-Setup/tools/check_all.sh`)**: **ALL CHECKS PASS** (durable desk handoffs, email ratchet, no media, status board in sync, ElevenLabs guard, `vo_check` word, `vo_endpoint`, `atempo` check, voice speed, contract tests, package-lint).
9. **Protected controls verified in code**:
   - `LIVE_AUTHORIZED = False` (appears once; `LIVE_AUTHORIZED = True` absent).
   - `SharedFlowAccounting` lock, `MAX_TOTAL_CREDITS = 0`, `floor = 0`, reservation `none:J5972-zero-credit-still`, durable pre-Create accounting (`durable_new_file` + `ensure_durable_dir` + readback), `recovery_check`, exact decoded-RGB `verify_chips` (no similarity fallback for JPEG), and `reject_duplicate` are all intact.
   - `02_Video-Projects/011_Surgery-Before-Anaesthesia/status.json` is untouched by PR #1133.

---

## Non-blocking residual notes (for J6011 and any future commissioning job)

1. **Post-attribution tail (disclosed in `CHECKS_v09.md`):** After `post_create_guarded` returns with verified `attribution.json` (`ok=True`), a `reject_duplicate` stop or `receipt.json` write failure leaves the attributed still at `dest` without a receipt, and the next run stops on `recovery_check`. This path is outside J6008's unverified-attribution quarantine scope and is transparently documented.
2. **Quarantine-record write error visibility (minor, fail-closed):** If `durable_new_file(EVID / f'{t}.quarantine.json', ...)` fails inside `quarantine()`, `rec['evidence_error']` is recorded in `rec` and `post_create_guarded` still raises `SystemExit('STOP: ...')` with `rec['state']`, `dest`, and `quarantine`; printing `evidence_error` in the STOP string is optional for a future commissioning revision and does not affect fail-closed preservation.
3. **Unchanged J5978 live risks (all fail closed):** Slot-2 JPEG decoded-RGB identity (never weaken to similarity), `CHIPS_JS` selector, and detail-page prompt marker remain unchanged.

---

## Next step

Hand to **J6011** for separate, currently elected non-producer Chief acceptance of HOS draft PR #1133 (`2e55b5732dcca9113954ebcc47afe7e368aa079f`). Stacked drafts #1116, #1118, and #1120 remain open and unmerged; J5972 remains held.
