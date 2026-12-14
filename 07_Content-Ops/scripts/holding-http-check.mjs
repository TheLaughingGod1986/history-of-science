#!/usr/bin/env node
/**
 * Assertion-based HTTP integration check for the proxy guard (J5825/J5829).
 *
 * Runs against the BUILT app (`next build` first) by starting `next start`
 * on a loopback port and sending real HTTP requests, so Next's matcher is in
 * the path (unit tests call proxy() directly and cannot see matcher gaps).
 *
 *   node scripts/holding-http-check.mjs holding      # DATABASE_URL absent, then whitespace-only
 *   node scripts/holding-http-check.mjs configured   # uses the caller's loopback DATABASE_URL
 *
 * Holding mode points PGHOST/PGPORT at a local TCP sentinel and asserts it
 * received zero connections. Exits 1 if any expected status/header is wrong.
 */
import { spawn } from "node:child_process";
import { createHmac } from "node:crypto";
import { readdirSync, readFileSync } from "node:fs";
import http from "node:http";
import net from "node:net";
import path from "node:path";
import { fileURLToPath } from "node:url";

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const NOTICE = "is unavailable here. The studio manages production locally";
const PASSWORD = "holding-http-check-only";
const MODE = process.argv[2];
if (MODE !== "holding" && MODE !== "configured") {
  console.error("usage: holding-http-check.mjs holding|configured");
  process.exit(2);
}

let failures = 0;
let passes = 0;
function check(name, ok, detail) {
  if (ok) passes += 1;
  else failures += 1;
  console.log(`${ok ? "PASS" : "FAIL"} ${name}${ok ? "" : `  <- ${detail}`}`);
}

function request(port, method, p, headers = {}, body) {
  return new Promise((resolve, reject) => {
    const req = http.request(
      { host: "127.0.0.1", port, method, path: p, headers, agent: false },
      (res) => {
        const chunks = [];
        res.on("data", (c) => chunks.push(c));
        res.on("end", () =>
          resolve({ status: res.statusCode, headers: res.headers, body: Buffer.concat(chunks).toString("utf8") }),
        );
      },
    );
    req.on("error", reject);
    req.setTimeout(30000, () => req.destroy(new Error(`timeout ${method} ${p}`)));
    if (body !== undefined) req.write(body);
    req.end();
  });
}

function freePort() {
  return new Promise((resolve) => {
    const s = net.createServer();
    s.listen(0, "127.0.0.1", () => {
      const { port } = s.address();
      s.close(() => resolve(port));
    });
  });
}

function sentinel() {
  return new Promise((resolve) => {
    const state = { count: 0, port: 0 };
    const s = net.createServer((sock) => {
      state.count += 1;
      sock.destroy();
    });
    s.listen(0, "127.0.0.1", () => {
      state.port = s.address().port;
      state.close = () => new Promise((r) => s.close(() => r()));
      resolve(state);
    });
  });
}

async function startServer(env) {
  const port = await freePort();
  const child = spawn(path.join(APP, "node_modules/.bin/next"), ["start", "-p", String(port), "-H", "127.0.0.1"], {
    cwd: APP,
    env,
    detached: true,
    stdio: ["ignore", "pipe", "pipe"],
  });
  let log = "";
  child.stdout.on("data", (d) => (log += d));
  child.stderr.on("data", (d) => (log += d));
  for (let i = 0; i < 120; i += 1) {
    try {
      await request(port, "GET", "/legal/terms");
      return { port, stop: () => { try { process.kill(-child.pid, "SIGTERM"); } catch {} }, log: () => log };
    } catch {
      await new Promise((r) => setTimeout(r, 500));
    }
  }
  try { process.kill(-child.pid, "SIGTERM"); } catch {}
  throw new Error(`next start did not come up:\n${log}`);
}

function baseEnv() {
  const env = { ...process.env, NODE_ENV: "production", CONTENT_OPS_OPERATOR_PASSWORD: PASSWORD };
  for (const k of ["DATABASE_URL", "DIRECT_URL", "VERCEL", "VERCEL_ENV", "ORBIT_TOKEN_ENCRYPTION_KEY"]) delete env[k];
  return env;
}

