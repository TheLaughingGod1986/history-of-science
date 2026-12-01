# History of Science — strategy

What to make, the week, the hooks, packaging and how we measure. Set 25 Sep 2026 from `audits/HOS_STUDIO_AUDIT_2026-09-25/AUDIT.md`. It replaces the channel vision, the Shorts cadence lock, the open/out lock (its rules are in `STUDIO_PLAYBOOK.md` §7) and the Animistry and HeyHistorically inspiration locks. Those are in `_archive/` for history.

How to build and ship is `STUDIO_PLAYBOOK.md`. Titles and thumbnails are `THUMBNAIL_AND_TITLE_RULES.md`.

## The channel

| | |
|---|---|
| Name | **History of Science** · `@HistoryOfScienceYT` · `UCXp7HkBIl1LgaznXuZHJyRg` |
| Brand line | How we discovered what we know. |
| Tagline | Discovery. Wonder. Proof. |
| Look | Premium **3D cartoon** (Animistry-class): warm cinematic light, period labs, wards and studies |
| Voice | Ben Orbit Narrator (British), upbeat and clear |
| Side character | **The Explorer**, every 3–5 scenes, never the star (`01_Character/CHARACTER_BIBLE.md`) |
| Audience | Curious people of any age, on a phone. Child-obvious, never childish. |
| Not | Orbit With Ben, the Orbit robot, war or politics history, dread essays, 15-minute lectures |

## The lane

**A familiar thing, and the moment we found out the truth about it.** Germs on your hands. The bones inside you. The table on every classroom wall. The viewer already knows the thing; the film shows the person, the room and the proof that changed what everyone believed.

Every film answers three things by the end: what people believed before, the moment it was proved, and what became possible after.

