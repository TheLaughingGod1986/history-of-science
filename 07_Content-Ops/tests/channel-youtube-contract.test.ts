import { afterEach, describe, expect, it, vi } from "vitest";
import * as channel from "../scripts/channel-youtube";
const hooks = vi.hoisted(() => ({ token: vi.fn(), env: vi.fn(), register: vi.fn() }));
vi.mock("../src/lib/publishing/youtube-token", () => ({ youtubeAccessToken: hooks.token }));
vi.mock("../src/lib/env", () => ({ getEnv: hooks.env }));
vi.mock("../src/lib/publishing/hos-buffer-register", () => ({ registerHosShortForBuffer: hooks.register }));
afterEach(() => vi.clearAllMocks());
describe("HOS shared uploader adapter contract", () => {
  it.each(["/hos/package", "/ww2/package", "/orbit/package"])("keeps HOS defaults and auth for %s", async pkg => {
    hooks.token.mockResolvedValue("mock-hos");
    expect(channel.uploadFor(pkg)).toEqual({ categoryId: "27", defaultLanguage: "en-GB" });
    expect(await channel.youtubeAccessToken(pkg)).toBe("mock-hos");
    expect(hooks.token).toHaveBeenCalledWith();
  });
  it("retains its environment guard before upload", async () => {
    hooks.env.mockImplementation(() => { throw new Error("mock missing environment"); });
    await expect(channel.beforeUpload({} as Parameters<typeof channel.beforeUpload>[0])).rejects.toThrow("mock missing environment");
  });
  it("registers a Short through the HOS hook without posting it", async () => {
    hooks.register.mockReturnValue({ uploadsFile: "/mock/hos/UPLOADS.json", entry: { sha256: "mock-checksum" } });
    const result = await channel.afterUpload({ resolved: { format: "shorts", videoPath: "/mock/short.mp4", relatedVideoId: "parent", social: null }, flag: () => false, videoId: "mock-short", repoRoot: "/mock/hos", identity: {} } as unknown as Parameters<typeof channel.afterUpload>[0]);
    expect(hooks.register).toHaveBeenCalledWith({ hosRepoRoot: "/mock/hos", videoId: "mock-short", mediaPath: "/mock/short.mp4", longId: "parent", standalone: undefined, social: null });
    expect(result.buffer).toMatchObject({ registered: true, deferred: expect.stringContaining("no post") });
  });
  it("never registers a long or a no-buffer Short", async () => {
    for (const format of ["longform", "shorts"] as const) {
      await channel.afterUpload({ resolved: { format }, flag: () => true, videoId: "mock", repoRoot: "/mock", identity: {} } as unknown as Parameters<typeof channel.afterUpload>[0]);
    }
    expect(hooks.register).not.toHaveBeenCalled();
  });
});
