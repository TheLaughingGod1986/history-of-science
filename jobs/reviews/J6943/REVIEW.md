# J6943 — HOS 011 P5:02b take 2 start still: non-maker check

Reviewer: claudecode (non-maker; maker = gemini, J6855). Image input only (full-size PNGs + 1:1 / 3x crops). No audio or motion claimed. GBP 0.

## Checks
- `shasum -a 256 -c SHA256SUMS` in `J6855_start_stills_v01/`: all 40 entries OK.
- `P5_02b_start_t2.png` sha256 a0ea3e716af9…3d50, 1376x768 — matches brief and receipt.
- Receipt `P5_02b_t2.receipt.json`: Nano Banana 2.1, 16:9, x1, High, 0 credits debited, balance 8965 -> 8965, status OK. Prompt has no person names (searched for the historical surnames; none). Refs = P4:09b v02 (031b750154e5, hash re-checked on NAS) and P5:02a t2 (a123d7ffa261).

## Ruling: P5:02b = FIX (neither take KEEP)
The J6907 fault is **not fixed** in take 2. The reference mouthpiece (P4:09b v02) is a fat walnut hourglass spool: wide rounded front lobe, deep pinched waist, rounded back bulb with the tube entering its centre. Take 2's assistant holds a straight-sided **flared funnel / trumpet bell** (flat wide rim tapering to a narrow stem under his fingers) — no waist, no back bulb. It is, if anything, more trumpet-like than take 1, which is the exact shape the fix prompt said to avoid.

Everything else in take 2 is clean: same patient, surgeon and assistant as P5:02a t2; faces and hands fine; one continuous black tube from the brass side fitting to the mouthpiece; no readable text, no smoke or vapour, no gore, period dress correct.

Take 1 (fb049403b644) is still the FIX from J6907: a vase/cup with a hollow flared rim. It has a slight neck below the rim, so it is marginally nearer the spool than take 2, but it is still not the hourglass.

Least-bad if Chief must pick a file now: **take 1** over take 2. Neither is a KEEP: the mouthpiece visibly changes shape across the P5:02a -> P5:02b cut, and this film's whole point is the apparatus.

## Parked for Chief (2/2 takes used; no third take spent)
Options for the Chief to pick from:
1. Approve one more 0-credit take or a Flow edit from t2 with a tight crop of the P4:09b v02 mouthpiece as the only attached reference (likely the strongest route, because the model keeps choosing a cup when the spool only appears small in frame).
2. Accept take 1 as a continuity-break fallback.
3. Rework the P5:02b frame so the mouthpiece is out of shot or hidden by the hand.

No media in git.
