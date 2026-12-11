import fs from "fs";
import os from "os";
import path from "path";
import { describe, expect, it } from "vitest";
import {
  auditChannel,
  auditVideo,
  checkTags,
  checkNeighbours,
  checkTitle,
  dedupeVideoIds,
  dedupeVideosById,
  checkChaptersAndSources,
  HOS_CHANNEL_ID,
  lintLongPackage,
  checkEndScreenAndCards,
  lintShortsRelease,
  ukSlot,
  type ApiVideo,
} from "@/lib/hos-contract/rules";
import {
  collectKnownHosVideoIds,
  findDuplicateVideoIds,
  formatCoverageWarnings,
  parseShortsLogIds,
  planDirectLookupIds,
  reconcileChannelUploads,
} from "@/lib/hos-contract/audit-coverage";

const rules = (fs: { rule: string; severity: string }[], sev = "error") =>
  fs.filter((f) => f.severity === sev).map((f) => f.rule);

const goodManifest = {
  channel: "@HistoryOfScienceYT",
  madeForKids: false,
  alteredContent: true,
  premiere: false,
  privacy: "private",
  video: "../09_Final-Export/x.mp4",
  schedule: "2026-10-15T17:00:00.000Z", // Thu 18:00 BST
  captionsFile: "Captions/x.srt",
};

const longInput = (manifest: Record<string, unknown>, extra: Partial<Parameters<typeof lintLongPackage>[0]> = {}) => ({
  manifest,
  title: "What's Really Inside an Atom?",
  titleAbc: ["What's Really Inside an Atom?", "Why Is the Periodic Table in This Order?"],
  tags: ["atom", "periodic table", "rutherford", "moseley", "history of science"],
  description:
    "What's inside an atom? Mostly nothing.\n\nChapters\n0:00 How small can you cut gold?\n1:09 The table that broke its own rule\n2:41 The crumb inside the atom\n\nSources\nH. Moseley, Phil. Mag. 26 (1913)",
  liveTitles: ["How Did We Discover the Periodic Table?"],
  ...extra,
});

describe("UK slots", () => {
  it("reads BST and GMT correctly", () => {
    expect(ukSlot("2026-10-15T17:00:00Z")).toMatchObject({ weekday: "Thu", time: "18:00" });
    expect(ukSlot("2026-10-16T10:30:00Z").time).toBe("11:30");
    expect(ukSlot("2026-10-29T18:00:00Z")).toMatchObject({ weekday: "Thu", time: "18:00" }); // after clocks change
  });
});

