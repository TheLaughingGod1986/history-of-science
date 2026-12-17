# J5881 — repository-root upload filter (closed allowlist)

Claude Code (worker), 14 December 2026, under Chief ruling J5879. Local verification only. No deployment, upload, Preview, rollback, alias, remote-setting, account, environment, database, OAuth, YouTube or Buffer change. J5876's one-attempt authorization was not used. No hosted PASS is claimed.

## What changed

- New repository-root `.vercelignore`: a closed allowlist. It excludes every top-level entry, re-includes `07_Content-Ops`, excludes everything in it, then re-includes only build inputs. A final deny list covers env, linkage, build output, credentials, logs and media, even inside re-included directories.
- This receipt and `verify_upload_filter.py`, the checker for the dry inventory.
- No application change. `git diff 2b599b4ee8b348e5f348d6663435a5b5fd22e4fd -- 07_Content-Ops` is empty. Current main (base `8ca5b89b`) differs from approved source `2b599b4` only by two receipt files: `jobs/reviews/J5855/RECEIPT.md` and `jobs/reviews/J5876/RECEIPT.md`. Neither is in the upload set.

## Included files (179 files, 1,274,344 bytes) and why

| Path under `07_Content-Ops/` | Build purpose |
|---|---|
| `package.json`, `package-lock.json` | Vercel `installCommand: npm install` |
| `vercel.json` | buildCommand, ignoreCommand, `git.deploymentEnabled: false` |
| `next.config.ts`, `tsconfig.json`, `postcss.config.mjs` | Next build, type-check, Tailwind/PostCSS |
| `prisma.config.ts`, `prisma/schema.prisma`, `prisma/migrations/**` (2) | `prisma generate` and `migrate deploy` in buildCommand |
| `scripts/with-direct-url.mjs` | wrapper called by buildCommand |
| `scripts/vercel-ignore-build.sh` | ignoreCommand in vercel.json |
| `src/**` (162) | application source, including `proxy.ts` (the holding guard) |
| `public/*.svg` (5) | static assets |

Excluded from the app: `.env.example`, `.gitignore`, `README.md`, `docs/`, `content/`, `tests/`, `vitest.config.ts`, `eslint.config.mjs` (Next 16 build does not lint), `prisma/seed.ts` (local seeding), and the other 39 local operator/test scripts in `scripts/`, including `holding-http-check.mjs`. Everything outside `07_Content-Ops` is excluded: studio films, `_archive`, `jobs`, `docs`, `studio`, `00_Brand`, `02_Video-Projects`, `04_Audio` and so on. The CLI reports 71 ignored entries.

Import check: application code has no import outside `07_Content-Ops`, and `outputFileTracingRoot` is the app directory. Earlier hosted builds (J2704 layout `deploy/07_Content-Ops`) uploaded only the app directory. Runtime reads of `../orbit-with-ben` or film folders happen only in local operator tools and are unchanged.

## Evidence (raw inventories kept local in `~/_desk/J5881/`, not committed)

All runs used `npx --yes vercel deploy --dry --json --prod` from the repository root of a clean worktree at `8ca5b89b` plus the filter, with local project linkage only. Every run exited 0.

1. **First attempt, 0 files.** Directory re-includes written as `!/dir/` (trailing slash) re-included nothing, because the CLI tests directory paths without a slash. Fixed by writing re-includes without a trailing slash. This shows the filter must be checked by a real dry run, not by reading the glob.
2. **Filter, 179 files / 1,274,344 bytes.** `verify_upload_filter.py`: dry set equals tracked allowlisted files (179/179). Missing 0, extra 0, outside app 0, not in allowlist 0, forbidden or media 0. Previous unfiltered inventory (J5876): 11,334 files / 423,895,357 bytes, including 890 media files.
3. **Forbidden fixtures.** 14 temporary dummy files (no secrets) were placed at: root `.env.*`; a film-folder `.png`; app-root `.env.*` and an unlisted `.txt`; in `src/`: `.env.*`, `.png`, `.log`, `.pem`, `.vercel/*.json` and `generated/*`; `public/*.mp4`; unlisted `scripts/*.ts` and `prisma/*.ts`; and `node_modules/*`. Dry result: 179 files, **0 fixtures included**, checker exit 0. Only these fixtures were removed afterwards, and `git status` matched its earlier state.
4. **Positive control.** One untracked `src/*.ts` file was included (180 files), and the checker flagged it as `extra_in_dry`. So the dry run reads the live tree, and the checker catches untracked material inside allowed directories. **A future root deploy must start from a clean checkout and pass this checker on a fresh dry run.**
5. **Build completeness.** The 179 dry-listed files alone were copied into an empty directory and built there with all DB env vars unset (`db_env_vars_present=0`). Steps: `npm install` OK, then the exact vercel.json buildCommand. `prisma generate` OK; `migrate deploy` skipped by design with no DATABASE_URL; `next build` compiled. Turbopack printed the same 5 "dynamic filesystem access" warnings as the J5855 DB-free baseline build. The holding test (`holding-http-check.mjs holding`) was then copied in **after** the build, as a test tool outside the upload set. Result: **282 passed / 0 failed, local DB sentinel 0, exit 0.**

That is a local DB-free rerun on the filtered file set. It is not a hosted result. The accepted J5850/J5875 gate (282/0/0) is unchanged. Hosted sentinel: **not observed**.

## Not verified here (required before any deploy)

Production database absence (metadata only), remote Git auto-deploy disabled, project/root linkage, the J5855 HTTP gates and the rollback target. All need a fresh check under the Chief's exact-source deployment amendment. The ignoreCommand compares git history and was not exercised by a CLI dry run.
