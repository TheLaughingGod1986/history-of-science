# HOS 011 replacement Part 01: draft notes (J5672)

Claude Code covering (claudecode, script worker), 12 December 2026. This is a **DRAFT**: no script lock, no VO, no spend, no picture generation. The brief is `07_Edit-Project/J5663_opening_decision_v01/DECISION.md`. The draft is in `surgery_script_master_v03_DRAFT.md`. `surgery_script_master_v02.md`, the v01 WAV (sha256 d873f1d0…) and J2659 are unchanged. The primary title **Anesthesia: The Day Surgery Stopped Hurting** is unchanged. Next: J5674 Gemini claims check, then J5675 Chief lock.

## Checks run (tools, not listening)

| Check | v02 (locked) | v03 DRAFT |
|---|---|---|
| `npm run review:script -- --file …` | PASS 91.1 | PASS 90.3 (hook 9.5, emotion 9.6, accuracy 9.1, curiosity 7.1) |
| `npm run gate:episode -- --project … --script …` | PASS | PASS (EXPLORER ACTS 1, VISUAL MUST 27, TEACH 5, CHAPTER CARD 4) |
| Parts 02–05 spoken text | — | identical: every byte from `## PART 02:` to end of file matches v02 (Python string compare) |
| Part 01 spoken words | 237 | 164 (brief: about 130–170) |
| Marker counts (DATA / SCALE / WHO / WHEN / LABEL / FACT / TEACH) | 4/4/10/11/14/3/5 | 4/4/10/11/14/3/5 (same) |

## Timing estimate (to plan only; the real milestones are measured from the accepted VO)

Pace taken from the v01 STT word times (`02_Voiceover/stt/hos_011_vo_v01/stt_raw.json`): about 0.37 s a word plus about 0.8 s at each sentence end. This is a slightly slow model. v02's all-in average (237 words in 86.80 s) gives about **60 s** for 164 words. The model below gives about **71 s**, so the likely length is 60–71 s.

| Ends by (est. s) | Sentence | Milestone |
|---:|---|---|
| 3.9 | How did anaesthesia change surgery from a race against pain? | **title question ≤ 8 s** |
| 10.2 | Follow the gas, the country doctor, and the demonstration that made other surgeons take notice. | **promise ≤ 15 s** |
| 18.5 | Before eighteen forty-six, in Europe and America, you'd likely be awake for every second of an operation, and feel it. | stakes: awake and in pain |
| 23.0 | What would you want from your surgeon? Speed. | **stakes ≤ 25 s** (why speed mattered) |
| 32.3 | In London, students timed one famous surgeon with their pocket watches, and he could take off a leg in just a few minutes. | **concrete fact < 45 s** |
| 41.3 | Then, in October eighteen forty-six, in a Boston hospital, a dentist held a glass globe of ether to a young man's mouth. | ether demonstration |
| 45.8 | The surgeon began, and the young man felt no pain. | |
| 51.0 | It wasn't the first time anyone had used ether in an operation. | not the first use anywhere |
| 55.1 | But this time, a packed room watched it work. | |
| 60.0 | And the men behind it spent years fighting over the credit. | the credit dispute |
| 63.8 / 70.5 | Surgeons had wished … nearly fifty years earlier. | Davy bridge, **kept word for word** from v02 |

**Answer image ≤ 5 s:** the `VISUAL MUST: 0:00` shot is the glass ether globe at a young patient's mouth, with the surgeon standing ready, in the domed theatre. It has no generated writing and no visible vapour, and the apparatus follows J5667's facts. A watch or a generic theatre is not used as the answer image.

There's margin at every milestone: the question at about 4 s against 8, the promise at about 10 against 15, the stakes at about 23 against 25, and the fact at about 32 against 45. The stakes margin is the tightest. If the take runs slow, Chief can cut "and feel it" or the "Speed." beat ahead of the promise. The question and promise text don't need to change.

## Factual claim inventory: every changed sentence

Row numbers refer to `SOURCES_v01.md`. **Gemini (J5674) must recheck every row here against an exact findable quote in its new wording and context.** The old quote check doesn't carry over automatically. No new mechanism or number is added: the only numbers are 1846 (rows 7/22) and "a few minutes" (row 16, kept soft).

