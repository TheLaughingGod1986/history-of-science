import type { NextConfig } from "next";
import path from "path";

const nextConfig: NextConfig = {
  outputFileTracingRoot: path.join(__dirname),
  // The proxy (src/proxy.ts) applies the trailing-slash redirect itself, after
  // the holding-mode guard, so a database-free deploy answers /go/x/ with 503
  // rather than a redirect. Configured deploys keep the same 308 behaviour.
  skipTrailingSlashRedirect: true,
};

export default nextConfig;
