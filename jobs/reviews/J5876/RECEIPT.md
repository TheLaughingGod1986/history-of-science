# J5876 — repository-root upload preflight stopped

Codex worker, 14 December 2026. No deployment attempted; no production PASS claimed.

## Result

Stopped under brief step 2: unchanged source/configuration cannot provide the required media-free upload. The single production attempt remains unconsumed. J5855 remains held; its historical receipt is unchanged.

## Exact checks

- Clean detached checkout: `2b599b4ee8b348e5f348d6663435a5b5fd22e4fd`; git status was empty before local linkage.
- Existing project linkage copied locally to the repository root only. No remote settings changed.
- Read-only Vercel project API confirmed project `history-of-science-content-ops`, expected identity and `rootDirectory: 07_Content-Ops`.
- Exact source `07_Content-Ops/vercel.json` retains `git.deploymentEnabled: false`. API root setting was confirmed; a separate remote Git-deployment boolean was not exposed by the returned fields. No claim of independently verified remote disablement.
- CLI help documents `deploy --dry --json`: inspect source files without uploading or creating a deployment.
- Ran `npx --yes vercel deploy --dry --json --prod` from the repository root, exit 0. Local output: `~/_desk/J5876-upload-dry.json` (operational inventory only, not committed).
- Inventory: **11,334 files, 423,895,357 bytes**. `07_Content-Ops/` is present with **270 files**, so the root-directory issue is resolved locally.
- Inventory includes **890 media files, 303,140,268 bytes** (PNG/JPG/JPEG/WebP/MP4/MOV/MP3/WAV/SF2 extensions). Examples: `02_Video-Projects/009_The-Falling-Moon-Gravity/07_Edit-Project/review_J1192_motion/P01_03_table_three_strip.png` (13,287,949 bytes), and `02_Video-Projects/001_How-Did-We-Discover-Germs/05_Music/TimGM6mb.sf2` (5,994,284 bytes).
- Neither repository root nor app has a `.vercelignore`. The inventory includes studio film folders, archive material and review assets. Git ignores do not establish a safe deployment allowlist here; the actual CLI inventory is the evidence.
- Production environment/database metadata check was not completed because the upload precondition already failed. No secret values were requested or printed. It remains mandatory before any future deployment.
- Disk below 20 GB: invoked the prescribed checksum-safe NAS offload; it reported an existing relay offload already running, so no duplicate was started.

## Deployment and hosted evidence

New deployment ID: **none**. No Preview, production deployment, rollback, alias mutation or hosted test was performed. Production alias/current-state was not reverified in this preflight-only run. J5855 records the previous deployment/alias evidence; it must not be represented as a fresh read.

Accepted local gate remains **282 passed / 0 failed / local database sentinel 0** under J5850/J5875. It was not rerun. Hosted sentinel: **not observed**. No hosted holding-page success is claimed.

## Next

Chief review must authorize a bounded upload-filter change (for example a root `.vercelignore` allowlisting the app and excluding all environment/credential files and studio material) or another explicitly approved safe source packaging method. Current authorization prohibits source/config edits and explicitly requires stopping in this case, so no filter was added. Recheck the actual dry inventory, production database absence and remote Git auto-deploy before spending the preserved one-attempt deployment authorization.

No application changes, paid usage, YouTube changes or Buffer changes. Receipt-only validation: `git diff --cached --check`; no application test suite claimed.