Inspiration: [Animistry](https://www.youtube.com/@ytAnimistry) for the look and long-form immersion. [HeyHistorically](https://www.youtube.com/@heyhistorically) for Shorts as standalone hooks that feed one long through the Related pill. Steal the craft, not the war topics or the runtimes.

## The week

**Ben, 7 Nov 2026:** one long and **four** Shorts a week (was three; two from 007 on stay test B, search-titled; see AGENTS.md). Never more than one Short a day.

| Day (UK) | Type | Job |
|---|---|---|
| Thu 18:00 | Long, 7–9 min | The new search-led film, **normal publish, not a Premiere** |
| Sat 11:30 | Short (16–19 s) | Go-public-day Short promoting the new long (see note); search phrase or question title |
| Fri 11:30 | Short (16–19 s) | Promotes the new long (now public, so Related points at it); search phrase or question title |
| Sun 11:30 | Short (16–19 s) | Rotates a cluster winner or tests next month's candidate topic before scripting (search-led plan `hos-search-2027-01`, Ben OK 24 Nov 2026) |
| Tue 11:30 | Short (16–19 s) | Rotates a cluster winner or tests next month's candidate topic before scripting (every Short title is a search phrase or question) |

- **Note (Ben, 7 Nov 2026):** Thursday 11:30 was preferred for the go-public-day Short (same idea as Orbit's Short on the long's day), but it would publish before the Thu 18:00 long and break "never a Short before its long is public". Saturday 11:30 takes that slot — the next free day that is not already a Short day.
- A Short never goes out before the long it promotes is public.
- Fill calendar gaps only with ready approved cuts, not placeholders to hit the number.
- Each Short points at the film it is about, through Studio Related. The week is spread across films, not a burst of Shorts on one film in consecutive days.
- Films that already won stay in the rotation.
- **Topic fatigue (5 Oct 2026, R2):** at most 6 Shorts in a row on one topic. Stop a topic after **2 not-fed Shorts in a row** (see *Measure*), then give it a 2-week break.
- No Premieres until subscribers are in the hundreds. All three HOS longs premiered; Germs has 4 views after three weeks. Orbit saw 0 views in a Premiere's first hour.
- A finished film beats a rushed one. If a film isn't ready by Thursday, fill the week only with ready approved back-catalogue Shorts — never placeholders.

## Short hook (16–19 s from 19 Nov 2026)

**Every new Short:** `studio/RULES.md` → *Shorts house rules (Ben, 19 Nov 2026)*. Summary:

Two lines, then one hard fact. No greeting, no build-up. **16–19 s** total; the last line loops into the first.

**Line 1 (5–7 words)** is the surprising truth about a familiar thing, spoken in the first second: *"Your hands were killing patients."* *"You can see through your own hand."*

**Line 2** is the stay line: the person or moment that proved it. *"One doctor washed them, and the dying stopped."*

### The first two seconds

1. **Start mid-action.** Trim the Veo ease-in so frame 0 is already at the peak.
2. **Frame 0 is a moving premium 3D cartoon** of a famous object or moment people recognise instantly (kite in the storm, Newton's apple, Jenner and the cow, the Curies' vial). **No archival footage, paintings or stills.** Never a blank desk or empty room. **Every Short gets its own open:** never reuse an opening background from the last 10 Shorts (R3; `gate_shorts_open.py` checks frame 0).
3. **Subject and surprise within ~1.5 s.** The first words are the claim. Never "Imagine…", "In 1895…", or "Stay, and I'll show you…" (or any variant).
4. **Something visibly changes by about 1 s.** A short sound on frame 0.
5. **Caption on frame 0:** the **first line is the concrete fact**, not a two-word ALL CAPS label; yellow keyword on the fact is fine.
6. **The Explorer is never at frame 0.** He can arrive from about 1 s.

Topics anyone can share without knowing history: famous objects, people, images, dated events. The promoted film's exact live title is on screen at 9–14 s. Captions all the way through. For Facebook mirroring, never re-post an old winner cut; recut in this style only when that Short is picked for a Facebook mirror (not a batch).

### Anomaly-first open (experiment HOS-2026-11-E1, Chief h47, 5 Nov 2026)

The six new Test B Shorts on films 008, 009 and 010 only. Assemblers follow `.cursor/rules/hos-build-shorts.mdc` → *Anomaly-first open*. In short: words 1–4 are the physical contradiction by 2.0 s over subject motion already running; no "In \<year\>," and no bare biographer-name opening; cuts at 1.8–2.5 s and again before 4.5 s; no plate held over 3.5 s in the first 8 s; no VO pause over 0.25 s in 0–5 s; 22–25 s; payoff start at or after 70% of the runtime; loop tail under 1.2 s. J1004 (PR #366) still locks the words, including 009 Short B's "one minute" / "one second" and 010 Short A's sentence ending by 2.85 s. `gate_shorts_open.py` checks this on those films. Readout 3 Dec 2026, in the OWB repo `05_Analytics/tests/SHORTS_TESTS.md`.

## Long hook

- **The first 3 s of picture are the story itself.** No logo, no title card, no bumper.
- **Sentence one is the promise.** Name the payoff within 30 s: the belief, the moment it broke, and what it made possible.
- **008–010 opening (experiment HOS-2026-11-E2, Chief h47, 5 Nov 2026):** assemblers follow `studio/RULES.md` → *Teach on screen* → *Proof-first first 30 seconds*. In short: the first-minute milestones stay; 0:00–0:30 cuts under 4.5 s with at least 7 moving plates; 0:05–0:15 is the apparatus or the physical proof; the first animated DATA+SCALE graphic is between 0:25 and 0:40. No remint and no VO rewrite. Readouts 3 Dec 2026 and 3 Jan 2027, in the Orbit repo `05_Analytics/tests/HOS_LONG_TESTS.md`.
- **5 acts, cause and effect.** This happened, but, therefore. Each act teaches one idea a newcomer can say out loud afterwards.
- **The out is the cream end card** (`STUDIO_PLAYBOOK.md` §7). The last spoken line hands off to the next film. No "thanks for watching".

## Packaging

- **The title is one concrete promise about a familiar thing.** Not the *How Did We Discover X?* formula every week (`THUMBNAIL_AND_TITLE_RULES.md` §1).
- **Every long sits beside big neighbours** (1 Oct 2026): at least 3 TED-Ed or education videos with 1M+ views on the same subject, and our title, description opening and tags use its subject noun. That is where 002's daily views come from (108 of 126 from suggested, 55.6% from TED-Ed's Mendeleev video). `STUDIO_PLAYBOOK.md` §2.
- The thumbnail adds to the title, never repeats it. 2–4 words.
- The description opens on the real subject, then chapters, then sources.
- No hashtags in titles. Never reuse the title of a live video.

## Picking the next film

**Search-led topic method (effective for topics locked from 1 Jan 2027 · Ben OK 24 Nov 2026 · `hos-search-2027-01`, `STUDIO_PLAYBOOK.md` §2; reconciled with Ben's 30 Nov 2026 three-number/lane-check/English-market gate in `studio/RULES.md`):**
1. Read the latest weekly `hos-search-research` report (`orbit-with-ben` `05_Analytics/hos/search_research/<date>.md`) and `audits/weekly/<date>/REPORT.md`. Daily `hos-ideas` is paused from 24 Nov 2026.
2. Pick from the four Anglosphere adult clusters inside HOS's 3D cartoon discovery lane: **(1) Electricity & Inventor Rivalries**, **(2) Nuclear & Modern Physics**, **(3) Accidental & World-Changing Inventions**, **(4) Breakthrough & Lost Engineering** (no space/Orbit overlap, no combat/Field Order History overlap, no health/vaccines, no pseudo-science).
3. Clear the 8-step search-led gate plus the 30 Nov three-number/lane check: demand (10k–150k/mo, comp ≤45 under `hos-search-2027-01`, ≤50 general floor), busyness ≤3 English long videos/day in the last 7 days (amber 3–6 only with <5 same-angle videos in 14 days; red >6 or any 100k+ channel long in 7 days; re-check 7 d and 48 h before air), Anglosphere adult value (US/UK/CA/AU/IE/NZ among top markets + US Education RPM proxy), signed-out US top-10 gap, small-channel `<50k` ≥5× outlier proof, **package first** (3 query-first titles + hook, ≤50 chars where query allows, + 2 thumbnail ideas before any script), cluster chain, Shorts-as-test signal, and monthly own search-terms read.
4. **Neighbour pool (tie-breaker only from 1 Jan 2027; was blocking 1 Oct 2026):** `neighbours.py` (≥3 education videos at 1M+ views) serves as a tie-breaker and subject-word source for descriptions and tags (never channel names).
5. **14-day test bar per long (vs HOS best long of 162 views):** **500+ views** = keep the cluster · **162–499** = one more film · **under 162** = drop or change (always reported with impressions, CTR, and US+UK+CA+AU share).
6. Fill `PRE_BUILD_VIDIQ_AUDIT.md` and `TOPIC_OPPORTUNITY_SCORE.md`. Rule-E review and **the elected Chief (Claude first; Codex, Gemini, then Grok Bot on failover) locks on the desk** (Ben watches the finished film; `AGENTS.md`).

Candidates are in `VIDEO_BACKLOG.json` and `jobs/WIP.json` `next_hos` (existing `next_hos` topics stay, but none is locked for 2027 without passing the search-led gate).

## Measure

- **Every Monday**, `tools/weekly_public_audit.py` writes `audits/weekly/<date>/REPORT.md`.
- **Every Short at 48 hours:** read stayed-to-watch in Studio and log it with its frame 0 in `audits/SHORTS_LOG.md`. The first Studio read sets the baseline. Aim for 45%, then 60%.
- **Every Short on day 1 (5 Oct 2026, R1 and R5):** read its **Shorts-feed share** in Analytics and log it in `audits/SHORTS_LOG.md`. 50% or more means YouTube fed it; under that, it wasn't fed. Under about 50 views, % viewed is noise, so never call a Short on it. Aim for a day-1 average viewed of 60% or more; that is a target, not a gate. These are reads after publishing, not ship gates.
- **Every long at 7 days:** impressions, CTR (judge only past about 500 impressions), average percentage viewed, and views from Shorts (Related).
- **A weak upload is a result, not a re-upload.** Nothing public is remade or replaced.
- Change one thing at a time across a week's Shorts, and keep what beats the previous week by 3 points or more.
- Hold this strategy for four weeks (to 22 Oct); the 5–6 Oct Shorts feed rules (R1–R5, R7, R8) are additions, not a new lock. The only weekly question is whether stayed-to-watch went up. No new "locked" doc before then.

### Shorts feed rules (Claude ruling, 5 Oct 2026)

Mirrored from Orbit With Ben (`orbit-with-ben` `a909731`, plus R7 and R8 from `01880dc` on 6 Oct 2026: `AGENTS.md` standing lesson 5 and `docs/ORBIT_PLAYBOOK_LESSONS.md` §6). Evidence: a YouTube Analytics read of 60 public Orbit Shorts after the Moon Short `dQlOgsDGmtA` stalled. On day 1 a Short is either fed by the Shorts feed or it isn't: fed Shorts (40) had a median of 85.5 day-1 views, 85% from the feed; not-fed Shorts (20) a median of 13, 15.5% from the feed. Retention did not separate them. Orbit's Moon run was fed for six Shorts, then stopped being fed.

| Rule | HOS form |
|---|---|
| **R1 · Score by feed share** | Day-1 Shorts-feed share, 50% or more = fed. Ignore % viewed under ~50 views. A post-publish read, not a ship gate. |
| **R2 · Topic fatigue** | At most 6 in a row on one topic; stop after 2 not-fed in a row; then a 2-week break. |
| **R3 · Own open** | Frame 0 shows the subject the title names; no opening background from the last 10 Shorts. `gate_shorts_open.py check` compares frame 0 with the last 10 Shorts as well as ±14 days. |
| **R4 · Host never at frame 0** | Already HOS rule 6 above: the Explorer can arrive from about 1 s, never at frame 0. |
| **R5 · Retention target** | Day-1 average viewed 60% or more. A target, not a gate. |
| **R7 · Ending** | The last card shows the promoted long's **exact live title** (as well as at 9–14 s), and the Short's end link (on a Short, the Related video) points at **that long's id**. Never a generic "watch the full film". (Orbit `dQlOgsDGmtA`, Auditor 6 Oct: generic title, no long id.) |
| **R8 · Music bed** | Every Short carries a music bed for its full length, under the VO and through the loop hold. A VO-only Short fails the ship gate. |

R6 (re-uploads one at a time) is already covered: one Short a day, and a weak upload is a result, never a re-upload.
