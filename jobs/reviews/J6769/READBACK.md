# J6769 — 22 December 2026 readback and release-record correction

Codex covering. This is a partial delivery, not final release PASS. J6719 stays held.

Fresh hard reload at 22:35:47Z on the existing HOS Studio tab, actual CDP 9460 (the legacy HOS launcher points at Flow port 9222, which denies this video). Channel UCXp7HkBIl1LgaznXuZHJyRg verified. Processed, Private, scheduled 31 December 18:00 UK/UTC, not Made for Kids, AI disclosure Yes. Exact description matches approved v03; eight actual tag strings match v02, sorted in Studio. Test 1: two thumbnails, no titles, INITIALIZED/NOT_PUBLIC. No public watch page opened; no settings saved.

Studio became unresponsive during playlist inspection. Separate Playwright reads and raw CDP Runtime evaluation timed out. A bounded terminateExecution attempt timed out; Page.reload acknowledged but a subsequent Playwright read still stalled. Helpers stopped; browser was not closed or restarted. No live writes, spend, re-upload, render or Shorts scheduling.

Release records now name the existing upload and completed Ben approval (J6319, exact v02, 17:40:52.829Z). Immutable PACKAGE_MANIFEST and historical receipts/master/CUT_MANIFEST preserved; POST_UPLOAD_RECORD_v01.json supplies post-upload identity and outstanding work. UPLOADS and status distinguish scheduled/processed from unfinished Studio work. T064 correction is supplied on OWB PR 2230.

Validation: status_board --check PASS (37 films); check_all.sh 013 ALL CHECKS PASS after linking the checkout's installed node_modules (initial fresh-worktree run failed because dependencies were absent); lint:package 013 PASS with existing missing captions warning; live channel:audit 87 videos, 0 errors. Ledger verdict and 8 packaging tests PASS; armed T064 excluded from running/decided totals and both exact hashes/makers retained. Follow-ups J6770–J6776 cover two lane checks, 6/48-hour reads, observed test start, result and public pinned question. Dates release only timed checks; Public/test states require observation.

Remaining in J6769: end screen last 20 seconds Subscribe + public handoff VbPubYd6Fbs (fresh target verification first); 310-second card and justified second topical card; series playlist; timing-checked script-derived en-GB SRT preserving tracks; final screenshots/full Studio checklist including Premiere, notify subscribers, paid promotion and education settings. Paid No is blank in Studio although API says false; notifySubscribers reads NONE; Academic system Other. Correct these one save at a time under current rules, re-reading Audience/Visibility after each save. Do not infer them passed from the channel audit. Pin is queued after observed Public, not posted early.

## Studio finishing, 22 December 2026 22:53–23:03Z (Claude Code, run 2)

Studio tab on CDP 9460 was still hung (Runtime.evaluate timed out after /json/activate). Closed that one tab and opened one fresh Studio tab; drove it by raw CDP per page (Playwright's browser-wide connect hung again mid-run). Chrome itself was not restarted.

Saved, one at a time, and re-read after a full navigation away and back:

- **End screen:** Subscribe (History of Science) + Video "The Willow Tree That Was Made of Air" (VbPubYd6Fbs, the manifest's endScreenTargetVideoId), both 8:15:00–8:35:00 (last 20 s of the 8:36 cut). Target verified Public by oEmbed (title "The Willow Tree That Was Made of Air", author History of Science) before saving; picked by matching the ID in the picker card, not the title. No end screen existed before.
- **Card:** one Video card at 5:10:00 (310 s) to VbPubYd6Fbs, per manifest infoCards. No second card: the manifest names one card and nothing in HOS studio/RULES.md calls for a second; not justified.
- **Playlist:** added to the only HOS playlist, "How Did We Discover…? Atoms, the Periodic Table, Germs and X-Rays | History of Science" (the same playlistId the other 7 HOS manifests use). API confirms membership.
- After saves: Audience = not Made for Kids (set by you); Visibility = Scheduled; altered content Yes (radio checked); Save disabled (no pending edits). Paid promotion set to No (one save, 23:03Z); after reload MFK No, Paid No, Altered Yes, Visibility Scheduled, playlist kept; API re-read private + 2026-12-31T18:00:00Z (`API_READBACK_2026-12-22T2303Z_after_paid.json`). A stray dirty state from opening the visibility control was discarded with Undo changes, not saved.

Data API readback 23:02:09Z (`API_READBACK_2026-12-22T2302Z.json`): auth channel HOS, private, publishAt 2026-12-31T18:00:00Z, processed/succeeded, madeForKids false, in the series playlist; captions = one auto ASR track only. Screenshots (gitignored images, kept on the Mini): ~/_desk/J6769cc/ es_after_reload.png, card_after_reload.png, details_after.png, es_vid3.png. Test & Compare not opened or touched this run.

**Still open in J6769:** script-derived, timing-checked en-GB SRT for this exact cut (none exists yet: only VO word-level STT for vo_v01/pickups and Short SRTs; needs building against cut_v02 part offsets); notify subscribers and Premiere still to be confirmed in Studio; final test screenshot; channel:audit + Studio checklist after these saves. Not a release PASS.
