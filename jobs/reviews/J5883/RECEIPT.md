# J5883 receipt: one repository-root production deploy of a71adaae

Claude Code worker, 14 December 2026. This is a worker receipt for the elected Chief to review. No production PASS is claimed. J5876 and J5855 stay held until the Chief rules.

## Authority

Chief ruling J5881 (Gemini, acting Chief) authorised one bounded production deploy of HOS commit `a71adaae0df2a161dfbc5026e918a185d87f468c`, run from the repository root. It spends the one attempt J5876 had preserved.

## Preflight (all six passed before the deploy)

| # | Check | Result |
|---|---|---|
| 1 | Exact clean checkout | A fresh detached worktree at `a71adaae0df2a161dfbc5026e918a185d87f468c`. `git status` was clean. `git diff 2b599b4ee8b348e5f348d6663435a5b5fd22e4fd -- 07_Content-Ops` was empty. |
| 2 | Project identity and root directory | Local linkage was copied into `.vercel/project.json` at the worktree root only. It was never committed, and `.vercelignore` excludes it from the upload. The Vercel API (`/v9/projects`, read-only) shows name `history-of-science-content-ops` and `rootDirectory: 07_Content-Ops`. |
| 3 | No database in Production | Env-var metadata, by key and target only: 21 vars in total, all targeting `preview`. `production` has **0** vars and none of the six DB keys. Nothing was changed. |
| 4 | Git auto-deploy disabled | The source `07_Content-Ops/vercel.json` has `"git": {"deploymentEnabled": false}`. In the Vercel project API, `gitProviderOptions.createDeployments` is `"disabled"`, there are 0 `link.deployHooks`, and `link.type` is `github` with `productionBranch` `main`. |
| 5 | Rollback target | `/v4/aliases/history-of-science-content-ops.vercel.app` pointed to `dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF`. That deployment was READY, in production, on the same project. |
| 6 | Dry inventory from the repository root | `npx --yes vercel deploy --dry --json --prod` (CLI 69.1.0) exited 0. `verify_upload_filter.py` exited **0**: 179 files and 1,274,344 bytes, 179 tracked files expected, 71 ignored, 0 missing, 0 extra, 0 outside the app, 0 not in the allowlist, 0 forbidden. |

The team is on the Hobby plan with no soft block. Nothing was spent (£0).

## Deploy (one attempt)

- `npx --yes vercel deploy --prod --yes` was run once, from the repository root of the exact worktree. There was no Preview, no retry and no force flag.
- Deployment `dpl_8R3V4Y93G3xrJW9XAeN7s4RvW9Ss`, source `cli`, target `production`, state **READY**. Stage times: upload 0.8 s, queue 1.8 s, build 62.8 s.
- The build log shows `hasDATABASE_URL=false` and `hasDIRECT_URL=false`, and `prisma migrate deploy` was skipped because no DATABASE_URL was set at build time.
- Alias read back through the API: `history-of-science-content-ops.vercel.app` now points to `dpl_8R3V4Y93G3xrJW9XAeN7s4RvW9Ss`.
- Read back after the deploy: `rootDirectory` and `createDeployments: disabled` are unchanged, and there are still 0 Production env vars.

## Hosted HTTP gate (production alias)

All requests were unauthenticated GETs with no redirect following. Only the status code and marker booleans were recorded; no response bodies were kept.

| Route | HTTP | Holding notice | Operator nav | Notes | Gate |
|---|---:|---|---|---|---|
| `/` | 200 | yes | no | | pass |
| `/login` | 200 | yes | no | | pass |
| `/legal/privacy` | 200 | no | no | legal text present | pass |
| `/legal/terms` | 200 | no | no | legal text present | pass |
| `/videos` | 503 | yes | no | Retry-After 3600 | pass |
| `/pipeline` | 503 | yes | no | Retry-After 3600 | pass |
| `/calendar` | 503 | yes | no | Retry-After 3600 | pass |
| `/analytics` | 503 | yes | no | Retry-After 3600 | pass |
| `/affiliate` | 503 | yes | no | Retry-After 3600 | pass |
| `/settings` | 503 | yes | no | Retry-After 3600 | pass |
| `/settings/connections` | 503 | yes | no | Retry-After 3600 | pass |
| `/go/brilliant` | 503 | yes | no | Retry-After 3600 | pass |
| `/api/health` | 503 | yes | no | Retry-After 3600 | pass |
| `/api/oauth/google/start` | 503 | yes | no | Retry-After 3600 | pass |
| `/api/oauth/google/callback` | 503 | yes | no | Retry-After 3600 | pass |
| `/api/oauth/tiktok/callback` | 503 | yes | no | Retry-After 3600 | pass |

No route returned 500, and no operator route returned 200. The same 16 routes, checked on the deployment's own URL, gave the same result.

A note on the checker: the first run of my gate script marked the 12 gated routes FAIL. Its rule wrongly rejected every status of 500 or above, which includes the designed 503 refusal. The responses were the same as above. I fixed the rule to accept only 503, 401 or a redirect, and to reject 200 and 500, then re-ran it. No gate condition in the brief failed, so I did not roll back. Both runs are kept locally.

## Rollback

No rollback was run. If the Chief wants to revert, the target is still READY: `vercel rollback dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF --yes`.

## Hosted database sentinel

This was not measured. Hosted DB connection attempts can't be observed from outside. The only hosted evidence is indirect: Production has 0 env vars, the build log shows no DATABASE_URL or DIRECT_URL, and migrate was skipped. The local sentinel 0 from J5881 is local evidence only.

## Limitations

- Only GET was tested on the hosted alias. HEAD, the restricted methods, server-action and near-miss probes were covered by the local `holding-http-check.mjs` run (282/0) and were not repeated on the hosted alias.
- The root `.gitignore` does not list `.vercel/`. The local linkage stayed untracked and uncommitted, and `.vercelignore` keeps it out of the upload.
- The CLI's 2FA advisory is an account setting for Ben. Nothing was changed.

Raw dry inventory, checker output, deploy output, build events and HTTP JSON are kept locally in the job's desk folder. None of them are committed.
