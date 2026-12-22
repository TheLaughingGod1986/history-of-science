/** J6719: read-only readback of HOS 013 long bJkyjRru668 (no writes to YouTube). */
import fs from "fs";
import path from "path";
import { youtubeAccessToken } from "../src/lib/publishing/youtube-token";
const HOS = "UCXp7HkBIl1LgaznXuZHJyRg";
const VIDEO = "bJkyjRru668";
const PKG = path.resolve(__dirname, "../../02_Video-Projects/013_Darwin-Wallace-Evolution/11_Upload-Package");
const OUT = path.join(PKG, "API_READBACK_J6719.json");
async function yt(t: string, url: string) {
  const r = await fetch(url, { headers: { Authorization: `Bearer ${t}` } });
  return { status: r.status, json: (await r.json()) as any };
}
async function main() {
  const t = await youtubeAccessToken();
  const ch = await yt(t, "https://www.googleapis.com/youtube/v3/channels?part=id,contentDetails&mine=true");
  const chItem = ch.json.items?.[0];
  if (chItem?.id !== HOS) throw new Error(`not HOS (${chItem?.id})`);
  const v = (await yt(t, `https://www.googleapis.com/youtube/v3/videos?part=snippet,status,contentDetails,processingDetails&id=${VIDEO}`)).json.items?.[0];
  if (!v) throw new Error("video not found");
  const desc = fs.readFileSync(path.join(PKG, "Descriptions/darwin_long_description_v03.txt"), "utf8").trim();
  const tagsFile = fs.readFileSync(path.join(PKG, "Tags/darwin_long_tags_v02.txt"), "utf8");
  const caps = (await yt(t, `https://www.googleapis.com/youtube/v3/captions?part=snippet&videoId=${VIDEO}`)).json.items || [];
  const uploads = chItem.contentDetails.relatedPlaylists.uploads;
  const pl = (await yt(t, `https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults=50&playlistId=${uploads}`)).json.items || [];
  const ids = pl.map((i: any) => i.contentDetails.videoId).join(",");
  const others = (await yt(t, `https://www.googleapis.com/youtube/v3/videos?part=snippet,status&id=${ids}`)).json.items || [];
  const clash = others.filter((o: any) => o.id !== VIDEO && (o.snippet.title === v.snippet.title || o.status.publishAt === v.status.publishAt || /darwin/i.test(o.snippet.title)))
    .map((o: any) => ({ id: o.id, title: o.snippet.title, privacy: o.status.privacyStatus, publishAt: o.status.publishAt || null }));
  const out = {
    readAt: new Date().toISOString(), id: VIDEO, channelId: v.snippet.channelId, title: v.snippet.title,
    privacyStatus: v.status.privacyStatus, publishAt: v.status.publishAt, uploadStatus: v.status.uploadStatus,
    madeForKids: v.status.selfDeclaredMadeForKids, containsSyntheticMedia: v.status.containsSyntheticMedia ?? null,
    categoryId: v.snippet.categoryId, defaultLanguage: v.snippet.defaultLanguage ?? null, defaultAudioLanguage: v.snippet.defaultAudioLanguage ?? null,
    duration: v.contentDetails.duration, descriptionMatchesFile: v.snippet.description.trim() === desc,
    tagCount: (v.snippet.tags || []).length, tagsFileLines: tagsFile.split(/[\n,]/).map((s) => s.trim()).filter(Boolean).length,
    thumbnailMaxres: v.snippet.thumbnails?.maxres?.url || v.snippet.thumbnails?.high?.url || null,
    processing: v.processingDetails?.processingStatus ?? null,
    captions: caps.map((c: any) => ({ language: c.snippet.language, kind: c.snippet.trackKind, status: c.snippet.status })),
    otherDarwinOrSameSlotVideos: clash,
  };
  fs.writeFileSync(OUT, JSON.stringify(out, null, 2) + "\n");
  console.log(JSON.stringify(out, null, 2));
}
main().then(() => process.exit(0), (e) => { console.error(e); process.exit(1); });
