import { describe, expect, it } from "vitest";
import fs from "fs";
import os from "os";
import path from "path";
import { retryOn403 } from "../src/lib/publishing/adapters/youtube";
import {
  buildStudioFinishChecklist,
  definedOnly,
  loadYouTubePackage,
  mergeDescriptionWithChapters,
  parseTagsFile,
  parseTitleAbcSheet,
} from "../src/lib/publishing/youtube-package";

describe("youtube package parsers", () => {
  it("parses title ABC sheet with recommended A", () => {
    const text = `A — RECOMMENDED
JWST Found Galaxies That Shouldn't Exist Yet | History of Science

B — ALT
The Early Universe Was Busier Than It Should Have Been | History of Science

C — FALLBACK
Why Did the Early Universe Look Too Busy for JWST? | History of Science
`;
    const parsed = parseTitleAbcSheet(text);
    expect(parsed.titles).toHaveLength(3);
    expect(parsed.recommended).toContain("Shouldn't Exist");
  });

  it("parses comma tags and merges chapters when missing", () => {
    expect(parseTagsFile("jwst, early universe, orbit")).toEqual([
      "jwst",
      "early universe",
      "orbit",
    ]);
    const merged = mergeDescriptionWithChapters("Hook line", "0:00 — Open\n1:00 — Dawn");
    expect(merged).toContain("Chapters");
    expect(merged).toContain("0:00 — Open");
    const already = mergeDescriptionWithChapters("Chapters\n0:00 — X", "1:00 — Y");
    expect(already).not.toContain("1:00 — Y");
  });
});

describe("studio finish checklist", () => {
  it("marks API steps done and Studio pin/ABC/related pending", () => {
    const checklist = buildStudioFinishChecklist({
      videoId: "abc123",
      format: "longform",
      titleAbc: ["T1", "T2", "T3"],
      thumbnailAbc: ["/a.png", "/b.png"],
      pinnedComment: "Pin me",
      relatedVideoId: null,
      firstCommentPosted: true,
      thumbnailSet: true,
      playlistAdded: false,
      playlistId: "PLtest",
    });
    expect(checklist.studioEditUrl).toContain("abc123");
    expect(checklist.items.find((i) => i.id === "api_metadata")?.status).toBe("api_done");
    expect(checklist.items.find((i) => i.id === "title_thumb_abc")?.status).toBe(
      "pending_studio",
    );
    expect(checklist.items.find((i) => i.id === "pin_comment")?.status).toBe("pending_studio");
    expect(checklist.items.find((i) => i.id === "related_watch_next")?.status).toBe("n/a");
    expect(checklist.summary).toMatch(/Studio finish/);
  });

  it("requires Related for Shorts", () => {
    const checklist = buildStudioFinishChecklist({
      videoId: "short1",
      format: "shorts",
      titleAbc: [],
      thumbnailAbc: [],
      pinnedComment: null,
      relatedVideoId: "long1",
      firstCommentPosted: false,
      thumbnailSet: false,
      playlistAdded: false,
      playlistId: null,
    });
    expect(checklist.items.find((i) => i.id === "related_watch_next")?.required).toBe(true);
    expect(checklist.items.find((i) => i.id === "title_thumb_abc")?.status).toBe("n/a");
  });
});

