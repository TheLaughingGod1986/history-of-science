import { afterEach, describe, expect, it } from "vitest";
import { NextRequest } from "next/server";
import {
  HOLDING_NOTICE,
  isHoldingAllowed,
  isHoldingMode,
} from "../src/lib/holding-mode";
import { isDryRun } from "../src/lib/env";
import { proxy } from "../src/proxy";

const KEYS = ["DATABASE_URL", "CONTENT_OPS_OPERATOR_PASSWORD", "VERCEL_ENV", "PUBLISHING_DRY_RUN"] as const;
const ORIGINAL = Object.fromEntries(KEYS.map((k) => [k, process.env[k]]));

afterEach(() => {
  for (const [key, value] of Object.entries(ORIGINAL)) {
    if (value === undefined) delete process.env[key];
    else process.env[key] = value;
  }
});

function req(method: string, path: string, headers: Record<string, string> = {}) {
  return new NextRequest(new URL(path, "https://hos-ops.example"), { method, headers });
}

describe("isHoldingMode", () => {
  it("is on for missing, empty or whitespace-only DATABASE_URL", () => {
    expect(isHoldingMode({})).toBe(true);
    expect(isHoldingMode({ DATABASE_URL: "" })).toBe(true);
    expect(isHoldingMode({ DATABASE_URL: "   \n\t" })).toBe(true);
    expect(isHoldingMode({ DATABASE_URL: "postgresql://u@127.0.0.1:5432/db" })).toBe(false);
  });
});

describe("isHoldingAllowed", () => {
  it("allows only GET/HEAD to exact pages and static assets", () => {
    for (const m of ["GET", "HEAD", "get"]) {
      for (const p of ["/", "/login", "/legal/privacy", "/legal/terms", "/favicon.ico", "/_next/static/chunks/a.js"]) {
        expect(isHoldingAllowed(m, p), `${m} ${p}`).toBe(true);
      }
    }
  });

  it("refuses every other method on allowed pages (no POST/server-action escape)", () => {
    for (const m of ["POST", "PUT", "PATCH", "DELETE", "OPTIONS"]) {
      for (const p of ["/", "/login", "/legal/privacy", "/legal/terms"]) {
        expect(isHoldingAllowed(m, p), `${m} ${p}`).toBe(false);
      }
    }
  });

  it("refuses DB pages, APIs, OAuth, /go and near-miss legal paths", () => {
    for (const p of [
      "/videos", "/pipeline", "/settings/connections", "/affiliate", "/calendar",
      "/api/health", "/api/oauth/google/start", "/api/oauth/google/callback",
      "/go", "/go/", "/go/brilliant", "/go/brilliant/",
      "/legal", "/legal/", "/legal/other", "/legalx", "/legal/privacy/x", "/login/x",
      "/_next/image", "/_next/data/x.json", "/_next/static/../x", "/file.svg",
    ]) {
      expect(isHoldingAllowed("GET", p), p).toBe(false);
    }
  });
});

describe("proxy in holding mode", () => {
  it("returns 503 + Retry-After + no-store for restricted routes and methods, before /go and auth", async () => {
    delete process.env.DATABASE_URL;
    process.env.CONTENT_OPS_OPERATOR_PASSWORD = "test-password";
    const cases: Array<[string, string, Record<string, string>?]> = [
      ["GET", "/go/brilliant"],
      ["GET", "/go/brilliant/"],
      ["GET", "/go/"],
      ["GET", "/api/oauth/google/callback"],
      ["GET", "/api/oauth/google/start"],
      ["POST", "/api/affiliate/import"],
      ["GET", "/videos"],
      ["POST", "/", { "next-action": "abc" }],
      ["POST", "/login", { "next-action": "abc" }],
      ["DELETE", "/legal/privacy"],
      ["GET", "/_next/image?url=x"],
    ];
    for (const [m, p, h] of cases) {
      const res = await proxy(req(m, p, h));
      expect(res.status, `${m} ${p}`).toBe(503);
      expect(res.headers.get("retry-after")).toBe("3600");
      expect(res.headers.get("cache-control")).toBe("no-store");
      expect(res.headers.get("location")).toBeNull();
      expect(await res.text()).toBe(HOLDING_NOTICE);
    }
  });

  it("passes allowed GET/HEAD through with no-store", async () => {
    process.env.DATABASE_URL = "  ";
    for (const [m, p] of [["GET", "/"], ["HEAD", "/"], ["GET", "/login"], ["GET", "/legal/terms"]]) {
      const res = await proxy(req(m, p));
      expect(res.status, `${m} ${p}`).toBe(200);
      expect(res.headers.get("x-middleware-next")).toBe("1");
      expect(res.headers.get("cache-control")).toBe("no-store");
    }
  });

  it("leaves database-configured behaviour unchanged", async () => {
    process.env.DATABASE_URL = "postgresql://u@127.0.0.1:5432/db";
    process.env.CONTENT_OPS_OPERATOR_PASSWORD = "test-password";
    const slash = await proxy(req("GET", "/go/brilliant/?a=1"));
    expect(slash.status).toBe(308);
    expect(slash.headers.get("location")).toBe("https://hos-ops.example/go/brilliant?a=1");
    expect((await proxy(req("GET", "/go/brilliant"))).headers.get("x-middleware-next")).toBe("1");
    expect((await proxy(req("GET", "/videos"))).headers.get("x-middleware-next")).toBe("1");
    expect((await proxy(req("POST", "/api/affiliate/import"))).status).toBe(401);
    expect((await proxy(req("GET", "/api/oauth/google/start"))).status).toBe(307);
  });
});

describe("isDryRun environment/value matrix", () => {
  const values: Array<[string | undefined, string]> = [
    [undefined, "unset"], ["", "blank"], ["   ", "spaces"], ["true", "true"], ["TRUE", "TRUE"],
    ["1", "1"], ["yes", "yes"], ["false", "false"], [" FALSE ", " FALSE "], ["False", "False"],
    ["0", "0"], ["no", "no"], ["flase", "typo"], ["off", "off"],
  ];
  const liveOnHosted = new Set(["false", " FALSE ", "False"]);
  const dryLocally = new Set(["true", "TRUE", "1", "yes"]);

  for (const vercelEnv of ["production", "preview", " Production ", "PREVIEW"]) {
    for (const [v, label] of values) {
      it(`VERCEL_ENV=${JSON.stringify(vercelEnv)} PUBLISHING_DRY_RUN=${label}`, () => {
        const env: Record<string, string | undefined> = { VERCEL_ENV: vercelEnv, PUBLISHING_DRY_RUN: v };
        expect(isDryRun(env)).toBe(!(v !== undefined && liveOnHosted.has(v)));
      });
    }
  }

  for (const vercelEnv of [undefined, "", "development"]) {
    for (const [v, label] of values) {
      it(`local VERCEL_ENV=${JSON.stringify(vercelEnv)} PUBLISHING_DRY_RUN=${label} keeps CLI behaviour`, () => {
        const env: Record<string, string | undefined> = { VERCEL_ENV: vercelEnv, PUBLISHING_DRY_RUN: v };
        expect(isDryRun(env)).toBe(v !== undefined && dryLocally.has(v));
      });
    }
  }

  it("reads process.env by default", () => {
    process.env.VERCEL_ENV = "production";
    delete process.env.PUBLISHING_DRY_RUN;
    expect(isDryRun()).toBe(true);
  });
});