| # | v03 sentence | Claim(s) | Source pointer | Note for Gemini |
|---|---|---|---|---|
| C1 | How did anaesthesia change surgery from a race against pain? | Before anaesthesia, surgery was a race (speed mattered because of pain) | Rows 16, 21 | Framing question from the J5663 draft direction; it makes no factual claim beyond rows 16/21 |
| C2 | Follow the gas, the country doctor, and the demonstration that made other surgeons take notice. | Laughing gas (Davy, Part 02); a country doctor (Long, Part 02); the Boston demonstration that other surgeons noticed (Liston tried it by 21 Dec 1846) | Rows 1/23, 3, 7, 14; Part 03 "news was crossing the Atlantic" | Promise text taken word for word from J5663. Check that "made other surgeons take notice" is supported (Liston, 21 Dec 1846; Russell Museum: news spread) |
| C3 | Before eighteen forty-six, in Europe and America, you'd likely be awake for every second of an operation, and feel it. | Most operations before 1846 were on conscious patients, who had only alcohol/opium and restraint | Row 21 (Science Museum); row 22 (Europe/America scope; Hanaoka 1804 in Japan) | "you'd likely" hedges this as the norm and allows for Long's 1842 cases (row 3). Check the scope wording, and that "feel it" fits "dull the pain" (not "no relief at all") |
| C4 | What would you want from your surgeon? Speed. | Speed was the kindest thing a surgeon could offer | Row 16 (Russell Museum: "Surgeons … prided themselves on the speed … Ninety seconds was considered a good time.") | Same idea as v02's "Not a gentle touch. Speed.", which was checked |
| C5 | In London, students timed one famous surgeon with their pocket watches, and he could take off a leg in just a few minutes. | Liston (London) was famous for speed; students timed him with pocket watches; he could amputate a leg in a few minutes | Rows 14, 16 | Reworded from v02 lines 9–10 (same claims). Row 16's pocket-watch line is a paraphrase, not a quote: **find an exact quote for students timing Liston**, or Chief softens the line. Don't use "28 seconds" |
| C6 | Then, in October eighteen forty-six, in a Boston hospital, a dentist held a glass globe of ether to a young man's mouth. | 16 Oct 1846, MGH Boston; Morton (a dentist) gave ether through a glass inhaler to Gilbert Abbott, a young printer | Row 7 (Bigelow 1846; Russell Museum); Part 03 v02 line "carrying a glass globe" | v02 said "face"; v03 says "mouth" to match Part 03. **The glass-globe inhaler has no quote row**: please add one (Morton's inhaler: glass globe, mouthpiece). J5667 owns the apparatus look |
| C7 | The surgeon began, and the young man felt no pain. | Warren operated; Abbott reported no pain | Row 7 ("he had felt a scratching sensation, but no pain") | v02's "felt nothing at all" is replaced by "felt no pain", which matches the quote more closely |
| C8 | It wasn't the first time anyone had used ether in an operation. | Ether was used surgically before 16 Oct 1846 (Long, 30 Mar 1842) | Row 3 (Long 1849, pp. 707–708) | This is the brief's "distinction from earlier uses". It doesn't say who was first |
| C9 | But this time, a packed room watched it work. | The demonstration was public, before a full theatre | Row 7, row 8 (Rice 1859: Warren "turned to the audience"); v02 TEACH "in front of a full room" | "packed" also appears in v02 Part 03. **Find a quote for a full or crowded audience** (Bigelow 1846 or MGH), or Chief softens it to "a room full of doctors" |
| C10 | And the men behind it spent years fighting over the credit. | The priority dispute (Morton, Jackson, Wells, Long) lasted years | Rows 12, 32 ("bitter legal dispute and pamphleteering war that lasted 20 years") | Long wasn't "behind" the Boston demonstration but was one of the claimants. Check that "the men behind it" reads fairly (the discovery, not just the Boston day) |
| C11–C12 | Surgeons had wished for something better for centuries. And the strange thing is, the answer had already been written down, nearly fifty years earlier. | Davy's 1800 suggestion, 46 years before 1846; a long wish for pain relief | Rows 1, 23; quote check note "nearly fifty years" (1800→1846) | Kept word for word, as the brief says. **Recheck in context**: the sentence before it now ends at the credit fight, and "earlier" counts back from 1846 |