describe("loadYouTubePackage", () => {
  it("loads package dirs with Titles/Descriptions/Tags", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-pkg-"));
    const video = path.join(root, "video.mp4");
    fs.writeFileSync(video, "fake");
    fs.mkdirSync(path.join(root, "Titles"));
    fs.mkdirSync(path.join(root, "Descriptions"));
    fs.mkdirSync(path.join(root, "Tags"));
    fs.mkdirSync(path.join(root, "Pinned-Comments"));
    fs.writeFileSync(
      path.join(root, "Titles", "title_abc_v01.txt"),
      "A — RECOMMENDED\nHello Space | History of Science\n\nB — ALT\nAlt Title | History of Science\n",
    );
    fs.writeFileSync(path.join(root, "Descriptions", "long_description_v01.txt"), "Desc body");
    fs.writeFileSync(path.join(root, "Tags", "tags_v01.txt"), "space,orbit,jwst");
    fs.writeFileSync(path.join(root, "Pinned-Comments", "pin_v01.txt"), "Please pin");

    const pkg = loadYouTubePackage({
      packageDir: root,
      videoPath: video,
      overrides: { format: "longform", schedule: "2026-08-20T18:00:00.000Z" },
    });
    expect(pkg.title).toContain("Hello Space");
    expect(pkg.tags).toContain("jwst");
    expect(pkg.pinnedComment).toBe("Please pin");
    expect(pkg.scheduledAt?.toISOString()).toBe("2026-08-20T18:00:00.000Z");
  });

  it("keeps manifest values when CLI flags are not given (undefined overrides)", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-pkg-"));
    const video = path.join(root, "video.mp4");
    fs.writeFileSync(video, "fake");
    fs.writeFileSync(
      path.join(root, "PACKAGE_MANIFEST.json"),
      JSON.stringify({
        title: "The Tied Arm That Proved Your Blood Circulates",
        description: "Desc body",
        schedule: "2026-10-29T18:00:00.000Z",
      }),
    );

    const pkg = loadYouTubePackage({
      packageDir: root,
      videoPath: video,
      overrides: {
        schedule: undefined,
        thumbnail: undefined,
        playlistId: undefined,
        relatedVideoId: undefined,
        title: undefined,
        format: undefined,
        privacy: undefined,
        madeForKids: undefined,
      },
    });
    expect(pkg.title).toBe("The Tied Arm That Proved Your Blood Circulates");
    expect(pkg.scheduledAt?.toISOString()).toBe("2026-10-29T18:00:00.000Z");

    const flagged = loadYouTubePackage({
      packageDir: root,
      videoPath: video,
      overrides: { title: "From the flag", schedule: undefined },
    });
    expect(flagged.title).toBe("From the flag");
    expect(flagged.scheduledAt?.toISOString()).toBe("2026-10-29T18:00:00.000Z");
  });

  it("definedOnly drops undefined keys but keeps false and empty values", () => {
    expect(definedOnly({ a: undefined, b: false, c: "", d: 0, e: "x" })).toEqual({
      b: false,
      c: "",
      d: 0,
      e: "x",
    });
  });
});

describe("thumbnails.set retry", () => {
  it("retries a 403 up to 3 tries, 60 s apart", async () => {
    const results = [
      { ok: false, message: "processing", status: 403 },
      { ok: false, message: "processing", status: 403 },
      { ok: true, message: "ok", status: 200 },
    ];
    let calls = 0;
    const sleeps: number[] = [];
    const res = await retryOn403(async () => results[calls++], {
      sleep: async (ms) => {
        sleeps.push(ms);
      },
    });
    expect(res.ok).toBe(true);
    expect(calls).toBe(3);
    expect(sleeps).toEqual([60_000, 60_000]);
  });

  it("gives up after 3 tries of 403", async () => {
    let calls = 0;
    const res = await retryOn403(
      async () => {
        calls++;
        return { ok: false, message: "processing", status: 403 };
      },
      { sleep: async () => {} },
    );
    expect(res.ok).toBe(false);
    expect(calls).toBe(3);
  });

  it("does not retry other errors", async () => {
    let calls = 0;
    const res = await retryOn403(
      async () => {
        calls++;
        return { ok: false, message: "bad image", status: 400 };
      },
      { sleep: async () => {} },
    );
    expect(res.status).toBe(400);
    expect(calls).toBe(1);
  });
});


describe("shared metadata fallback compatibility", () => {
  it("loads numbered metadata, object thumbnail and array chapters without replacing manifest priority", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-fallback-"));
    try {
      const video = path.join(root, "video.mp4");
      fs.writeFileSync(video, "offline fixture");
      fs.writeFileSync(path.join(root, "thumb.jpg"), "offline fixture");
      const data = { title: "Fixture title", description: "Fixture description", tags: ["history"], format: "longform", thumbnail: { file: "thumb.jpg" }, chapters: [{ time: "0:00", title: "Open" }] };
      fs.writeFileSync(path.join(root, "metadata_v2.json"), JSON.stringify({ ...data, title: "Old title" }));
      fs.writeFileSync(path.join(root, "metadata_v10.json"), JSON.stringify(data));
      const pkg = loadYouTubePackage({ packageDir: root, videoPath: video });
      expect(pkg.title).toBe("Fixture title");
      expect(pkg.thumbnailPath).toBe(path.join(root, "thumb.jpg"));
      expect(pkg.description).toContain("0:00 Open");
      expect(pkg.privacy).toBe("private");
      expect(pkg.madeForKids).toBe(false);
      fs.writeFileSync(path.join(root, "PACKAGE_MANIFEST.json"), JSON.stringify({ ...data, title: "Manifest title", thumbnail: "thumb.jpg", chapters: "0:00 Open" }));
      expect(loadYouTubePackage({ packageDir: root, videoPath: video }).title).toBe("Manifest title");
    } finally { fs.rmSync(root, { recursive: true, force: true }); }
  });
});