describe("long description: chapters and sources", () => {
  const ok = "Hook.\n\nChapters\n0:00 One\n1:00 Two\n2:00 Three\n\nSources\nA. Author, Book (1900)";
  it("passes a description with both blocks", () => {
    expect(rules(checkChaptersAndSources(ok))).toEqual([]);
    expect(rules(checkChaptersAndSources(ok.replace("Sources\nA.", "Sources: A.")))).toEqual([]);
    const newShape = [
      "In June 1752, Benjamin Franklin flew a silk kite into a Philadelphia storm to test whether lightning was electricity. One wrong touch on the wet string could have killed him.",
      "Watch next:\n- How Isaac Newton Proved Gravity Using the Moon → https://youtu.be/wiyfRnsTfTY",
      "Chapters\n0:00 The Storm Over Philadelphia\n1:40 Why Glass Sparks Looked Like Lightning\n4:05 The Key on the Silk String",
      "If you were standing in Franklin's doorway in 1752, would you have trusted the dry silk ribbon?",
      "Sources:\nFranklin (1752), Pennsylvania Gazette — kite experiment account\nPriestley (1767), History and Present State of Electricity — narrative of the trial",
      "Image credits: Wellcome Collection (public domain).",
      "Pictures: AI-generated 3D scenes, with archive images credited above. Facts: every claim is checked against the sources listed above.",
      "#HistoryOfScience #BenjaminFranklin #Electricity",
    ].join("\n\n");
    expect(rules(checkChaptersAndSources(newShape))).toEqual([]);
    expect(rules(lintLongPackage(longInput(goodManifest, { description: newShape })))).toEqual([]);
  });
  it("fails no chapters, a first stamp after 0:00, fewer than 3 stamps, or stamps under 10 s apart", () => {
    expect(rules(checkChaptersAndSources("Hook.\n\nSources\nA. Author"))).toEqual(["description.chapters"]);
    expect(rules(checkChaptersAndSources(ok.replace("0:00 One", "0:05 One")))).toEqual(["description.chapters"]);
    expect(rules(checkChaptersAndSources(ok.replace("2:00 Three\n", "")))).toEqual(["description.chapters"]);
    expect(rules(checkChaptersAndSources(ok.replace("1:00 Two", "0:05 Two")))).toEqual(["description.chapters"]);
  });
  it("fails no Sources block, or a Sources heading with nothing under it", () => {
    expect(rules(checkChaptersAndSources(ok.replace("\n\nSources\nA. Author, Book (1900)", "")))).toEqual(["description.sources"]);
    expect(rules(checkChaptersAndSources(ok.replace("A. Author, Book (1900)", "")))).toEqual(["description.sources"]);
  });
  it("fails a long package whose description has neither (Shorts are not checked)", () => {
    const r = rules(lintLongPackage(longInput(goodManifest, { description: "Why did Franklin fly a kite?" })));
    expect(r).toEqual(expect.arrayContaining(["description.chapters", "description.sources"]));
  });
  const draftManifest = {
    ...goodManifest,
    video: null,
    schedule: "2026-11-26T18:00:00.000Z", // Thu 18:00 GMT
  };
  it("(a) warns (no error) on a draft package with neither block, video null, and schedule 30 days out", () => {
    const findings = lintLongPackage(
      longInput(draftManifest, {
        description: "Why did Franklin fly a kite?",
        now: new Date("2026-10-27T18:00:00.000Z"),
      }),
    );
    expect(rules(findings)).toEqual([]);
    expect(rules(findings, "warn")).toEqual(
      expect.arrayContaining(["description.chapters", "description.sources"]),
    );
    expect(
      findings
        .filter((f) => f.rule === "description.chapters" || f.rule === "description.sources")
        .every((f) => f.message.endsWith(" (blocks at release)")),
    ).toBe(true);
  });
  it("(b) errors on the same package when video is set", () => {
    const findings = lintLongPackage(
      longInput(
        { ...draftManifest, video: "../09_Final-Export/x.mp4" },
        {
          description: "Why did Franklin fly a kite?",
          now: new Date("2026-10-27T18:00:00.000Z"),
        },
      ),
    );
    expect(rules(findings)).toEqual(
      expect.arrayContaining(["description.chapters", "description.sources"]),
    );
  });
  it("(c) errors on the same package with video null and schedule 3 days out", () => {
    const findings = lintLongPackage(
      longInput(draftManifest, {
        description: "Why did Franklin fly a kite?",
        now: new Date("2026-11-23T18:00:00.000Z"),
      }),
    );
    expect(rules(findings)).toEqual(
      expect.arrayContaining(["description.chapters", "description.sources"]),
    );
  });
});

describe("long package lint", () => {
  it("passes a correct package", () => {
    expect(rules(lintLongPackage(longInput(goodManifest)))).toEqual([]);
  });
  it("fails Made for Kids missing or true (HOS 004 went up as Made for Kids)", () => {
    const { madeForKids: _drop, ...noKidsFlag } = goodManifest;
    expect(rules(lintLongPackage(longInput(noKidsFlag)))).toContain("audience");
    expect(rules(lintLongPackage(longInput({ ...goodManifest, madeForKids: true })))).toContain("audience");
  });
  it("fails a Premiere and a missing AI disclosure", () => {
    const r = rules(lintLongPackage(longInput({ ...goodManifest, premiere: { type: "premiere" }, alteredContent: undefined })));
    expect(r).toEqual(expect.arrayContaining(["premiere", "ai-disclosure"]));
  });
  it("fails the wrong slot (HOS 004 Shorts went in at 00:15)", () => {
    expect(rules(lintLongPackage(longInput({ ...goodManifest, schedule: "2026-10-15T23:15:00Z" })))).toContain("schedule.slot");
    expect(rules(lintLongPackage(longInput({ ...goodManifest, schedule: "2026-10-16T17:00:00Z" })))).toContain("schedule.slot");
  });
  it("fails a /go/ link with no affiliate, and a T&C title that is already live", () => {
    const r = rules(
      lintLongPackage(
        longInput(goodManifest, {
          description: "Buy it https://x/go/book",
          titleAbc: ["What's Really Inside an Atom?", "How small can you cut gold?"],
          liveTitles: ["How Small Can You Cut Gold?"],
        }),
      ),
    );
    expect(r).toEqual(expect.arrayContaining(["description.go-link", "title.duplicate-live"]));
  });
});

