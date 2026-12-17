import { HOLDING_NOTICE } from "@/lib/holding-mode";

/** Plain, data-free holding page. No operator navigation, no queries. */
export function HoldingNotice() {
  return (
    <main className="mx-auto flex min-h-[70vh] max-w-xl flex-col justify-center px-4 py-10">
      <h1 className="font-[family-name:var(--font-orbit-display)] text-3xl text-[#F5E8D2]">
        History of Science Content Ops
      </h1>
      <p className="mt-4 text-base text-[#F5E8D2]/75">{HOLDING_NOTICE}</p>
    </main>
  );
}