## Teaching and visual markers (Part 01)

- **Answer image** at 0:00: ether globe, patient and surgeon (see above). No label before 0:05.
- 0:05 promise shot: three objects, gas balloon, country doctor's bag, ether globe. The label A GAS · A BAG · A GLOBE is kept as the callback to the film's closing line, which is unchanged. J5662's P1:07a graphic is to be rebuilt or omitted at the new time after VO, as the decision says.
- 0:12 the empty strapped chair with a brandy glass (LABEL AWAKE FOR ALL OF IT). This is v02's 1:05 shot moved here, with the strong-drink detail now in the picture.
- 0:23 Liston's theatre (WHEN London, 1840s · WHO Robert Liston) and 0:28 pocket watches (DATA stopwatch short of three minutes · SCALE boiling an egg · LABEL THE FASTEST KNIFE). These are v02's 0:00/0:10 shots moved later.
- **TEACH** is the v02 line kept unchanged: "Before 1846, most operations were done on patients who were wide awake. Speed was the kindest thing a surgeon could offer."
- 0:32 the Boston domed theatre wide (WHEN Boston, 16 October 1846 · LABEL ETHER); 0:55 three shadowed portraits (WHO WAS FIRST?); 1:03 quill bridge to the Part 02 card.
- **Removed:** v02's Part 01 `EXPLORER ACTS` beat. The new Part 01 ends at about 1:00–1:11, and the rule keeps the Explorer out of the first minute. The Part 03 Explorer beat stays, and `gate:episode` still passes.
- The visual times are estimates. The real row boundaries wait for accepted VO word timings (J5678).

## Old / new diff (spoken text, Part 01 only)

**Removed from v02 Part 01:**
- "Before eighteen forty-six, the best surgeon in the world was simply the fastest one. Why? Because the patient was awake for every second of it, and in Europe and America, nobody knew how to stop the pain." (Replaced by C3–C4. "nobody knew" clashed with Long's 1842 use, which the new promise names.)
- "In London, one surgeon was famous for his speed. His students timed him with their pocket watches, and he could take off a leg in just a few minutes." (Merged into C5.)
- "Then, in one week in the autumn of eighteen forty-six, all of that changed. In Boston, a dentist held a glass globe to a young man's face, and the young man felt nothing at all." (Replaced by C6–C7. "one week" and "all of that changed" are dropped so the line doesn't claim pain ended everywhere at once.)
- "So how do you put a person safely to sleep, and bring them back again? Who worked it out first? And why did the men who found it spend the rest of their lives arguing about it?" (Removed. It was the late question, it wandered into modern safe anaesthesia, and the J5663 decision rules it out.)
- "By the end of this film, you'll know how a party trick, a country doctor and a room full of doubters turned surgery from a race into something you could sleep through." (Replaced by the C2 promise at about 10 s.)
- "Picture yourself in eighteen forty, about to have an operation. There's no injection, no mask, no sleep. Just a strong drink, perhaps, and a few people to hold you still. What would you want most from your surgeon? Not a gentle touch. Speed." (Condensed into C3–C4. The strong drink and restraint are now in the 0:12 picture.)

**Kept word for word:** "Surgeons had wished for something better for centuries. And the strange thing is, the answer had already been written down, nearly fifty years earlier."

**Added:** C1, C2 (J5663 draft direction, unchanged), C3–C10.

## For Chief (J5675), not decided here

1. The J5674 Gemini findings, especially the quote gaps above: C5 (students timing Liston), C6 (the glass-globe inhaler) and C9 (the packed room).
2. The likely length is 60–71 s. If the take runs long, cut "and feel it", or shorten C10 to "Then came years of fighting over the credit." Don't touch the question or the promise.
3. The VO budget, as the decision says: one opening take plus at most one corrective take.