describe("titles and tags", () => {
  it("rejects hashtags and other channels", () => {
    expect(rules(checkTitle("What's the smallest piece of gold? #shorts"))).toContain("title.hashtag");
    expect(rules(checkTags(["atoms", "crash course", "hank green", "periodic table", "gold"]))).toContain("tags.other-channel");
  });
  it("warns on tag count but passes subject-only tags", () => {
    expect(rules(checkTags(["a", "b"]), "warn")).toContain("tags.count");
    expect(rules(checkTags(["joseph lister", "carbolic spray", "germ theory", "surgery", "history of science"]))).toEqual([]);
  });
});

describe("Shorts release lint", () => {
  const base = {
    liveTitles: ["The first X-ray showed a wedding ring"],
    reservedTitles: ["How Small Can You Cut Gold?"],
    longPublicAt: { "004": "2026-10-15T17:00:00Z" },
  };
  const s = (over: Record<string, unknown>) => ({
    title: "The spray that stopped surgery killing patients",
    airDate: "2026-10-20T10:30:00Z",
    promotes: "001",
    relatedVideoId: "_C92tIJCk8A",
    tags: ["joseph lister", "carbolic spray", "germ theory", "surgery", "history of science"],
    madeForKids: false,
    alteredContent: true,
    ...over,
  });
  it("passes a clean week", () => {
    expect(rules(lintShortsRelease({ ...base, shorts: [s({})] }))).toEqual([]);
  });
  it("catches a duplicate live Short and a long's test title", () => {
    const r = rules(
      lintShortsRelease({
        ...base,
        shorts: [s({ title: "The first X-ray showed a wedding ring" }), s({ title: "How small can you cut gold?", airDate: "2026-10-16T10:30:00Z" })],
      }),
    );
    expect(r).toEqual(expect.arrayContaining(["title.duplicate-live", "title.duplicate-test"]));
  });
  it("catches midnight scheduling, two in a day, and airing before the long", () => {
    const r = rules(
      lintShortsRelease({
        ...base,
        shorts: [
          s({ airDate: "2026-10-15T23:00:00Z", promotes: "004" }),
          s({ airDate: "2026-10-18T10:30:00Z", title: "A" + "b".repeat(10) }),
          s({ airDate: "2026-10-18T10:30:00Z", title: "C" + "d".repeat(10) }),
        ],
      }),
    );
    expect(r).toEqual(expect.arrayContaining(["schedule.slot", "schedule.one-a-day"]));
    const early = rules(lintShortsRelease({ ...base, shorts: [s({ airDate: "2026-10-15T10:30:00Z", promotes: "004" })] }));
    expect(early).toContain("schedule.before-long");
  });
});

