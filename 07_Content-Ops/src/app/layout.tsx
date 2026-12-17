import type { Metadata } from "next";
import { Fraunces, Space_Grotesk } from "next/font/google";
import "./globals.css";
import { AppShell } from "@/components/AppShell";
import { DryRunBanner } from "@/components/DryRunBanner";
import { isHoldingMode } from "@/lib/holding-mode";

const display = Fraunces({
  variable: "--font-orbit-display",
  subsets: ["latin"],
});

const sans = Space_Grotesk({
  variable: "--font-orbit-sans",
  subsets: ["latin"],
});

// Holding mode is decided per request from the runtime environment, so the
// layout must never be prerendered with a build-time answer.
export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  title: "History of Science Content Ops",
  description: "Multi-platform distribution studio for History of Science",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  if (isHoldingMode()) {
    // Plain shell: no AppShell navigation, no dry-run banner, no queries.
    return (
      <html lang="en">
        <body className={`${display.variable} ${sans.variable} antialiased font-sans`}>
          {children}
        </body>
      </html>
    );
  }
  return (
    <html lang="en">
      <body className={`${display.variable} ${sans.variable} antialiased font-sans`}>
        <DryRunBanner />
        <AppShell>{children}</AppShell>
      </body>
    </html>
  );
}
