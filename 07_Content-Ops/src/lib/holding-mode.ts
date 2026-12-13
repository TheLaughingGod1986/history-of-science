/**
 * Database-free holding mode (J5788 Chief ruling, Option A).
 *
 * When DATABASE_URL is missing or whitespace-only, the app serves a plain
 * holding page and refuses everything that could reach the database.
 * Edge-safe: no getEnv(), no Prisma import.
 */

export const HOLDING_NOTICE =
  "History of Science Content Ops is unavailable here. The studio manages production locally.";

export const HOLDING_RETRY_AFTER_SECONDS = 3600;

type EnvLike = Record<string, string | undefined>;

/** True when no usable DATABASE_URL is configured. */
export function isHoldingMode(env: EnvLike = process.env): boolean {
  const raw = env.DATABASE_URL;
  return typeof raw !== "string" || raw.trim().length === 0;
}

/** Exact paths a holding deployment may serve (GET/HEAD only). */
const HOLDING_ALLOWED_PATHS = new Set<string>([
  "/",
  "/login",
  "/legal/privacy",
  "/legal/terms",
  "/favicon.ico",
]);

/** Static build assets (fonts, CSS, JS chunks); never a route handler. */
const HOLDING_STATIC_PREFIX = "/_next/static/";

/**
 * In holding mode, true only for GET/HEAD to an exact allowed page or a static
 * build asset. Every other path or method (APIs, OAuth, /go, server actions,
 * DB pages) must be refused before route handlers run.
 */
export function isHoldingAllowed(method: string, pathname: string): boolean {
  const upper = method.toUpperCase();
  if (upper !== "GET" && upper !== "HEAD") return false;
  if (HOLDING_ALLOWED_PATHS.has(pathname)) return true;
  if (pathname.startsWith(HOLDING_STATIC_PREFIX) && !pathname.includes("..")) return true;
  return false;
}

export function holdingHeaders(): Record<string, string> {
  return {
    "Cache-Control": "no-store",
    "Retry-After": String(HOLDING_RETRY_AFTER_SECONDS),
    "Content-Type": "text/plain; charset=utf-8",
  };
}

/** Plain 503 used for every refused request in holding mode. */
export function holdingUnavailableResponse(): Response {
  return new Response(HOLDING_NOTICE, { status: 503, headers: holdingHeaders() });
}