describe("channel audit", () => {
  const good: ApiVideo = {
    id: "GHZDsiH7L7A",
    snippet: {
      title: "What's Really Inside an Atom?",
      tags: ["atom", "periodic table", "rutherford", "moseley", "history of science"],
      categoryId: "27",
      defaultLanguage: "en-GB",
      defaultAudioLanguage: "en-GB",
      liveBroadcastContent: "none",
      channelId: "UCXp7HkBIl1LgaznXuZHJyRg",
    },
    status: {
      privacyStatus: "private",
      publishAt: "2026-10-15T17:00:00Z",
      madeForKids: false,
      selfDeclaredMadeForKids: false,
      containsSyntheticMedia: true,
      embeddable: true,
      license: "youtube",
    },
    contentDetails: { duration: "PT8M45S" },
  };
  it("passes a correct video", () => {
    expect(rules(auditVideo(good))).toEqual([]);
  });
  it("flags Made for Kids, no AI label, Science category, unset language, Premiere", () => {
    // Data API omits containsSyntheticMedia even when Studio shows Yes — warn only, confirm by eye.
    const { containsSyntheticMedia: _drop, ...statusNoAiLabel } = good.status!;
    const findings = auditVideo({
      ...good,
      snippet: { ...good.snippet, categoryId: "28", defaultLanguage: undefined, liveBroadcastContent: "upcoming" },
      status: { ...statusNoAiLabel, madeForKids: true },
    });
    const errors = rules(findings);
    expect(errors).toEqual(
      expect.arrayContaining(["audience", "category", "language.title", "premiere"]),
    );
    expect(errors).not.toContain("ai-disclosure");
    expect(findings.filter((f) => f.rule === "ai-disclosure")[0]?.severity).toBe("warn");
  });
  it("errors when altered/synthetic is explicitly No", () => {
    expect(
      rules(
        auditVideo({
          ...good,
          status: { ...good.status, containsSyntheticMedia: false },
        }),
      ),
    ).toContain("ai-disclosure");
  });
  it("warns (not errors) when Data API omits containsSyntheticMedia", () => {
    const { containsSyntheticMedia: _drop, ...status } = good.status!;
    const findings = auditVideo({ ...good, status });
    expect(findings.filter((f) => f.severity === "error").map((f) => f.rule)).not.toContain("ai-disclosure");
    expect(findings.filter((f) => f.rule === "ai-disclosure")[0]?.severity).toBe("warn");
  });
  it("flags a Short scheduled at midnight, and two Shorts on one day, and duplicate titles", () => {
    const short = (id: string, when: string, title: string): ApiVideo => ({
      ...good,
      id,
      snippet: { ...good.snippet, title },
      status: { ...good.status, publishAt: when },
      contentDetails: { duration: "PT25S" },
    });
    expect(rules(auditVideo(short("a", "2026-10-15T23:15:00Z", "x".repeat(12))))).toContain("schedule.slot");
    const cross = auditChannel([
      short("a", "2026-10-18T10:30:00Z", "One title here"),
      short("b", "2026-10-18T10:30:00Z", "Another title"),
      { ...short("c", "2026-10-20T10:30:00Z", "One title here") },
    ]);
    expect(rules(cross.get("a") || [])).toEqual(expect.arrayContaining(["schedule.one-a-day", "title.duplicate-live"]));
    expect(rules(cross.get("c") || [])).toContain("title.duplicate-live");
  });
  it("deduplicates repeated identical video IDs across playlist page boundaries while still flagging equal titles on distinct IDs", () => {
    const short = (id: string, when: string, title: string): ApiVideo => ({
      ...good,
      id,
      snippet: { ...good.snippet, title },
      status: { ...good.status, privacyStatus: "public", publishAt: when },
      contentDetails: { duration: "PT25S" },
    });
    // Page-boundary reproduction: uU12JA5rMWg returned at end of page 1 (idx 49) and start of page 2 (idx 50).
    const rawPageIds = ["-3L6HzJ_d_4", "uU12JA5rMWg", "uU12JA5rMWg", "_C92tIJCk8A"];
    expect(dedupeVideoIds(rawPageIds)).toEqual(["-3L6HzJ_d_4", "uU12JA5rMWg", "_C92tIJCk8A"]);

    const boundaryDup1 = short("uU12JA5rMWg", "2026-09-29T10:30:00Z", "The periodic table's empty chairs");
    const boundaryDup2 = short("uU12JA5rMWg", "2026-09-29T10:30:00Z", "The periodic table's empty chairs");
    const distinctOther = short("LanTHJckYx8", "2026-09-30T10:30:00Z", "What other table has empty chairs?");
    expect(dedupeVideosById([boundaryDup1, boundaryDup2, distinctOther]).map((v) => v.id)).toEqual([
      "uU12JA5rMWg",
      "LanTHJckYx8",
    ]);

    // Repeated identical ID alone must not self-flag title.duplicate-live or schedule.one-a-day.
    const selfOnly = auditChannel([boundaryDup1, boundaryDup2, distinctOther]);
    expect(rules(selfOnly.get("uU12JA5rMWg") || [])).toEqual([]);
    expect(rules(selfOnly.get("LanTHJckYx8") || [])).toEqual([]);

    // Equal titles on distinct video IDs must still fail title.duplicate-live, even when one ID also repeats.
    const realTitleDup = short("distinctDupId", "2026-10-02T10:30:00Z", "The periodic table's empty chairs");
    const withRealDup = auditChannel([boundaryDup1, boundaryDup2, realTitleDup]);
    expect(rules(withRealDup.get("uU12JA5rMWg") || [])).toContain("title.duplicate-live");
    expect(rules(withRealDup.get("distinctDupId") || [])).toContain("title.duplicate-live");
  });
});

