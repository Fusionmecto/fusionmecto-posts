# Learnings from performance (updated weekly)

## Week of Dec 21–27, 2026 (review run Dec 27)
Data: Buffer metrics snapshot of Dec 27, 10:04 UTC. Raw numbers: reviews/2026-12-27-metrics.json.
28 reels sent (#45–#72); 26 have metrics. #71 and #72 (Dec 27 18:00/21:00) were sent after the snapshot. #69 was 7.5 h old and #70 2.5 h old, so the "mature" groups below use the 24 reels #45–#68.
Dec 21–22 overlaps the last review (now with more mature numbers). Buffer gives no follows data. One Instagram story posted directly on Dec 25 (reach 9) is not counted.

**Key numbers**
- Total reach 11,831, views 13,837 (26 reels). Average reach **455** per reel (mature: 483; last review 699), median **211** (mature 276; last review 643). Average watch 6.3 s (35% of the reel).
- Likes 92, comments **0**, shares 12, saves 55 (2.1 per reel; last review 3.0).
- **Reach fell in the second half of the week:** Dec 21–23 reels averaged 618 (median 459), Dec 24–26 reels averaged 348 (median 211). Christmas and younger reels explain part of this, not all of it.
- Still hit or miss: 5 reels reached 900+, the other 21 stayed at 105–800. Watch time drives reach (correlation 0.64): the 8 reels with 6.9 s+ average watch averaged 874 reach; all 7 reels under 5.5 s stayed at 186 or less.
- Top reach: "Servo moves, Arduino resets. Why?" #49 1,339 (7 saves) · "One target point: why two answers?" #48 1,335 (explainer, 10.2 s watch, 16 likes) · "Cut a spring in half: softer or stiffer?" #47 1,171.
  New this week: "Why does AI miss the far-away car?" #61 1,152 · "Two AIs, same score" #45 1,129.
- Most saves: "Why does your arm shake when it stops?" #57 8 (but only 393 reach) · #49 7 · #45 and #62 (MOSFET hot on ESP32) 6.
- **Short vs explainer** (mature reels):

| Style | Reels | Avg reach | Median reach | 900+ reels | Avg watch | Watch share | Saves per reel | Saves per 1,000 reach | Shares per reel |
|---|---|---|---|---|---|---|---|---|---|
| Short | 15 | 560 | 329 | 4 | 6.1 s | 42% | 2.3 | 4.2 | 0.67 |
| Explainer | 9 | 355 | 163 | 1 | 6.9 s | 24% | 2.2 | 6.3 | 0.22 |

  Short wins reach for the 3rd review in a row. **Saves are a tie** (2.3 vs 2.2 per reel), and since the 3 + 1 mix started (Dec 24) the Robotics explainers have more saves per reel (3.3 vs 2.0) but much less reach (234 vs 386).
  Short did not win reach AND saves this week, so the mix stays **3 short + 1 explainer**.
  Robotics explainers are no longer automatic hits: #48 1,335, then 166, 393, 146, 163 (and #70 114 after 2.5 h). People leave after ~6–7 s, so they see only 18–27% of a 28 s explainer.
- Pillars (6 mature reels each), average reach / median / saves per reel: **Electronics 592 / 538 / 4.2** (7.0 saves per 1,000 reach, best on all three) · AI 465 / 144 / 1.5 · Mechanical 454 / 252 / 0.8 · Robotics 422 / 248 / 2.7.
- **Robot-arm topics are worn out:** after #48 the next 4 arm reels reached 146–393 (droop, shake, can't reach base, jerk at full stretch).
- **"Double / halve X: 2× or N×?" scaling hooks failed in Mechanical:** shaft 317, rod 119, flywheel 122 (7.5 h). The spring hook worked (1,171) because the object was everyday and the result surprising; the tipping box reached 800.
- AI: real-world camera/data mistakes hit (far-away car 1,152, two AIs same score 1,129). Chatbot memory 105, 3 boxes on a face 155, feature scaling 132.
- Hook style: what goes wrong 464 avg / 2.8 saves (16 reels, best saves) · why (design) 613 (4) · A-or-B guess 536 but median 317 (3; only the spring hit). Too few reels to rank beyond that.
- Formats: Live experiment best median (393) · What happens if…? 563 avg (2 hits) · Side by side lowest reach (354, median 163, 0 shares) but most saves per 1,000 reach (7.3).
- Slots: **08:00 842 avg, median 964, 3 of 6 hits** · 18:00 457 · 21:00 368 · **13:00 266, 0 hits**. 13:00 was also the lowest slot last review (481). 08:00 is best for the 2nd review in a row.
- Comments: **0 on all 26 reels.** "What broke in your last project?" ran all week and failed.

**Rules for next week**
1. **Keep 3 short + 1 explainer (Robotics = explainer), but no robot-arm topics next week.** Use the non-arm Robotics backlog: line follower overshoot (no PID), same PWM but it drives in a curve, braking distance, wheel encoders, drone yaw.
   Explainers must show the failure in second 0–1 and the answer by second 3, and aim for 20–24 s, not 28 s.
2. **Hold the first 7 seconds.** Every reel: the failure is already happening in frame 1, the key number by second 3, a second surprise at second 5–6. Reels under 5.5 s watch never passed 186 reach.
3. **Electronics is the best pillar: keep "your Arduino/ESP32 part fails + fix values you can copy"**, power problems first (servo reset 1,339, 12 V regulator 737, MOSFET 6 saves). New follow-ups are at the top of the Electronics backlog in PLAN.md.
4. **Mechanical: no more "double/halve X: 2× or N×?" formula hooks.** Show an everyday object doing something surprising or failing (spring cut 1,171, tall box tips 800), and end with one rule of thumb people can save (Mechanical has the fewest saves: 0.8 per reel).
5. **AI: real cameras and sensors getting it wrong on a road or factory scene** (far-away car 1,152). Avoid chatbot/LLM internals and pure data-prep topics (105–155).
6. **Comments: drop the open project question.** Ask one one-word guess in the first seconds and in the caption, before the answer is shown ("Comment 1, 2 or 3 before it's revealed"), and repeat it as the last line on screen.

## Week of Dec 16–22, 2026 (review run Dec 22)
Data: Buffer metrics snapshot of Dec 22, 07:30 UTC. Raw numbers: reviews/2026-12-22-metrics.json.
27 reels sent (#25–#51); 25 have metrics. #50 and #51 (Dec 22 13:00/18:00) were sent after the snapshot, #52 was not sent yet.
Dec 21 reels were 16–29 h old and #49 only 5 h old, so they can still grow. Dec 17–20 overlaps last review (now with more mature numbers). Buffer gives no follows data.

**Key numbers**
- Total reach 17,473, views 20,718. Average reach **699** per reel (last review 622), median **643** (492). Average watch 7.1 s (39% of the reel).
- Likes 139, comments **0**, shares 11, saves 76 (3.0 per reel).
- Still hit or miss: 11 of 25 reached 900+ (average 1,195, 8.7 s watch); the other 14 averaged 309 (5.8 s). Watch time and reach: correlation 0.69.
- Top reach: "Why do robot arms miss the target?" #41 1,456 · "Servo moves, Arduino resets. Why?" #49 1,260 (in 5 h, 7 saves) ·
  "One target point: why two answers?" #48 1,232 (explainer, 10.1 s watch). Best watch again "You pressed once. Why did it count four?" #43: 13.5 s on 14.2 s.
- Most saves: "Why did your multimeter fuse blow?" #33 13 · "Why do factory arms have 6 joints?" #32 8 · #49 7.
- **Short vs explainer** (Dec 17–22, both styles every day):

| Style | Reels | Avg reach | Median reach | 900+ reels | Avg watch | Watch share | Saves per reel | Saves per 1,000 reach | Shares per reel |
|---|---|---|---|---|---|---|---|---|---|
| Short | 11 | 883 | 1,129 | 7 | 7.5 s | 53% | 3.4 | 3.8 | 0.45 |
| Explainer | 10 | 572 | 484 | 3 | 7.3 s | 25% | 2.7 | 4.7 | 0.6 |

  New reels only (Dec 21–22): short 1,187 reach / 5.0 saves (3 reels) vs explainer 901 / 3.5 (2). **Short wins reach and saves per reel for the 2nd review in a row → PLAN.md changed to 3 short + 1 explainer.**
  By pillar, explainers only work in Robotics: 3 of 3 hits (1,090–1,232, 5.7 saves each). Electronics explainers 136–570, AI 99–397, Mechanical 128–746.
  So from Dec 24 the daily explainer is the Robotics reel; the other 3 pillars are shorts.
- Pillars, average reach / saves per reel: Robotics 1,086 / 3.7 · Electronics 720 / 4.6 (most saves per 1,000 reach: 6.3) · AI 557 / 2.5 · Mechanical 429 / 1.2 (median 203).
- Hook style: "why (design)" 1,023 (3 reels) · what goes wrong 802, 7.9 s watch (10) · yes/no belief check **474, median 278, 5.6 s, 1 share (11)**. Yes/no was the weakest for the 2nd week.
  Exceptions: yes/no hooks still hit when the answer is a shock (#35 stepper 1,229, #39 one neuron 1,115). The one A-or-B guess hook ("Cut a spring in half: softer or stiffer?") reached 1,171.
- Formats: Myth vs fact 126–136 (2 reels, 0 hits, lowest 2 weeks running) · Inside view 128, 127, 746 (0 hits). Side by side has the most saves (6.0 per reel). Build it step by step 906 avg (all 3 Robotics/AI explainers).
- Slots: 18:00 1,013 (5 of 6 hits) · 08:00 724 · 21:00 573 · 13:00 481. But every 18:00 reel was a short and every 13:00/21:00 reel from Dec 17 an explainer, so this is mostly the style effect. Keep the slots.
- Comments: 0 on all 25 reels. The open "What broke in your last project?" question only started Dec 22 (1 reel with metrics), so it is not judged yet.

**Rules for next week**
1. **3 short + 1 explainer a day: the Robotics reel is the explainer** (PLAN.md "Reel styles"). Robotics explainers: "why is it built like this" or "why does the arm fail" + Build it step by step or Live experiment.
2. **No plain yes/no hooks.** Use "Why does your <real part> do the wrong thing?" (default) or an A-or-B guess ("softer or stiffer?").
   A yes/no hook is allowed only when the true answer shocks most students (like "Does a stepper know where it is? No.").
3. **Drop Myth vs fact and Inside view (X-ray)** for all pillars next week. Prefer Side by side (most saves), What happens if…?, Slow motion and Live experiment.
4. **Mechanical: one everyday object, change one thing, show the surprising result** (cut a spring → 2× stiffer: 1,171; pull stroke weaker: 746).
   No engine internals (piston, cam, four-stroke: 127–278).
5. **Electronics and AI: the lab mistake + the fix as numbers students can copy** (servo reset 1,260, multimeter fuse 13 saves, "two AIs, same score" 1,129).
   Avoid textbook-concept hooks for AI (precision/recall 123, k-means 99).
6. **Comments: keep the open project question one more week** ("What broke in your last project?") and judge it in the next review.

## Week of Dec 14–20, 2026 (review run Dec 20)
Data: Buffer metrics snapshot of Dec 20, 17:02 UTC. Raw numbers: reviews/2026-12-20-metrics.json.
28 reels (#17–#44), all posted and all with metrics. The 4 reels of Dec 20 were only 1.5–14.5 h old, so they may still grow.
Buffer gives no follows data. Groups below are small (2–13 reels), so treat them as hints unless marked clear.

**Key numbers**
- Total reach 17,407, views 20,856. Average reach **622** per reel, median **492** (last week's review: 345 / 151). Average watch 6.8 s (41% of the reel).
- Likes 165, comments **1**, shares 13, saves **86** (3.1 per reel, last week 1.0).
- Reels either take off or stall: 11 of 28 reached 900+ (average 1,160), the other 17 averaged 273. Hits held 8.1 s, the others 5.9 s.
- Top reach: "Why do robot arms miss the target?" #41 1,448 (in 14.5 h, 9.4 s watch) · "Does a stepper motor know where it is?" #35 1,229 ·
  "Why does a relay need a diode?" #24 1,218 (also most saves: 17, shares: 5, likes: 25).
- Best watch: "You pressed once. Why did it count four?" #43: 14.0 s on a 14.2 s reel, 924 reach in 4.5 h.
- **Short vs explainer** (only Dec 17–20, 8 reels each, the fair comparison):

| Style | Avg reach | Median reach | 900+ reels | Avg watch | Watch share | Saves per reel | Saves per 1,000 reach | Shares per reel |
|---|---|---|---|---|---|---|---|---|
| Short | 736 | 783 | 4 of 8 | 7.6 s | 54% | 2.6 | 3.6 | 0.4 |
| Explainer | 404 | 165 | 2 of 8 | 6.7 s | 23% | 1.9 | 4.6 | 0.4 |

  Short wins week 1 on reach and on saves per reel. Viewers stay about 7 s in both styles, so most leave an explainer before step 2.
  Both explainer hits were Robotics (#32 1,090 and #38 1,176 reach, 13 of the 15 explainer saves). The other 6 reached 98–277.
  Style is tied to slot (short 08:00/18:00, explainer 13:00/21:00), so part of the gap could be the slot.
- Pillars (7 reels each), average reach / saves per reel: Robotics 949 / 3.4 · Electronics 765 / 6.4 · AI 504 / 1.9 · Mechanical 268 / 0.6.
- Electronics: all 5 shorts reached 642–1,218. The 2 explainers reached 136 and 146.
- Mechanical: best was 526 (railway gaps), none reached 900. But #15 from last week, "Belt or chain: which one slips?", has now reached 1,175, so the pillar can work.
- Hook style: what goes wrong 673 reach, 7.4 s watch, 7 shares (13 reels) · yes/no belief check 514, 5.8 s, 1 share (12) · "why does X need Y" 831 (3 reels, too few to judge).
- Formats: Live experiment had 4 of 5 reels above 900. Inside view 127–184 (3 reels, all Mechanical) and Myth vs fact 126–136 (2 reels) were lowest.
- Slots: average reach 18:00 741 · 08:00 626 · 21:00 563 · 13:00 556. On Dec 14–16 (all short) 18:00 was the lowest, so no real slot pattern. Keep the schedule.

**Rules for next week**
1. **Keep 2 short + 2 explainer and the pillar rotation.** Short has won one week only. If it wins reach and saves again, the next review moves to 3 + 1.
2. **Explainers must open like a short.** Show the failure in second 0–1 and the answer by second 3, then do the numbered steps.
   Step 2 (the mechanism moving) must be on screen by second 6, because the average viewer is gone at about second 7.
3. **Default hook = "Why does your <real part> do the wrong thing?"** (robot arm misses, button counts four, fuse blows).
   Use at most 1 plain yes/no hook a day, and only when the answer is a real surprise.
4. **Electronics: one real part, one lab mistake, one fix.** These get the most saves (6.4 per reel). Put the fix on screen as a value students can copy.
5. **Mechanical: show two options and which one fails**, or a visible failure (belt vs chain, railway gaps).
   No Inside view for Mechanical next week: prefer Live experiment, Side by side or What happens if…?
6. **Comments: the one-tap question gave 1 comment in 28 reels.** Ask for the viewer's own experience or project problem instead
   ("What broke in your last project?"), and keep it to one short question.

## Week of Dec 7–13, 2026 (review run Dec 13)
Data: Buffer metrics snapshot of Dec 13, 07:27 UTC. Raw numbers: reviews/2026-12-13-metrics.json.
16 reels have metrics (13 series reels #1–#13 + 3 older reels); the 3 reels sent later on Dec 13 have none yet.
Reels posted Dec 12 evening were only 16–19 h old, so their numbers may still grow. Buffer gives no follows data.

**Key numbers**
- 16 reels: total reach 5,523, views 6,593. Average reach 345 per reel, but the median is only 151 (two big hits pull the average up). Average watch time 6.6 s.
- 9 carousels/images posted Dec 7–9 reached 9 people **in total**. No carousels was the right call.
- Top reels by reach: "Is 99% accuracy really good?" 1,476 (in under 5 h, 7 saves, 2 shares) ·
  "Why does a fast robot still crash?" 1,343 (9.0 s watch) · "How does an AI actually learn?" 396.
- Weakest: Mechanical. 3 series reels averaged 137 reach, 0 likes, under 5 s watch on two of them.
- Comments: **0 on all 16 reels.** Likes 29, shares 7, saves 16 in total.
- Hook style (series reels): myth 1,476 (1 reel) · question 535 (3) · how it works 249 (6) · surprising number 128 (3).
- Pillar averages: Robotics 586 · AI 570 · Electronics 169 · Mechanical 137. Without the 2 hits: AI 268, Robotics 208, Electronics 169, Mechanical 137.
- Watch time and reach go together (correlation 0.76): the 2 hits held 7–9 s; reels under 5 s stayed at 113–145 reach.
- Posting slot: no clear pattern once the 2 hits are removed (all slots 173–275 average reach, 2–3 reels each). Keep the schedule.

**Rules for next week**
1. **Hook = break a belief.** Both hits challenged something people assume ("99% must be good", "a fast robot should dodge better").
   Write at least 2 of the 4 daily hooks as "you'd think X, but…" or "what goes wrong when…?" questions.
2. **No number-first hooks.** "Lift 100 kg with only 20 kg?" style hooks averaged 128 reach (3 of 3 below 160). Put the big
   number in second 2–3 as the answer, not in the hook.
3. **Mechanical: use the failure angle.** Show what breaks, slips, overheats or goes wrong, not "mechanical advantage" sums.
4. **Hold the viewer past 6 s.** Show the problem in second 0–1, the answer by second 3, then a twist or second number at about
   second 8 so people keep watching (reels under 5 s average watch did not spread).
5. **Comment question = one-tap choice.** Calculation homework questions got 0 comments in 16 reels. End with an
   A-or-B question ("Belt or chain? Comment B or C") or "Comment YES if you thought …".
6. Keep 4 reels/day and the slot rotation; AI and Robotics topics have the best reach, so do their myth angles first (added to the top of their PLAN.md backlogs).

## Week of Dec 6–9, 2026
- Reels reached 112–312 people each; carousels reached 0–2. → Switched to 4 reels/day, no carousels.
- Best reel: "Why don't birds get shocked on 11,000 V lines?" (312 reach, ~9.7 s average watch). A surprising
  everyday question + a big real number works.
- Average watch time 6–10 s on 23–24 s reels. → Reels are now ~15 s with the answer by second 3.