/** Real build assets: CSS + JS from the served HTML, a font from .next/static/media. */
async function findAssets(port) {
  const html = (await request(port, "GET", "/legal/terms")).body;
  const css = html.match(/\/_next\/static\/[^"']+\.css/)?.[0];
  const js = html.match(/\/_next\/static\/[^"']+\.js/)?.[0];
  const media = readdirSync(path.join(APP, ".next/static/media")).find((f) => /\.(woff2?|ttf|otf)$/.test(f));
  const font = media ? `/_next/static/media/${media}` : undefined;
  check("found a real CSS asset", Boolean(css), "no .css in /legal/terms HTML");
  check("found a real JS asset", Boolean(js), "no .js in /legal/terms HTML");
  check("found a real font asset", Boolean(font), "no font in .next/static/media");
  return [css, js, font].filter(Boolean);
}

const RESTRICTED = ["POST", "PUT", "PATCH", "DELETE", "OPTIONS"];
const ACTION = { "next-action": "0000", "content-type": "text/plain;charset=UTF-8" };

async function expectRefused(port, method, p, headers = {}, body) {
  const r = await request(port, method, p, headers, body);
  const cc = String(r.headers["cache-control"] ?? "");
  check(
    `${method} ${p}${headers["next-action"] ? " [server action]" : ""} refused 503`,
    r.status === 503 && r.headers["retry-after"] === "3600" && cc.includes("no-store") &&
      (method === "HEAD" || r.body.includes(NOTICE)), // HEAD responses carry no body
    `status=${r.status} retry-after=${r.headers["retry-after"]} cache-control=${cc}`,
  );
}

async function expectStatus(port, method, p, status, opts = {}) {
  const r = await request(port, method, p, opts.headers ?? {}, opts.body);
  const problems = [];
  if (r.status !== status) problems.push(`status=${r.status} want ${status}`);
  if (opts.noStore && !String(r.headers["cache-control"] ?? "").includes("no-store"))
    problems.push(`cache-control=${r.headers["cache-control"]}`);
  if (opts.noRetryAfter && r.headers["retry-after"] !== undefined) problems.push(`retry-after=${r.headers["retry-after"]}`);
  if (opts.location !== undefined && !String(r.headers.location ?? "").startsWith(opts.location))
    problems.push(`location=${r.headers.location} want ${opts.location}*`);
  if (opts.notLocation && String(r.headers.location ?? "").startsWith(opts.notLocation))
    problems.push(`location=${r.headers.location} must not start ${opts.notLocation}`);
  if (opts.bodyHas && !r.body.includes(opts.bodyHas)) problems.push(`body lacks ${JSON.stringify(opts.bodyHas)}`);
  if (opts.bodyLacks && r.body.includes(opts.bodyLacks)) problems.push(`body has ${JSON.stringify(opts.bodyLacks)}`);
  check(`${method} ${p} -> ${status}`, problems.length === 0, problems.join("; "));
  return r;
}

async function holdingRun(label, dbValue) {
  console.log(`\n== holding mode: DATABASE_URL ${label}`);
  const sent = await sentinel();
  const env = { ...baseEnv(), PGHOST: "127.0.0.1", PGPORT: String(sent.port) };
  if (dbValue !== undefined) env.DATABASE_URL = dbValue;
  const srv = await startServer(env);
  const port = srv.port;
  try {
    const assets = await findAssets(port);

    for (const p of ["/", "/login", "/legal/privacy", "/legal/terms"]) {
      // Holding notice on / and /login; legal pages keep their own text. No operator nav anywhere.
      const bodyHas = p === "/" || p === "/login" ? NOTICE : undefined;
      await expectStatus(port, "GET", p, 200, { noStore: true, noRetryAfter: true, bodyHas, bodyLacks: 'href="/videos"' });
      await expectStatus(port, "HEAD", p, 200, { noStore: true, noRetryAfter: true });
    }
    for (const p of ["/favicon.ico", ...assets]) {
      await expectStatus(port, "GET", p, 200, { noRetryAfter: true });
      await expectStatus(port, "HEAD", p, 200, { noRetryAfter: true });
    }

    // /_next/data: Next normalises <buildId>/<page>.json to the page path before
    // the proxy, so index.json is the allowed root (holding page) and any other
    // page is refused. With an unknown build id Next may answer 404 itself
    // before the proxy; either way it must never serve a page.
    const buildId = readFileSync(path.join(APP, ".next/BUILD_ID"), "utf8").trim();
    await expectStatus(port, "GET", `/_next/data/${buildId}/index.json`, 200, { noStore: true, noRetryAfter: true, bodyHas: NOTICE, bodyLacks: 'href="/videos"' });
    for (const p of ["/_next/data/x/index.json", "/_next/data/not-a-build/videos.json"]) {
      for (const m of ["GET", "HEAD"]) {
        const r = await request(port, m, p);
        check(`${m} ${p} not served (404 or 503)`, (r.status === 404 || r.status === 503) && !r.body.includes('href="/videos"'), `status=${r.status}`);
      }
    }

    const methodTargets = ["/", "/login", "/legal/privacy", "/legal/terms", "/favicon.ico", "/_next/static/chunks/a.js", ...assets];
    for (const p of methodTargets) for (const m of RESTRICTED) await expectRefused(port, m, p);

    await expectRefused(port, "POST", "/", ACTION, "[]");
    await expectRefused(port, "POST", "/login", ACTION, "[]");

    const nearMiss = [
      "/faviconXico", "/favicon.ico/anything", "/favicon.ico/", "/favicon.icox",
      "/_next/static", "/_next/static-other", "/_next/staticX/a.js", "/_next/static/..%2F..%2Fvideos",
      "/_next/image?url=%2Fnext.svg&w=64&q=75", `/_next/data/${buildId}/videos.json`, "/next.svg",
      "/videos", "/pipeline", "/calendar", "/analytics", "/affiliate", "/settings", "/settings/connections",
      "/legal", "/legal/", "/legal/other", "/legalx", "/login/", "/loginx",
      "/go", "/go/", "/go/brilliant", "/go/brilliant/",
      "/api/health", "/api/oauth/google/start", "/api/oauth/google/callback", "/api/oauth/tiktok/callback",
    ];
    for (const p of nearMiss) {
      await expectRefused(port, "GET", p);
      await expectRefused(port, "HEAD", p);
    }
    for (const p of ["/go/brilliant", "/api/affiliate/import", "/api/posts/x/enqueue", "/api/oauth/google/callback", "/api/publishing/jobs"]) {
      await expectRefused(port, "POST", p, { "content-type": "application/json" }, "{}");
    }
  } finally {
    srv.stop();
    await new Promise((r) => setTimeout(r, 1000));
    await sent.close();
  }
  check(`no database connection attempts (sentinel count=${sent.count})`, sent.count === 0, `count=${sent.count}`);
}

async function configuredRun() {
  const db = process.env.DATABASE_URL ?? "";
  let host = "";
  try { host = new URL(db).hostname; } catch {}
  if (host !== "127.0.0.1" && host !== "localhost") {
    console.error("configured mode needs a loopback disposable DATABASE_URL in the environment");
    process.exit(2);
  }
  console.log("\n== configured mode (loopback disposable DATABASE_URL)");
  const env = { ...baseEnv(), DATABASE_URL: db, DIRECT_URL: process.env.DIRECT_URL ?? db, PUBLISHING_DRY_RUN: "true" };
  const srv = await startServer(env);
  const port = srv.port;
  const token = createHmac("sha256", `${PASSWORD}:orbit-content-ops`).update("orbit-ops-session-v1").digest("hex");
  const authed = { cookie: `orbit_ops_auth=${token}` };
  try {
    const assets = await findAssets(port);
    for (const p of ["/", "/login", "/legal/privacy", "/legal/terms", "/videos", "/settings/connections"]) {
      await expectStatus(port, "GET", p, 200, { noRetryAfter: true, bodyLacks: NOTICE });
    }
    for (const p of ["/favicon.ico", ...assets]) await expectStatus(port, "GET", p, 200, { noRetryAfter: true });
    // Trailing-slash redirects run in the proxy (skipTrailingSlashRedirect).
    await expectStatus(port, "GET", "/go/", 308, { location: "/go" });
    await expectStatus(port, "GET", "/go/brilliant/", 308, { location: "/go/brilliant" });
    await expectStatus(port, "GET", "/login/", 308, { location: "/login" });
    await expectStatus(port, "GET", "/legal/", 308, { location: "/legal" });
    // Operator auth: unauthenticated OAuth browser flow -> login; mutating APIs -> 401.
    for (const p of ["/api/oauth/google/start", "/api/oauth/google/callback", "/api/oauth/tiktok/callback"]) {
      await expectStatus(port, "GET", p, 307, { location: "/login?next=%2Fsettings%2Fconnections" });
    }
    for (const p of ["/api/affiliate/import", "/api/posts/x/enqueue"]) {
      await expectStatus(port, "POST", p, 401, { headers: { "content-type": "application/json" }, body: "{}" });
    }
    await expectStatus(port, "POST", "/api/affiliate/import", 401, {
      headers: { "content-type": "application/json", cookie: `orbit_ops_auth=${"0".repeat(64)}` }, body: "{}",
    });
    await expectStatus(port, "POST", "/", 401, { headers: ACTION, body: "[]" });
    // Signed-in operator passes the proxy (not 401, not redirected to login).
    const a = await request(port, "GET", "/api/oauth/google/start", authed);
    check("authed GET /api/oauth/google/start not sent to login",
      a.status !== 401 && !String(a.headers.location ?? "").startsWith("/login"), `status=${a.status} location=${a.headers.location}`);
    const b = await request(port, "POST", "/api/affiliate/import", { ...authed, "content-type": "application/json" }, "{}");
    check("authed POST /api/affiliate/import passes auth", b.status !== 401 && b.status !== 503, `status=${b.status}`);
    const c = await request(port, "POST", "/", { ...ACTION, ...authed }, "[]");
    check("authed server action POST / passes auth", c.status !== 401 && c.status !== 503, `status=${c.status}`);
    // Static/favicon methods are not refused by holding in configured mode.
    for (const p of ["/favicon.ico", "/_next/static/chunks/a.js"]) {
      const r = await request(port, "POST", p);
      check(`configured POST ${p} not holding 503`, r.status !== 503 && r.headers["retry-after"] === undefined, `status=${r.status}`);
    }
  } finally {
    srv.stop();
  }
}

try {
  if (MODE === "holding") {
    await holdingRun("absent", undefined);
    await holdingRun("whitespace-only", "   \t ");
  } else {
    await configuredRun();
  }
} catch (err) {
  failures += 1;
  console.log(`FAIL harness error: ${err?.stack ?? err}`);
}
console.log(`\n${MODE}: ${passes} passed, ${failures} failed`);
process.exit(failures === 0 ? 0 : 1);