describe("neighbours (HOS 002: 55.6% of suggested views from TED-Ed's Mendeleev video; ≥3 at 1M+)", () => {
  const neighbours = {
    phrases: ["atom"],
    videos: [
      { id: "yQP4UJhNn0I", channel: "TED-Ed", title: "Just How Small is an Atom?", views: 7_960_719 },
      { id: "a1", channel: "Kurzgesagt – In a Nutshell", title: "The Atom", views: 3_100_000 },
      { id: "a2", channel: "Veritasium", title: "What's Inside an Atom?", views: 2_400_000 },
    ],
  };
  const base = {
    neighbours,
    title: "What's Really Inside an Atom?",
    titleAbc: ["What's Really Inside an Atom?", "How Small Can You Cut Gold?"],
    tags: ["atom", "rutherford"],
    description: "What's inside an atom? Mostly nothing.\n\nChapters",
    required: true,
  };
  it("passes a long that shares the neighbour's words, and warns on a T&C title that drops them", () => {
    const f = checkNeighbours(base);
    expect(rules(f)).toEqual([]);
    expect(rules(f, "warn")).toEqual(["neighbours.tc-title"]);
  });
  it("fails a new film with no neighbours block; an older film only warns", () => {
    expect(rules(checkNeighbours({ ...base, neighbours: undefined }))).toEqual(["neighbours.missing"]);
    expect(rules(checkNeighbours({ ...base, neighbours: undefined, required: false }), "warn")).toEqual(["neighbours.missing"]);
  });
  it("fails when fewer than 3 neighbours have 1M+ views", () => {
    const r = checkNeighbours({
      ...base,
      neighbours: {
        phrases: ["atom"],
        videos: [
          { id: "yQP4UJhNn0I", channel: "TED-Ed", title: "Just How Small is an Atom?", views: 7_960_719 },
          { id: "a1", channel: "SciShow", title: "Atoms", views: 500_000 },
        ],
      },
    });
    expect(rules(r)).toContain("neighbours.size");
  });
  it("fails a title, description or tags without the phrase, and a small or non-TED neighbour pool", () => {
    const r = checkNeighbours({
      ...base,
      title: "How Small Can You Cut Gold?",
      description: "Cut gold in half.",
      tags: ["gold"],
      neighbours: { phrases: ["atom"], videos: [{ id: "x", channel: "SciShow", title: "Atoms", views: 5000 }] },
    });
    expect(rules(r)).toEqual(
      expect.arrayContaining(["neighbours.title", "neighbours.description", "neighbours.tags", "neighbours.size"]),
    );
    expect(rules(r, "warn")).toContain("neighbours.ted");
  });
});

