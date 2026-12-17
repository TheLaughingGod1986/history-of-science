import { NextRequest, NextResponse } from "next/server";
import {
  isMutatingApiPath,
  isOperatorRequestAuthenticated,
  isPublicPath,
} from "@/lib/security/operator-auth";
import {
  isHoldingAllowed,
  isHoldingMode,
  holdingUnavailableResponse,
} from "@/lib/holding-mode";

export async function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl;
  const method = request.method.toUpperCase();

  // Holding mode (no DATABASE_URL) runs BEFORE isPublicPath: /go/*, APIs,
  // OAuth callbacks, server actions and DB pages must never reach a handler.
  if (isHoldingMode()) {
    if (!isHoldingAllowed(method, pathname)) {
      return holdingUnavailableResponse();
    }
    const res = NextResponse.next();
    res.headers.set("Cache-Control", "no-store");
    return res;
  }

  // Same 308 Next.js would send by default (skipTrailingSlashRedirect is set
  // so the holding guard above sees the raw path first).
  if (pathname.length > 1 && pathname.endsWith("/")) {
    const url = new URL(request.url);
    url.pathname = pathname.replace(/\/+$/, "") || "/";
    return NextResponse.redirect(url, 308);
  }

  if (isPublicPath(pathname)) {
    return NextResponse.next();
  }

  const authed = await isOperatorRequestAuthenticated(request);

  // Gate mutating APIs + OAuth start/callback (token minting).
  if (isMutatingApiPath(method, pathname)) {
    if (!authed) {
      const isOAuthBrowser =
        method === "GET" &&
        /^\/api\/oauth\/[^/]+\/(start|callback)$/.test(pathname);
      if (isOAuthBrowser) {
        const login = new URL("/login", request.url);
        login.searchParams.set("next", "/settings/connections");
        login.searchParams.set(
          "error",
          "Sign in as operator before connecting accounts",
        );
        return NextResponse.redirect(login);
      }
      return NextResponse.json(
        { error: "Unauthorized: operator sign-in required" },
        { status: 401 },
      );
    }
    return NextResponse.next();
  }

  // Next.js server actions POST with a next-action header.
  if (method === "POST" && request.headers.has("next-action")) {
    if (!authed) {
      return NextResponse.json(
        { error: "Unauthorized: operator sign-in required" },
        { status: 401 },
      );
    }
  }

  return NextResponse.next();
}

// No matcher exclusions (J5829): every request, including /_next/static/* and
// /favicon.ico, must pass the holding guard above so restricted methods and
// near-miss paths are refused before Next handles them. Configured mode is
// unchanged in effect: isPublicPath already lets /_next/* and /favicon.ico
// through without operator auth.
export const config = {
  matcher: ["/:path*"],
};
