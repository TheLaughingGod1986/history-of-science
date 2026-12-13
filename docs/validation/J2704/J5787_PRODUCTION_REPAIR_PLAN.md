# J5787: HOS Content Ops Production repair plan (read-only preparation)

Worker: claudecode, 13 Dec 2026 ~13:00Z. This plan is for the elected Chief to decide. It does **not** authorise a deployment.
Follows J2704 (PR #1064 merged as `6ddc855d`; evidence in PR comments 7670804095 and 7671801010).

**Not done in this job:** no resource provisioned, no env var set, no database migrated, no deploy, no account connected, nothing published, nothing spent. The Preview Neon store was not touched. No secret values were printed. Everything was read through the Vercel REST API (CLI auth token) plus public GETs.

## 1. What Production is today (read 13 Dec 2026 ~13:00Z)

| Item | Finding |
|---|---|
| Project | `history-of-science-content-ops` (`prj_GQglbnYl…`), team on the **Hobby** plan, softBlock none |
| Production deployment | `dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF`, built 9 Oct 2026 16:43Z from `5518d512`. That commit is no longer in HOS history (it was removed in the history rewrite), so the source of the live build can't be checked out. |
| Production domain | `history-of-science-content-ops.vercel.app` only (no custom domain) |
| Env vars | 21, **all Preview-only**. **Production has 0**: no DATABASE_URL/DIRECT_URL, no CONTENT_OPS_OPERATOR_PASSWORD, no ORBIT_TOKEN_ENCRYPTION_KEY, no PUBLISHING_DRY_RUN, no OAuth keys. |
| Public probes | `/` 500 · `/settings/connections` 500 · `/login` 200 ("CONTENT_OPS_OPERATOR_PASSWORD is not set on this deployment", so no one can sign in) · `/api/oauth/google/start` 307 to login · `/go/test-slug` 404 |
| Git deploys | Off in two places: `vercel.json` `git.deploymentEnabled: false`, and project `gitProviderOptions.createDeployments: "disabled"`. No deploy hooks. Merging to `main` does not deploy (none has since 9 Oct). |
| Crons | none defined |
| Storage | One Neon store, `hos-content-ops-preview` (Neon **Free** plan, region lhr1), connected to **preview only**. The Neon Free plan allows up to 100 projects, 0.5 GB each, 100 CU-hours per project, no card. |
| Deployment protection | none (`ssoProtection` null, no password protection) |
| Build | `vercel.json` runs `prisma generate && prisma migrate deploy && next build`. With no DATABASE_URL, `scripts/with-direct-url.mjs` **skips** migrate deploy (exit 0) and the build can still finish. With a DATABASE_URL set, **every Production build migrates that database**. |

Root cause of the home-page 500 (unchanged since J2704): there is no DATABASE_URL at runtime, and `src/app/page.tsx` always runs `prisma.longFormVideo.count()`.

## 2. Is the hosted app still needed?

**Not today.** Evidence:

1. **Real operator use is local.** On the Mini, `07_Content-Ops/.env` points DATABASE_URL at loopback Postgres (`localhost:5432`, which is running), APP_BASE_URL and GOOGLE_REDIRECT_URI at `localhost:3000`, and MEDIA_STAGING_MODE is `local_direct_upload`. The connected Google OAuth tokens and the film/publishing data live in that local database. Uploads (`youtube:package`) run locally. Nothing in the hosted app holds or feeds them.
2. **The only planned hosted purpose is the affiliate door** `https://history-of-science-content-ops.vercel.app/go/{slug}` (`00_Brand/Channel-Setup/HOS_CLOUD_INFRASTRUCTURE.md`, 28 Aug). It has never worked: `/go/*` needs the database, and the host has never had one. Outside `_archive/`, tests and that infra doc, no file in the repo uses a `/go/` URL. Specifically, no `02_Video-Projects` upload package or description does.
3. Nothing runs against it: there are no crons, no deploy hooks and no OAuth redirect.

So a broken Production costs nothing in function today. The 500 is a hygiene problem on a public URL that nobody links to.

## 3. Safety findings the Chief should know before any Production change

- **S1. Reads are public.** `src/proxy.ts` only gates mutating API calls and server-action POSTs. Every page GET (`/`, `/pipeline`, `/videos`, `/calendar`, `/analytics`, `/affiliate`, `/settings`) renders for anonymous users. On the Preview this is harmless because the database is empty. A Production database seeded with real film, analytics or affiliate data would publish all of it to the internet.
- **S2. Live publishing is the default when the variable is unset.** `isDryRun()` in `src/lib/env.ts` returns true only when PUBLISHING_DRY_RUN is `1/true/yes`. If the variable is unset or mistyped, publishing is **live**. Production has it unset today. Only the missing OAuth keys and the missing database stop a live publish there.
- **S3. Every build migrates.** Once a Production DATABASE_URL exists, any Production deploy runs `prisma migrate deploy` against it automatically. There is only one migration today (`20260815160000_init_postgres`), so the risk is low now, but later migrations would apply without review.
- **S4. Hobby plan terms.** Vercel Hobby is for non-commercial use. A hosted affiliate redirect for a monetised channel is arguably commercial use, and moving to Pro is real money (**Ben's gate**, not a config choice). Option A below has no affiliate traffic, so it does not raise this.
- **S5. The live build's source is gone** (`5518d512` was rewritten away). Instant rollback to `dpl_67ao5AXa` still works, because Vercel keeps the built artefact, and the project keeps the last 10 deployments. Neither path needs that commit's source.

## 4. Options

### Option A (recommended): database-free holding mode

Make Production honest and safe without any database: no new resources, no secrets, $0.

**Exact proposed code change** (one small PR in `07_Content-Ops`; no schema change):

1. New `src/lib/hosted-mode.ts`:
   ```ts
   /** True when this deployment has no database configured (e.g. HOS Production holding mode). */
   export function isDatabaseConfigured(): boolean {
     return Boolean((process.env.DATABASE_URL || "").trim());
   }
   ```
2. New `src/components/HostedHoldingNotice.tsx`: a static panel. "History of Science Content Ops runs on the studio machine. This hosted copy has no database and is read-only: nothing to see here." No data, no links to operator pages.
3. In `src/app/page.tsx`, before any `prisma.*` call: `if (!isDatabaseConfigured()) return <HostedHoldingNotice />;`.
4. In `src/proxy.ts`, at the top (after static paths): if `!isDatabaseConfigured()` and the path is not `/` or `/legal*` (and not `/_next`, `/favicon.ico`), return the holding notice as `503` with `Retry-After`. For APIs and `/go/*`, return JSON `{error:"hosted Content Ops not configured"}` with `503`. A single guard covers every DB page, so no 500 escapes, and OAuth start can't even reach the login redirect. Local and Preview are unaffected because they have DATABASE_URL.
5. **Fail-closed dry run (fixes S2 everywhere):** change `isDryRun()` so an unset value means dry run when `process.env.VERCEL_ENV` is `production` or `preview`. Live publishing on Vercel then needs an explicit `PUBLISHING_DRY_RUN=false`. Local behaviour (unset means live) is unchanged, so local `youtube:package` uploads keep working as documented. Add vitest cases for unset, `true` and `false` × `VERCEL_ENV` unset, `preview` and `production`.
6. Tests: `tests/hosted-mode.test.ts` covers the proxy returning 503 for `/pipeline`, `/api/publishing/jobs` (POST) and `/go/x` when DATABASE_URL is unset, and passing through when it is set.

**Functional limits:** the hosted app does nothing. No sign-in (no password env either), no `/go` affiliate door, no OAuth, no dashboards. That is exactly what Production effectively offers today, minus the 500.

**Verification (Chief or worker, after the PR merges):**
1. Local: typecheck, lint, the full vitest with the disposable loopback DB (`~/_desk/J2704cc/v2/run.sh` pattern, `127.0.0.1:55427`), and `check_all.sh`.
2. Unset DATABASE_URL locally and run `next build && next start`: `/` 200 with the holding text, `/pipeline` 503, `/go/x` 503, POST `/api/publishing/jobs` 503 (or 401), `/login` 200.
3. Hosted Preview first: `vercel deploy --target preview` (Preview still has its database, so the normal app must still work, and the J2704 `smoke.py` must still pass).
4. Production, only with the Chief's deploy authorisation: `vercel deploy --prod` from a clean worktree at the merged commit. Production still has **no** env vars, so migrate is skipped and nothing touches a database. Then re-run the probes in §1: `/` 200 holding, the rest 503, no 500s. Confirm Production env count is still 0.

**Rollback:** `vercel rollback dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF` (or `vercel promote` it) brings back today's exact state in seconds. Git rollback: revert the PR. Nothing stateful is created, so there is nothing else to undo.

**Cost / permissions:** $0. It uses the existing Vercel CLI login on the Mini. No sign-in, no money, nothing irreversible, so it needs no Ben gate.

### Option B: real Production with its own database (only when the affiliate door or remote operator access is actually wanted)

Not recommended now (§2). If the Chief later wants it, this is the shape:

1. **Database:** a **new** Neon store, e.g. `hos-content-ops-prod`, on the already-installed Neon marketplace integration, Free plan ($0, no card; 100-project allowance). Connect it to the **Production** environment only. Never connect it to Preview, and never repurpose `hos-content-ops-preview`. Not Supabase: the free-slot limit was already hit on 28 Aug.
2. **Production-only env**, new values generated on the Mini and never printed: `CONTENT_OPS_OPERATOR_PASSWORD`, `ORBIT_TOKEN_ENCRYPTION_KEY` (distinct from Preview and from local), `APP_BASE_URL=https://history-of-science-content-ops.vercel.app`, `PUBLISHING_DRY_RUN=true`. **No** Google, Meta, TikTok, X or Threads OAuth keys, so no account can connect.
3. **Prerequisite code first:** Option A steps 5 and 6 (fail-closed dry run) and a read gate. Extend `src/proxy.ts` so page GETs need operator auth, except `/login`, `/legal*` and `/go/*`. This addresses S1 before any real data lands.
4. **Migration / data compatibility:** a fresh empty database plus the single `init_postgres` migration, applied by the build's `migrate deploy`. There is no data to carry over. The local DB is **not** copied up: it holds OAuth tokens and operator data. Seed only the affiliate catalogue (`npm run db:seed`, `affiliate:apply-urls`) if the `/go` door is the goal.
5. **Backup:** run `pg_dump --schema-only` and `--data-only` right after the first seed into `~/_desk/<job>/` (not git). Rely on Neon's free-plan restore window only as a second layer, and check its current length when provisioning.
6. **Rollback:** promote `dpl_67ao5AXa` (or the Option A holding deploy), remove the Production env vars, and disconnect the store. Deleting the store is irreversible, so leave it to a separate decision.
7. **Gates:** Vercel Hobby commercial-use terms (S4). If the Chief judges affiliate redirects need Pro, that is real money, and **Ben decides**. No sign-in is needed beyond the existing Vercel CLI and marketplace login.

### Option C: leave Production as it is

Zero change and zero risk, but the public 500 stays and S2 stays latent. Not recommended, because Option A costs one small PR.

## 5. Recommendation

**Option A.** One code PR (holding mode plus fail-closed dry run on Vercel, with tests), validated locally and on Preview, then a Production deploy with **no env vars** if the Chief authorises it. Rollback is one command to `dpl_67ao5AXa`. No database, no money, no Ben gate. Revisit Option B only when a film actually needs the `/go/{slug}` door, and settle S4 first.

No external prerequisite is missing for Option A, so no typed hold is needed.

## 6. What the Chief decides

1. Accept Option A (or choose B or C).
2. If A: queue the code PR as an assembly job (the plan above is the brief). Production deploy authorisation is a separate, later decision after Preview validation, as the J5787 brief says.

Read-only probe scripts: `~/_desk/J5787/probe.py`, `probe2.py` (Mini, not in git; values never printed).