describe("channel audit uploads coverage reconciliation (J3847)", () => {
  const makeVideo = (id: string, over: { title?: string; privacy?: string; publishAt?: string; channelId?: string } = {}): ApiVideo => ({
    id,
    snippet: {
      title: over.title ?? `Video ${id}`,
      channelId: over.channelId ?? HOS_CHANNEL_ID,
      categoryId: "27",
      defaultLanguage: "en-GB",
      defaultAudioLanguage: "en-GB",
      liveBroadcastContent: "none",
      tags: ["history of science", "science", "experiment", "discovery", "germs"],
    },
    status: {
      privacyStatus: over.privacy ?? "public",
      publishAt: over.publishAt,
      madeForKids: false,
      selfDeclaredMadeForKids: false,
      containsSyntheticMedia: true,
    },
    contentDetails: { duration: "PT24S" },
  });

  it("recovers omitted public/private HOS IDs via direct lookup when playlistItems repeats across page boundaries", () => {
    // Reproduces the 27 Nov 2026 HOS boundary case: playlistItems returned clV6E10NLPw twice
    // across pages while omitting public qOZgess30h0 and private mTY67qet7cM.
    const rawIds = ["f_-BsKZf8X0", "clV6E10NLPw", "5n7xFQRBUvI", "clV6E10NLPw", "JI2ewIT1KSM"];
    expect(findDuplicateVideoIds(rawIds)).toEqual(["clV6E10NLPw"]);

    const knownIds = ["f_-BsKZf8X0", "clV6E10NLPw", "qOZgess30h0", "mTY67qet7cM", "not-an-id"];
    expect(planDirectLookupIds(dedupeVideoIds(rawIds), knownIds)).toEqual(["qOZgess30h0", "mTY67qet7cM"]);

    const { videos, coverage } = reconcileChannelUploads({
      channelVideoCount: 2,
      playlist: { pages: 2, rawIds, totalResults: 6 },
      playlistVideos: [
        makeVideo("f_-BsKZf8X0", { privacy: "private", publishAt: "2026-12-01T11:30:00Z" }),
        makeVideo("clV6E10NLPw", { privacy: "public" }),
        makeVideo("5n7xFQRBUvI", { privacy: "private" }),
        makeVideo("JI2ewIT1KSM", { privacy: "private" }),
      ],
      knownIds,
      directLookupVideos: [
        makeVideo("qOZgess30h0", { title: "Invisible life is still everywhere", privacy: "public" }),
        makeVideo("mTY67qet7cM", { title: "One Tight Band Proved Your Blood Goes Round", privacy: "private" }),
      ],
    });

    expect(videos.map((v) => v.id)).toContain("qOZgess30h0");
    expect(videos.map((v) => v.id)).toContain("mTY67qet7cM");
    expect(coverage.playlistRawCount).toBe(5);
    expect(coverage.playlistUniqueCount).toBe(4);
    expect(coverage.playlistDuplicateIds).toEqual(["clV6E10NLPw"]);
    expect(coverage.omittedKnownIdsChecked).toEqual(["qOZgess30h0", "mTY67qet7cM"]);
    expect(coverage.recoveredViaDirectLookup).toEqual([
      { id: "qOZgess30h0", privacy: "public", scheduled: false, title: "Invisible life is still everywhere" },
      { id: "mTY67qet7cM", privacy: "private", scheduled: false, title: "One Tight Band Proved Your Blood Goes Round" },
    ]);
    expect(coverage.notReturnedByDirectLookup).toEqual([]);
    expect(coverage.auditedTotal).toBe(6);
    expect(coverage.auditedPublicCount).toBe(2);
    expect(coverage.incompletePlaylistDetected).toBe(true);

    const warnings = formatCoverageWarnings(coverage);
    expect(warnings.some((l) => l.includes("1 duplicate ID(s) (clV6E10NLPw)"))).toBe(true);
    expect(warnings.some((l) => l.includes("qOZgess30h0 (public)"))).toBe(true);
    expect(warnings.some((l) => l.includes("channel statistics.videoCount=2"))).toBe(true);
  });

  it("ignores foreign-channel direct lookup rows and reports unresolved IDs without inferring Private", () => {
    const { videos, coverage } = reconcileChannelUploads({
      channelVideoCount: 2,
      playlist: { pages: 1, rawIds: ["clV6E10NLPw"], totalResults: 1 },
      playlistVideos: [makeVideo("clV6E10NLPw", { privacy: "public" })],
      knownIds: ["clV6E10NLPw", "yQP4UJhNn0I", "missingId01"],
      directLookupVideos: [
        // Foreign channel video (e.g. TED-Ed) must never be merged into HOS audit rows.
        makeVideo("yQP4UJhNn0I", { channelId: "UCsooa4yRKGN_zEE8iknghZA", privacy: "public" }),
      ],
    });

    expect(videos.map((v) => v.id)).toEqual(["clV6E10NLPw"]);
    expect(coverage.recoveredViaDirectLookup).toEqual([]);
    expect(coverage.notReturnedByDirectLookup).toEqual(["yQP4UJhNn0I", "missingId01"]);
    expect(coverage.auditedPublicCount).toBe(1);
    expect(coverage.incompletePlaylistDetected).toBe(true);

    const warnings = formatCoverageWarnings(coverage);
    expect(warnings.some((l) => l.includes("verify directly in Studio before inferring visibility"))).toBe(true);
    expect(warnings.some((l) => l.includes("audited public count (1) is below channel statistics.videoCount (2)"))).toBe(true);
  });

  it("parses SHORTS_LOG column 2 IDs only and collects known IDs across HOS repo sources", () => {
    const sampleLog = [
      "| Aired | Id | Title | Promotes | Frame 0 | Stayed | AVD | Views | Note |",
      "|---|---|---|---|---|---:|---:|---:|---|",
      "| 13 Oct 2026 | `qOZgess30h0` | Invisible life is still everywhere | 001 | tap | | | | sha `9625602b123` not col 2 |",
      "| — (Draft) | `K0TQHg4XCHY` | Four Elements (duplicate) | 002 | | | | | retry of `Pp5LmjsduI4` |",
    ].join("\n");
    expect(parseShortsLogIds(sampleLog)).toEqual(["qOZgess30h0", "K0TQHg4XCHY"]);

    const tmpRoot = fs.mkdtempSync(path.join(os.tmpdir(), "hos-audit-cov-"));
    try {
      fs.mkdirSync(path.join(tmpRoot, "00_Brand", "Channel-Setup", "audits"), { recursive: true });
      fs.mkdirSync(path.join(tmpRoot, "02_Video-Projects", "001_Germs", "10_Shorts"), { recursive: true });
      fs.mkdirSync(path.join(tmpRoot, "02_Video-Projects", "001_Germs", "11_Upload-Package"), { recursive: true });

      fs.writeFileSync(
        path.join(tmpRoot, "00_Brand", "Channel-Setup", "audits", "LIVE_VIDEOS.json"),
        JSON.stringify({ videos: [{ id: "YqCWYlv_LCY" }, { id: "bad" }] }),
      );
      fs.writeFileSync(path.join(tmpRoot, "00_Brand", "Channel-Setup", "audits", "SHORTS_LOG.md"), sampleLog);
      fs.writeFileSync(
        path.join(tmpRoot, "02_Video-Projects", "001_Germs", "10_Shorts", "SHORTS_RELEASE.json"),
        JSON.stringify({ shorts: [{ id: "clV6E10NLPw" }, { id: null }] }),
      );
      fs.writeFileSync(
        path.join(tmpRoot, "02_Video-Projects", "001_Germs", "11_Upload-Package", "PACKAGE_MANIFEST.json"),
        JSON.stringify({ youtubeId: "_C92tIJCk8A" }),
      );

      const collected = collectKnownHosVideoIds(tmpRoot);
      expect(collected.bySource.liveVideosJson).toEqual(["YqCWYlv_LCY"]);
      expect(collected.bySource.shortsLog).toEqual(["qOZgess30h0", "K0TQHg4XCHY"]);
      expect(collected.bySource.shortsRelease).toEqual(["clV6E10NLPw"]);
      expect(collected.bySource.packageManifests).toEqual(["_C92tIJCk8A"]);
      expect(collected.ids).toEqual(["YqCWYlv_LCY", "qOZgess30h0", "K0TQHg4XCHY", "clV6E10NLPw", "_C92tIJCk8A"]);
    } finally {
      fs.rmSync(tmpRoot, { recursive: true, force: true });
    }
  });
});

