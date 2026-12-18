# HOS 011: reference and continuity bindings v03 (J5712)

Claude Code (claudecode), worker, 13 Dec 2026. This supplements v02 for the twenty J5707 `FIX_REFERENCE_BINDING_BEFORE_GENERATION` rows. It is not an authorisation and not a picture PASS. Nothing was generated (free routes included): GBP 0, 0 credits, no video, no upload. Codex is the independent reviewer, and the follow-up review decides the remaining still scope.

**v02 is unchanged.** It is `J5706_request_v02/ROW_MANIFEST_v02.json` at HOS PR1048 head `7e21ac2341e4c7b820cbd8dfbd154406a58a1269`, sha256 `fa1d4a7f…9e9bc680`. Every v03 row records the v02 source hash, used window and timeline unchanged, plus the sha256 of the v02 brief it replaces. No spoken line, source window, timeline or original media changes. There was no new research and no new candidate search. Every binding comes from the accepted J5667 v02 / J5684 cache or the HOS repo.

Files: `BINDINGS_v03.json` (machine-readable, 20 rows) and `build_bindings_v03.py` (it rebuilds the JSON from v02 plus the cache and fails on any hash mismatch).

## Bound references (paths, hashes, use terms)
Cache: `~/_desk/J5684/` (the J5684-verified J5667 cache). Durable NAS copy: `studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5712_bindings_v03/references/`. Hashes were re-verified after the copy.

| Key | File | sha256 | Source | Rights |
|---|---|---|---|---|
| wells | wells.jpg | 34e7183c…dfc502be | Commons Horace_Wells_Portrait.jpg, posthumous 1870s oil (SRC-20) | PD |
| morton_M0010199 | morton_M0010199.jpg | 8ca6783f…ef2d1ff1 | Wellcome M0010199, Peirce litho, undated (SRC-21) | Wellcome CC BY 4.0 |
| liston_L0012831 | liston_L0012831.jpg | 21abd477…f0e7c575 | Wellcome L0012831, C. Turner 1840 (SRC-23) | Wellcome CC BY 4.0 |
| simpson | simpson.jpg | 55eb5c9b…36d80b35 | Commons James_Young_Simpson.jpg, Moffat c.1860 (SRC-24) | PD |
| warren_1855 | warren_1855.jpg | 0dc12a3f…355099cc | Commons Warren daguerreotype c.1855 (SRC-27) | PD |
| morton_globe_L0018234 | morton_inhaler_L0018234.jpg | 0331f382…0a5bb882 | Wellcome L0018234, c.1945 replica (SRC-26) | Wellcome CC BY 4.0 |
| squire_L0057829 | squire_L0057829.jpg | 3adae8ba…b0cf0665 (cache); canonical NAS J2563 v09 copy 749ef816…1dbc52a5 | Wellcome L0057829 copy (SRC-26) | Wellcome CC BY 4.0 |
| explorer | 01_Character/05_Generation-References/hos-explorer-reference-v01.jpg (same bytes as the locked sheet) | 24659dc1…e451476d | HOS character bible | studio-owned |

Use terms: under J5707 ("Do not feed archive pixels into the generated result; references constrain geometry"), portrait and apparatus references are for the still author and the independent reviewer to compare against. They are **not** attached as image inputs. The literal prompt carries the accepted textual spec. The Explorer reference is studio-owned and **is** attached for P3:07a, as the character bible requires. Liston L0057829 is apparatus only, never his portrait. This binding adds no on-screen archive reuse. J5662 keeps any credit decision.

## Characters (full specs, expanded into every literal prompt)
- **Wells** (P3:03a, P3:03b, P3:04b): the full J5667 §1 spec. Frock coat always on.
- **Morton** (P3:05a at 25; P3:06a and P3:06b at 27): the full M0010199 spec (bare upper lip, chin-strap beard, hair parted on his left, broad stock in a bow). The abbreviated "Morton27" clauses are expanded. The same-day costume is identical. 1846 facial hair stays FLAG.
- **Abbott** (P3:06b, P3:07a, P3:08a, P3:08b): the adult fictional reconstruction (J5684 ruling 3), in the same red-upholstered upright wooden chair.
- **Liston** (P4:09b, P5:02a, P5:02b, P5:03b): the J5667 §4 spec, age 52.
- **Simpson** (P5:04b, P5:05a, P5:05b): the full J5667 §5 spec. The abbreviated "Simpson" clause is expanded: dark collar-length hair, moderate dark side-whiskers, bare lip and chin centre, white cravat, evening lamp light.
- **Warren** (P3:08a, P3:08b): the J5667 P3:08a finding plus warren_1855 (68, gaunt, clean-shaven, thin grey-white hair). Age-adjusted.
- **Explorer** (P3:07a): the `[EXPLORER]` placeholder is replaced by the locked bible look, with the reference attached.
- **Supporting figures, as consistent fictional reconstructions, not claimed likenesses:** Riggs (P3:03a/b, kept distinct from Wells); Keith and Duncan (P5:05a/b, each distinct, identical across both rows); Squire the student (P5:02a); Churchill the patient (P5:02a/b).
- **Textual reconstruction scope only (no portrait in the accepted cache, and no archive hunt opened):** Long (P2:08a), Holmes (P4:04a), Jackson (P4:05b). Their facts are as in the v02 briefs.
- **Two-necked globe** (P3:06a, P3:06b, P4:05a): L0018234 geometry. Exactly two necks (air inlet plus valved lateral mouthpiece), damp sea sponges, no hose and no ring stand.

## Squire geometry
P4:09b, P5:02a, P5:02b and P5:03b carry the literal L0057829 geometry: a pear-shaped glass chamber packed with sponge, a brass cap and side tap, a wide conical flask, a black tube and a dark wooden mouthpiece. "Clear air" means no cloud or vapour. It does not mean removing the physical sponge, which stays visible.

## Continuity order (sequential; the first accepted NEW still anchors its siblings)
1. **Wells:** P3:03a first. Once it is accepted, its hash becomes the image input for P3:03b and P3:04b (P3:03b also anchors Riggs).
2. **Morton:** P3:05a, then P3:06a (anchored on P3:05a), then P3:06b (anchored on P3:06a for the same-day costume and the globe).
3. **Abbott:** P3:06b is the anchor for P3:07a, P3:08a and P3:08b. P3:08b is also anchored on P3:08a (Warren).
4. **Globe:** the accepted P3:06a anchors P4:05a.
5. **Liston:** P4:09b (Liston, Squire inhaler, theatre) anchors P5:02a, P5:02b and P5:03b. P5:02b is also anchored on P5:02a (Churchill).
6. **Simpson:** P5:04b anchors P5:05a and P5:05b. P5:05b is also anchored on P5:05a (Keith and Duncan).
7. **Single rows** P2:08a, P4:04a and P4:05b have no chain.

Gate: no sibling call goes ahead until each anchor's new still has been independently reviewed and accepted, and its sha256 is recorded. A rejected original plate, or a rejected new still, never becomes an anchor. If an anchor is rejected, its siblings wait and do not fall back to the old plate. Each row's `gate_before_call` field in the JSON says this.

## What this does not do
- No still or video calls, and no caps. Any still or video scope for these rows is a separate decision for the follow-up review or Chief.
- No change to the 12-row still job (J5711).
- No change to the P3:04b/P3:05a Omni coverage requirement (192 or more native frames), which is carried over unchanged from v02.
- No motion or audio perception is claimed. Reference checks are hash-level, and the portrait descriptions are the accepted J5667 v02 text.
