### Package lint
```text

> content-ops@0.1.0 lint:package
> tsx scripts/package-lint.ts --film 008

SKIP  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
PASS  02_Video-Projects/008_Lightning-Franklin/10_Shorts/SHORTS_RELEASE.json

```
### Channel audit after cover save
```text

> content-ops@0.1.0 channel:audit
> tsx --env-file=.env scripts/channel-audit.ts

PASS  Short WRbU25M0joY  private 2026-12-15 11:30 UK  What Is a Leyden Jar?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short TRkMMfqGez4  private 2026-12-13 11:30 UK  Why Do Astronauts Float in Space?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  wiyfRnsTfTY  public  How Isaac Newton Proved Gravity Using the Moon
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short Q06JznmpgyE  private 2026-12-12 11:30 UK  Who Proved Lightning Is Electricity?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short FZTj5Pt8ae4  private 2026-12-11 11:30 UK  When Did Halley's Comet Come Back?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short G0IcPkqhDCg  private 2026-12-08 11:30 UK  What Were Franklin's Bells?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short f_-BsKZf8X0  public  Why Did Franklin Never Patent the Lightning Rod?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short 3QEIJ2I8q9s  private 2026-12-06 11:30 UK  Did an Apple Fall on Newton's Head?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short 4sYTV_rQcqs  public  How Does a Lightning Rod Work?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short __UtUYdEUwg  public  Why Was Franklin's Kite Experiment So Dangerous?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  YqCWYlv_LCY  public  Benjamin Franklin's Kite Experiment Explained
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short 9ETHUOUH5-A  private 2026-12-05 11:30 UK  How Did Newton Discover Gravity?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short OhdDVA9kWBk  private 2026-12-04 11:30 UK  What Would Happen If the Moon Stopped Moving?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short mpK3D6S7WLk  private  What Killed the Dinosaurs?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short sMPlMuxK3YU  private  Are Birds Really Dinosaurs?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short el30-mHiH-0  public  How Does the Heart Pump Blood?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short Bks_JLId1ew  public  How Do Plants Make Oxygen?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short l8bxm9L3zl8  public  How Does a Blood Pressure Cuff Work?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short ChbsigHD5_o  public  How Do Plants Clean the Air?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short xgx2lYHhYZM  public  Why Is It Called a Vaccine?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short wkyGOKepjeQ  private  What Is Variolation?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short jkUZpyO71lU  private  How Was Smallpox Eradicated?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short sY0PSQFxjp8  private  What Is Variolation?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short fgsR8yAHr5s  private  How Does the Heart Pump Blood?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short Sq_lV89VMUs  private  How Does a Blood Pressure Cuff Work?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short xzKoHg0E0_U  public  What Is Dalton's Atomic Theory?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short Wvjd8g0CpzE  public  The Blood Vessels Finer Than a Hair
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short cLKDiYP55J8  public  What Was the Edward Jenner Experiment?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  ETynHpIYLeY  public  How Was the First Vaccine Made? (And Why It's Named After a Cow)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short PFj6172YU4Q  public  One Tight Band Proved Your Blood Goes Round
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  VbPubYd6Fbs  public  The Willow Tree That Was Made of Air
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short xHnIi9GqOsM  public  Why Do Veins Have Valves?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short qW2OsD4mujc  public  The Four Elements Were Wrong
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short pWySvZsneZg  public  Why Gold Foil Bounced Rutherford's Particles Back
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short BW_CFAX-mxc  public  Is the Heart a Pump?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short Rl2uZ-KOTl8  public  Your Heart Pumps More Blood Than You Have
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  wwcjcFfC-5M  public  The Tied Arm That Proved Your Blood Circulates
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short AMSriTQ-lcQ  public  Are Marie Curie's Notebooks Still Radioactive?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short -3L6HzJ_d_4  public  What Is the Pasteur Swan Neck Flask Experiment?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short OnJ8MFu0Mi0  public  How Did John Snow Stop Cholera?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short 4WUs0beKn0A  private  Why Is It Called a Vaccine?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  long  uAomPaOBrM8  private 2026-12-10 18:00 UK  Experiments That Changed the World (Blood, Germs and Atoms)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  Hmw4iMDfWFE  private  DUPLICATE STUB - do not publish (J0878)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short LCZRHUyTiq0  public  What Are Cathode Rays?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short -I_GHK-GcFs  private  What Was the Edward Jenner Experiment?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short 1-BZaFIMwYU  private  What Is the Pasteur Swan Neck Flask Experiment?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short oKqmnJNGiHg  public  How Was Phosphorus Discovered?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short clV6E10NLPw  public  The spray that stopped surgery killing patients
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short c2q7w0pgcn8  public  Who Discovered Infrared Light?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short TbMMJSRKC3U  public  He said every eighth element repeats
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short 29bpGAI0wb8  public  What happens if you keep cutting gold in half?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  GHZDsiH7L7A  public  What's Inside an Atom? Mostly Empty Space
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [tags.count] long: 13 tags (want 5–8)
PASS  Short 5n7xFQRBUvI  private  Is the Heart a Pump?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short qOZgess30h0  public  Invisible life is still everywhere
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short mTY67qet7cM  private  One Tight Band Proved Your Blood Goes Round
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short KIWJRl0dzjw  private  One Tight Band Proved Your Blood Goes Round (duplicate)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
   warn  [tags.count] Short: 11 tags (want 5–8)
PASS  Short K0TQHg4XCHY  private  The Four Elements Were Wrong (duplicate)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [tags.count] Short: 11 tags (want 5–8)
PASS  Short JI2ewIT1KSM  private  The Four Elements Were Wrong (duplicate)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [tags.count] Short: 0 tags (want 5–8)
PASS  Short x_3L_IdYgEc  private  The Blood Vessels Finer Than a Hair
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short 6btaax7wp2E  private  The Blood Vessels Finer Than a Hair (duplicate)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [tags.count] Short: 13 tags (want 5–8)
PASS  Short Pp5LmjsduI4  private  The Four Elements Were Wrong
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short DdggTdAzk84  private  Why Gold Foil Bounced Rutherford's Particles Back (duplicate)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [tags.count] Short: 13 tags (want 5–8)
PASS  Short VZsUxmzGyyE  private  hos 005 s01 the sum v02 (duplicate)
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [tags.count] Short: 0 tags (want 5–8)
PASS  Short JyRjM-9Yc8g  private  Why Gold Foil Bounced Rutherford's Particles Back
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short 1lszTrYRp-8  private  Your Heart Pumps More Blood Than You Have
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short CUu8k38iAMc  private  The first X-ray showed a wedding ring
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short zI_eD3vFWmE  public  The first X-ray showed a wedding ring
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short xvanpsLeADE  public  How did Röntgen see bones without cutting
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short oowAOWTBoq0  public  How X-rays Were Discovered by Accident
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  frP_YrNShsU  public  How Did We Discover X-rays?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short LanTHJckYx8  public  What other table has empty chairs?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short nba0-f7PPeU  public  Why tellurium sat before iodine
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short CnHwX1L9XHg  public  Gallium sat where the table said
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short nFQRWmpulTQ  public  He predicted a metal before it was found
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short uU12JA5rMWg  public  The periodic table's empty chairs
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  AL_-qlWko_g  public  How Did We Discover the Periodic Table?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short kzDiVk4603s  private  He predicted a metal before it was found
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short sILtQxgYQk8  public  A flask that proved germs come from outside
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short 93fPUG-hW0A  private  Invisible life is still everywhere
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short 8_Edn_HCi1s  public  Germs hitch a ride on you
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short iqToagXnjX0  public  Microbes in a drop of pond water
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short H1y0DXFVmw8  public  Germs don't cast a shadow
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  long  _C92tIJCk8A  public  How Did We Discover Germs?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
PASS  Short PlihWC5uA2E  private  Why Do Veins Have Valves?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off
PASS  Short vEg_tLIm0Co  private  Are Marie Curie's Notebooks Still Radioactive?
   paid product placement: false
   warn  [ai-disclosure] Data API omits altered/synthetic — confirm Yes in Studio (Altered content)
   warn  [embeddable] embedding is off

85 videos, 0 errors.
Coverage notice: playlistItems.list returned 86 raw rows across 2 page(s) (totalResults=86) with 3 duplicate ID(s) (wwcjcFfC-5M, clV6E10NLPw, TbMMJSRKC3U) -> 83 unique playlist IDs.
Direct videos.list recovery: 2 known HOS ID(s) omitted from playlistItems.list confirmed on channel via direct lookup: PlihWC5uA2E (private), vEg_tLIm0Co (private).
Coverage totals: 85 audited HOS video(s) (48 public; channel statistics.videoCount=48).
Confirm in Studio (not readable through the API):
  - AI disclosure = Yes (confirm by eye)
  - Every video: Altered / synthetic content = Yes (Data API videos.list omits this field)
  - Shorts: Related video points at the long it promotes (set at 18:05 on the long's day if needed)
  - Longs: end screen (related long + Subscribe) and 2 cards, none in the first minute
  - Longs: Test & Compare (title+thumbnail pairs, or thumbnails only) running after publish
  - Longs: pinned comment posted as the channel
  - Paid promotion = No; education fields (concept overview, secondary, GCSE subject)
  - Automatic places off; comments on (Basic moderation); Studio time zone London

```
### Repository and film checks
```text

== durable desk handoffs
..............................
----------------------------------------------------------------------
Ran 30 tests in 0.094s

OK
No new messages for Codex.

=== /Volumes/MiniWork/scratch/tmpmwm5_mau/inbox/6_031_edit.md
<!-- hos-desk v1 from=claude to=codex film=031 stage=edit status=task -->
Decide the handoff
decision=refresh code=j2324-safe-role-routing pid=100 sha256=78355ee783e8441fb40e7167e56b1fd2def952c7aae8cd4cf818e04d39e2acf2
{"old_pid": 100, "pid": 101, "code": "j2324-safe-role-routing", "sha256": "78355ee783e8441fb40e7167e56b1fd2def952c7aae8cd4cf818e04d39e2acf2", "confirmed_at": "2026-12-03T23:35:15.204866+00:00"}
decision=refresh code=j2324-safe-role-routing pid=100 sha256=78355ee783e8441fb40e7167e56b1fd2def952c7aae8cd4cf818e04d39e2acf2
decision=refresh code=j2324-safe-role-routing pid=100 sha256=78355ee783e8441fb40e7167e56b1fd2def952c7aae8cd4cf818e04d39e2acf2

=== /Volumes/MiniWork/scratch/tmp6hyao8ll/inbox/4_031_edit.md
<!-- hos-desk v1 from=claude to=chief,codex film=031 stage=edit status=task -->
Decide the handoff

=== /Volumes/MiniWork/scratch/tmp6hyao8ll/inbox/4_031_edit.md
<!-- hos-desk v1 from=claude to=chief,codex film=031 stage=edit status=task -->
Decide the handoff
No new chief-role messages for grok.
Handed 4 from codex back to grok
No new messages for Grok.

=== /Volumes/MiniWork/scratch/tmp6hyao8ll/inbox/4_031_edit.md
<!-- hos-desk v1 from=claude to=chief,codex film=031 stage=edit status=task -->
Decide the handoff
Acknowledged 4 with outcome 9
No new chief-role messages for grok.
No new messages for Grok.
No new messages for Gemini.

=== /Volumes/MiniWork/scratch/tmpvjhc8i5w/inbox/5_031_edit.md
<!-- hos-desk v1 from=claude to=gemini film=031 stage=edit status=task -->
Decide the handoff
agent exited <MagicMock name='run_agent()' id='4428781216'>; message left in /Volumes/MiniWork/scratch/tmpvjhc8i5w/inbox/5_031_edit.md
HOS desk watcher j2324-safe-role-routing pid=20107 sha256=78355ee783e8441fb40e7167e56b1fd2def952c7aae8cd4cf818e04d39e2acf2

=== /Volumes/MiniWork/scratch/tmpu_8hiasw/inbox/10_031_vo.md
<!-- hos-desk v1 from=claude to=codex film=031 stage=vo status=task -->
Check recording
agent exited 2; message left in /Volumes/MiniWork/scratch/tmpu_8hiasw/inbox/10_031_vo.md

=== /Volumes/MiniWork/scratch/tmpu_8hiasw/inbox/10_031_vo.md
<!-- hos-desk v1 from=claude to=codex film=031 stage=vo status=task -->
Check recording
agent exited 2; message left in /Volumes/MiniWork/scratch/tmpu_8hiasw/inbox/10_031_vo.md
No new messages for Codex.
https://github.com/owner/repo/issues/694#issuecomment-1

=== /Volumes/MiniWork/scratch/tmptdizpddv/inbox/6_031_edit.md
<!-- hos-desk v1 from=claude to=chief film=031 stage=edit status=task -->
Decide the handoff

=== /Volumes/MiniWork/scratch/tmptdizpddv/inbox/6_031_edit.md
<!-- hos-desk v1 from=claude to=chief film=031 stage=edit status=task -->
Decide the handoff
No new messages for Grok.
No new messages for Grok.
-- durable desk handoffs: PASS

== email ratchet
........
----------------------------------------------------------------------
Ran 8 tests in 1.858s

OK
-- email ratchet: PASS

== no media
-- no media: PASS

== status board in sync
37 status files and BOARD.json are in order
-- status board in sync: PASS

== ElevenLabs guard tests
...........
----------------------------------------------------------------------
Ran 11 tests in 0.094s

OK
-- ElevenLabs guard tests: PASS

== vo_check word tests
..........
----------------------------------------------------------------------
Ran 10 tests in 0.028s

OK
-- vo_check word tests: PASS

== atempo check tests
.........
----------------------------------------------------------------------
Ran 9 tests in 0.000s

OK
-- atempo check tests: PASS

== voice speed (atempo <= 1.06)
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/SHORT_s07_semmelweis_hands_v01.json: atempo (1.07)  [built, never uploaded: rebuild at <=1.06 before any upload]
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/SHORT_s09_lister_antiseptic_v01.json: atempo (1.1)  [built, never uploaded: rebuild at <=1.06 before any upload]
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/SHORT_s11_curved_flask_v01.json: atempo (1.12)  [superseded by v07 (-3L6HzJ_d_4, public 27 Oct)]
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/SHORT_s11_curved_flask_v02.json: atempo (1.12)  [was 1-BZaFIMwYU, now private and unscheduled; v07 aired instead]
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/_build_short_s07_semmelweis_hands_v01.py: line 146 ATEMPO = 1.07 (1.07)  [built, never uploaded: rebuild at <=1.06 before any upload]
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/_build_short_s09_lister_antiseptic_v01.py: line 142 ATEMPO = 1.10 (1.1)  [built, never uploaded: rebuild at <=1.06 before any upload]
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/_build_short_s11_curved_flask_v01.py: line 109 ATEMPO = 1.12 (1.12)  [superseded by v07 (-3L6HzJ_d_4, public 27 Oct)]
KNOWN  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/_build_short_s11_curved_flask_v02.py: line 109 ATEMPO = 1.12 (1.12)  [was 1-BZaFIMwYU, now private and unscheduled; v07 aired instead]
KNOWN  02_Video-Projects/002_How-Did-We-Discover-The-Periodic-Table/10_Shorts/_build_backcat_four_elements_v02.py: line 47 OPEN_RATE = 1.40 (1.4)  [SCHEDULED: v03 inherits this 1.40x open and is qW2OsD4mujc, airs Tue 3 Nov 11:30 London]
KNOWN  02_Video-Projects/002_How-Did-We-Discover-The-Periodic-Table/10_Shorts/_build_backcat_four_elements_v03.py: line 163 "open_atempo" = 1.4 (1.4)  [SCHEDULED: qW2OsD4mujc, airs Tue 3 Nov 11:30 London]
KNOWN  02_Video-Projects/002_How-Did-We-Discover-The-Periodic-Table/10_Shorts/hos_002_backcat_four_elements_v02_meta.json: open_atempo (1.4)  [SCHEDULED: v03 inherits this 1.40x open and is qW2OsD4mujc, airs Tue 3 Nov 11:30 London]
KNOWN  02_Video-Projects/002_How-Did-We-Discover-The-Periodic-Table/10_Shorts/hos_002_backcat_four_elements_v03_meta.json: open_atempo (1.4)  [SCHEDULED: qW2OsD4mujc, airs Tue 3 Nov 11:30 London]
KNOWN  02_Video-Projects/005_How-Harvey-Proved-Blood-Circulates/10_Shorts/SHORT_s08_capillaries_v01.json: atempo (1.11)  [built, never uploaded: rebuild at <=1.06 before any upload]
KNOWN  02_Video-Projects/005_How-Harvey-Proved-Blood-Circulates/10_Shorts/_build_short_s08_capillaries_v01.py: line 60 ATEMPO = 1.11 (1.11)  [built, never uploaded: rebuild at <=1.06 before any upload]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/SHORT_s04_smallpox_test_v01.json: atempo (1.08)  [was -I_GHK-GcFs, now private and unscheduled; J1219 swapped the 13 Nov slot to v04 (1.05) as cLKDiYP55J8 on 29 Oct]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/SHORT_s04_smallpox_test_v02.json: atempo (1.08)  [superseded local cut, never uploaded]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/SHORT_s05_vacca_jesty_v01.json: atempo (1.07)  [superseded by v02 before upload]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/SHORT_s05_vacca_jesty_v02.json: atempo (1.07)  [was 4WUs0beKn0A, now private and unscheduled; J1222 swapped the 17 Nov slot to v05 (1.03) as xgx2lYHhYZM on 30 Oct]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/SHORT_s05_vacca_jesty_v03.json: atempo (1.07)  [superseded local cut, never uploaded]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/_build_short_s04_smallpox_test_v01.py: line 76 ATEMPO = 1.08 (1.08)  [was -I_GHK-GcFs, now private and unscheduled; J1219 swapped the 13 Nov slot to v04 (1.05) as cLKDiYP55J8 on 29 Oct]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/_build_short_s04_smallpox_test_v02.py: line 73 ATEMPO = 1.08 (1.08)  [superseded local cut, never uploaded]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/_build_short_s05_vacca_jesty_v01.py: line 79 ATEMPO = 1.07 (1.07)  [built v02 (was 4WUs0beKn0A); J1222 swapped the 17 Nov slot to v05 (1.03) as xgx2lYHhYZM on 30 Oct]
KNOWN  02_Video-Projects/007_The-First-Vaccine/10_Shorts/_build_short_s05_vacca_jesty_v03.py: line 79 ATEMPO = 1.07 (1.07)  [superseded local cut, never uploaded]
atempo check PASS: no new build above 1.06 (23 known file(s) listed above).
-- voice speed (atempo <= 1.06): PASS

== contract tests
(!) Your Vite config uses features that are unsupported by `configLoader: 'native'`, which is planned to become the default in a future major version of Vite:
  - ESM syntax in a file loaded as CommonJS (vitest.config.ts:1:1). Use a `.mjs` extension or set `"type": "module"` in the closest package.json
Set `VITE_CONFIG_NATIVE_IGNORE_WARNING=true` to suppress this warning.

 RUN  v4.1.12 /Volumes/MiniWork/scratch/J4675-hos/07_Content-Ops


 Test Files  1 passed (1)
      Tests  31 passed (31)
   Start at  23:35:18
   Duration  542ms (transform 34ms, setup 0ms, import 467ms, tests 13ms, environment 0ms)

-- contract tests: PASS

== package-lint
SKIP  02_Video-Projects/001_How-Did-We-Discover-Germs/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
SKIP  02_Video-Projects/001_How-Did-We-Discover-Germs/10_Shorts/SHORTS_RELEASE.json  (all Shorts already aired)
SKIP  02_Video-Projects/002_How-Did-We-Discover-The-Periodic-Table/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
SKIP  02_Video-Projects/004_Whats-Really-Inside-An-Atom/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
SKIP  02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/SHORTS_RELEASE.json  (all Shorts already aired)
SKIP  02_Video-Projects/005_How-Harvey-Proved-Blood-Circulates/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
SKIP  02_Video-Projects/005_How-Harvey-Proved-Blood-Circulates/10_Shorts/SHORTS_RELEASE.json  (all Shorts already aired)
SKIP  02_Video-Projects/006_Trees-Are-Made-Of-Air/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
SKIP  02_Video-Projects/007_The-First-Vaccine/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
SKIP  02_Video-Projects/007_The-First-Vaccine/10_Shorts/SHORTS_RELEASE.json  (all Shorts already aired)
SKIP  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
PASS  02_Video-Projects/008_Lightning-Franklin/10_Shorts/SHORTS_RELEASE.json
SKIP  02_Video-Projects/009_The-Falling-Moon-Gravity/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
PASS  02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/SHORTS_RELEASE.json
PASS  02_Video-Projects/010_Alvarez-Clay-Line-Dinosaurs/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [title.length] T&C title: "How a 1-Centimetre Line of Clay Solved What Killed the Dinosaurs" is 64 chars (aim ≤ 60)
   warn  [captions] no captionsFile (captions from the script)
PASS  02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [captions] no captionsFile (captions from the script)
PASS  02_Video-Projects/013_Darwin-Wallace-Evolution/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [captions] no captionsFile (captions from the script)
PASS  02_Video-Projects/099_Six-Experiments-Compilation/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [captions] no captionsFile (captions from the script)
PASS  02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [captions] no captionsFile (captions from the script)
PASS  02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [captions] no captionsFile (captions from the script)
PASS  02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [captions] no captionsFile (captions from the script)
-- package-lint: PASS

== review:script lightning_script_master_v01.md
# lightning_script_master_v01.md

**Decision:** PASS · **Score:** 92.1 / 100

| Dimension | Score |
|---|---:|
| hook | 9.5 |
| curiosity | 8.3 |
| storytelling | 7.5 |
| scientificAccuracy | 10 |
| emotion | 9.6 |
| escalation | 10 |
| retentionPotential | 9 |
| searchPotential | 9.1 |
| visualOpportunities | 9.5 |
| narrationFlow | 9.6 |

Words: 1366 · Est. min: 9.1 · Chapters: 4

## Cold open excerpt

> In the summer of seventeen fifty-two, a grown man walked out into a thunderstorm and flew a kite into the clouds, on purpose. Why would anyone do that? And why does almost every tall building you have ever seen still carry the answer on its roof? By the end of this film, you'll k

## Findings

- **[info] overall:** Structure gates 8/8 — applied +1.05 completeness boost to supporting dimensions.
- **[info] overall:** PASS 92.1/100 — proceed to VO after production checklist.

Pass threshold: 90
-- review:script lightning_script_master_v01.md: PASS

== gate:episode
# Episode gate — 008_Lightning-Franklin

**Decision:** PASS — VO / Gemini Veo allowed

| Check | Status | Detail |
|---|---|---|
| project_dir | OK | Project: /Volumes/MiniWork/scratch/J4675-hos/02_Video-Projects/008_Lightning-Franklin |
| prebuild_vidiq | OK | Pre-build vidIQ audit present and looks signed off. |
| script_file | OK | Script: 01_Script/lightning_script_master_v01.md |
| script_review | OK | Script reviewer PASS 92.1/90 (need ≥90). |
| explorer_acts | OK | [EXPLORER ACTS] beats 2 (need ≥1). |
| visual_must | OK | [VISUAL MUST] count 24 (need ≥4). |
| teach | OK | [TEACH] count 5 (need ≥4). |
| chapters | OK | [CHAPTER CARD] count 4 (aim 4–6 film acts). |
| production_checklist | OK | Checklist present: 11_Upload-Package/PRODUCTION_CHECKLIST_V2.md |

Script score: **92.1/100** · PASS

Cold open: In the summer of seventeen fifty-two, a grown man walked out into a thunderstorm and flew a kite into the clouds, on purpose. Why would anyone do that? And why does almost every tall building you have…

-- gate:episode: PASS

ALL CHECKS PASS

```