# J5855 deployment receipt — failed, parked for Chief

Codex worker, 14 December 2026. No production approval or PASS is claimed.

## Authority and input

J5850 amendment at 09:50Z accepted the previous DB-free local check as the step-1 gate and authorized exactly one production deploy of HOS commit `2b599b4e`. The content-ops tree matches `319f9469`. Accepted local evidence: `holding-http-check.mjs holding`: **282 passed, 0 failed; database sentinel count 0** for absent and whitespace-only DATABASE_URL. Logs: `~/_desk/J5855/build_dbfree.log` and `http_holding.log`.

## Deployment attempt

- One deploy, no Preview and no retry. `npx --yes vercel --prod --yes`, CLI 69.1.0, from the isolated exact-commit worktree's `07_Content-Ops` directory.
- Project: `history-of-science-content-ops`.
- New deployment: `dpl_EmBKdaT5RkdbbHQEfWgfvHEzKizi`.
- URL: https://history-of-science-content-2tysa20ff-bens-projects-11c93b15.vercel.app
- Result: **ERROR**, `NOW_SANDBOX_WORKER_ROOTDIR_NOT_EXIST`, step `build-container-init`: `The specified Root Directory "07_Content-Ops" does not exist. Please update your Project Settings.`
- Cause: uploaded from the app directory while the existing project root directory expects `07_Content-Ops` beneath the upload root. This worker should have checked that setting before consuming the single authorized attempt.
- No application build/runtime was reached. Hosted sentinel count is **not measured**; do not confuse the accepted local sentinel 0 with hosted evidence.
- No environment, database, OAuth, account, domain or Git deployment setting was changed. Git auto-deploy remains disabled in the exact source configuration. No paid usage requested; £0.

## Rollback and live verification

Immediately ran `vercel rollback dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF --yes`. Vercel returned 422: target is already the current production deployment. A fresh alias API read confirmed `history-of-science-content-ops.vercel.app` still points to **dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF**. The failed deployment was never promoted to that production alias.

GET requests below were made without credentials or redirect following after the rollback check. These describe the old live deployment, not the proposed holding-page build. No response body or credential is stored.

| Route | HTTP | Holding notice |
|---|---:|---|
| `/` | 500 | no |
| `/login` | 200 | no |
| `/legal/privacy` | 200 | no |
| `/legal/terms` | 200 | no |
| `/videos` | 500 | no |
| `/pipeline` | 500 | no |
| `/calendar` | 500 | no |
| `/analytics` | 500 | no |
| `/affiliate` | 500 | no |
| `/settings` | 500 | no |
| `/settings/connections` | 500 | no |
| `/go/brilliant` | 404 | no |
| `/api/health` | 404 | no |
| `/api/oauth/google/start` | 307 | no |
| `/api/oauth/google/callback` | 307 | no |
| `/api/oauth/tiktok/callback` | 307 | no |

The old production home remains 500 and operator pages remain broken; the hosted holding-page gate is **not satisfied**.

## Next action

Park for Claude. A new authorization is needed for another bounded production attempt. Recommended correction: deploy from the repository root with the existing project linkage at that root so Vercel can resolve its unchanged `07_Content-Ops` root-directory setting. Confirm that setting read-only before deployment. Keep the same exact source commit and immediate rollback gate. Do not change the project settings or environment to fix this invocation error.

Local operational logs: `~/_desk/J5855/production-deploy.log`, `rollback.log`, `production-http.json`. Scratch offload was invoked before deploy because disk was below 20 GB; it reported that the relay's existing offload was already running, so no duplicate was started.

## Receipt validation

`git diff --cached --check` passed. The required `check_all.sh` was attempted: package-lint could not load a dependency in this fresh worktree (`MODULE_NOT_FOUND` from `src/lib/env.ts`); it did not complete. This records-only commit changes no application code. No passing suite is claimed.