describe("E-HOS-12-2 end screen and Info Cards (optional)", () => {
  it("adds no finding when the fields are missing or null", () => {
    expect(checkEndScreenAndCards({})).toEqual([]);
    expect(checkEndScreenAndCards({ endScreenTargetVideoId: null, infoCards: null })).toEqual([]);
    expect(rules(lintLongPackage(longInput(goodManifest)))).not.toEqual(
      expect.arrayContaining(["endscreen.target", "infocards.timing"]),
    );
  });
  it("passes a live-long target and 1-2 cards after 1:00", () => {
    expect(
      checkEndScreenAndCards({
        endScreenTargetVideoId: "wiyfRnsTfTY",
        infoCards: [{ atSeconds: 250, videoId: "wiyfRnsTfTY" }],
      }),
    ).toEqual([]);
  });
  it("fails a bad id, a card in the first minute, or more than 2 cards", () => {
    expect(rules(checkEndScreenAndCards({ endScreenTargetVideoId: "nope" }))).toEqual(["endscreen.target"]);
    expect(rules(checkEndScreenAndCards({ infoCards: [{ atSeconds: 45, videoId: "wiyfRnsTfTY" }] }))).toEqual([
      "infocards.timing",
    ]);
    const c = { atSeconds: 120, videoId: "wiyfRnsTfTY" };
    expect(rules(checkEndScreenAndCards({ infoCards: [c, c, c] }))).toEqual(["infocards.count"]);
    expect(rules(checkEndScreenAndCards({ infoCards: "x" }))).toEqual(["infocards.shape"]);
  });
});
