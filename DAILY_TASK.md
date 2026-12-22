# Daily posting procedure (for Claude)

Instagram account: fusionmecto (Buffer channel id 6b1515cf5ead0a865d2ec6f6, Buffer organization "My organization").
Audience: engineering students in India. Strategy and topic backlog: PLAN.md. Weekly learnings: LEARNINGS.md.
Output: **4 short practical reels a day, no carousels**, series "Engineering in 15 seconds".

Slots (Asia/Kolkata): 08:00, 13:00, 18:00, 21:00 — one reel per pillar, pillar order rotated daily (PLAN.md).

USEFULNESS RULE: every reel must leave the student with something they can use: a real number, a formula
computed live, a practical tip for labs/projects, a common mistake, or a viva/interview point.

0. TWO-DAY BUFFER: keep today AND tomorrow (India dates) fully scheduled. Use Buffer list_posts (scheduled + sent)
   for this channel to see which India dates already have their 4 reels. Make content for every missing date from
   today up to tomorrow (India time), oldest first, one day at a time (steps 1–7 per day). Never schedule more than
   10 posts in total for this channel (Buffer free limit) and never schedule a date twice.

1. Read `state.json` (`next_day`, `series_part` = the next part number, `pillar_offset`) and LEARNINGS.md.
   Pillar order today = [Electronics & Arduino, Mechanical & machines, Robotics, AI & machine learning]
   rotated left by `pillar_offset`. For each pillar take the next unused topic from its PLAN.md backlog
   (check content/ so nothing repeats) and pick a reel format that differs from that pillar's previous reel.
2. Write `content/day-NNN.json`:
   {"day": NNN, "reels": [{"slot": "08:00", "style": "short", "pillar": "...", "topic": "...", "format": "...", "part": P,
     "animation": "animations/day-NNN-1.html", "caption": "..."}, ... 4 entries ...]}
   Parts are consecutive: P = series_part, P+1, P+2, P+3.
   Captions follow PLAN.md "Captions" (keywords first, answer, a number, tip, "Follow for part #P+1",
   a question, 4–5 hashtags incl. #engineeringin15seconds and #fusionmecto).
3. Write each animation `animations/day-NNN-K.html` (K = 1..4) in the format at the top of `tools/animate.py`.
   Follow PLAN.md: short reels = moving from frame 1, answer by second 3, DURATION 11–14; explainers = DURATION 24–29 with step labels;
   one idea, live numbers. Use `animations/day-001.html` (parking sensor) as the visual quality reference
   (same colors: #04091C background, #1EB4FF accent, #F97316 second signal). Physics and numbers must be correct.
   Styles (PLAN.md "Reel styles"): from Dec 24 the Robotics reel is the explainer, the other 3 pillars are short (3 + 1 a day).
   Explainers follow the 6-step teacher structure in PLAN.md, with a label on every caption.
4. Render each: `python3 tools/animate.py animations/day-NNN-K.html --part P --style <short|explainer>` → `videos/day-NNN-K.mp4`.
   Fix any WARNING. Extract 3 frames per video with ffmpeg (around 0.5 s, 3 s and 9 s) and look at them:
   fix anything overlapping, cut off, unreadable or physically wrong, then render again.
5. Commit and push `content/`, `animations/` and `videos/` to main.
6. With Buffer `create_post` (schedulingType automatic, mode customScheduled, metadata.instagram
   {type "reel", shouldShareToFeed true, isAiGenerated true}, so Instagram shows its "AI info" label) schedule the 4 reels on the India date being posted, at the 4 slots,
   dueAt written in the Buffer account's time zone (Europe/Berlin; convert with zoneinfo), never in the past.
   Asset: {"video": {"url": "https://raw.githubusercontent.com/Fusionmecto/fusionmecto-posts/main/videos/day-NNN-K.mp4"}}.
7. Update `state.json`: next_day + 1, series_part + 4, pillar_offset = (pillar_offset + 1) % 4. Commit and push.
8. Housekeeping: delete images/ and videos/ files of days more than 14 days old (keep content/ and animations/). Commit and push.
