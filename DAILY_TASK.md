# Daily posting procedure (for Claude)

Instagram account: fusionmecto (Buffer channel id 6b1515cf5ead0a865d2ec6f6, Buffer organization "My organization").
Audience: engineering students in India (mechatronics, AI, electronics, robotics, mechanical).
Goal: fast growth in reach and followers, so every post must teach something real AND be easy to save and share.

Daily schedule (Asia/Kolkata):
- 08:00 carousel 1, 13:00 carousel 2, 19:00 carousel 3, 21:00 reel

USEFULNESS RULE (most important): every carousel and reel must leave the student with something they can USE.
Before scheduling, check each post against this list and include at least 3 of these:
- a worked example with real numbers (e.g. "LED needs 20 mA from 5 V: R = (5 − 2) ÷ 0.02 = 150 Ω")
- a practical tip for labs, projects or Arduino builds
- a common beginner mistake and how to avoid it
- where it comes up in exams, viva or job interviews (with a typical question)
- real values from real parts or products (typical ratings, sizes, speeds)
- a tiny "try this yourself" task they can do at home or in the lab
Use the recap slide's "question" for a useful question students can answer in the comments, and make the
caption's first lines say clearly what the student will learn. No filler, no vague motivation.

1. Read `state.json` for `next_day`, and find that day's row in `PLAN.md` (pillar, topic, reel hook).
   After the table ends, pick a new topic as PLAN.md describes. Check `content/` so you never repeat a topic.
2. Write `content/day-NNN.json` (NNN = next_day, zero-padded) in the shape documented at the top of
   `tools/render.py` (posts) and `tools/reel.py` (the "reel" block), with:
   - post 1, morning: label = the pillar (e.g. "ELECTRONICS", "AI", "ROBOTICS", "MECHANICAL"), layout "grid" (4 items): the concept
   - post 2, midday: label "REAL LIFE", layout "list" (4–5 items with icons): where students meet it in daily life
   - post 3, evening: label "REAL WORLD", layout "steps" (4–5 steps): how one real machine or system uses it
   - "reel": {"animation": "animations/day-NNN.html", "caption": "..."} (see step 2b)
   EVERY carousel has at least 5 slides: each item needs a "detail" block (definition, 4 key points,
   example or formula) that explains that term in depth, and every post needs a "recap".
   Facts must be correct; keep language simple. Item text max ~60 characters. Title max ~28 characters,
   [..] = blue accent word, | = line break.
   Captions: strong first line (hook), short explanation, a question or "save this / share with a classmate",
   "Follow @fusionmecto for daily AI, electronics, robotics and mechanical lessons", then 10–14 hashtags
   (mix of big tags like #engineering #robotics #ai and niche ones like #mechatronicsengineering #engineeringindia),
   ending with #fusionmecto.
2b. Write the reel as a PRACTICAL ANIMATION, not text slides: `animations/day-NNN.html`, in the format documented at
   the top of `tools/animate.py`. Show the real machine or circuit working: moving parts (gears turning, a motor
   spinning, a robot arm moving, current flowing as moving dots, signals/waves travelling, a neural network lighting
   up), live numbers that change (speed, voltage, distance, angle) and the formula computed live. 18–25 s, hook from
   PLAN.md (punchy, max ~40 chars), 4–6 short captions saying what is happening, SOUNDS for clicks/beeps where natural.
   Pick a reel format from "Make every day feel different" in PLAN.md that was NOT used yesterday
   (check the previous content/day-*.json "reel_format") and vary the carousel angles the same way.
   Use `animations/day-001.html` (parking sensor) as the quality reference and keep the same colors
   (#04091C background, #1EB4FF accent, #F97316 for a second signal). Physics and numbers must be correct.
3. Run `python3 tools/render.py content/day-NNN.json` and `python3 tools/animate.py animations/day-NNN.html`.
   Extract 3–4 frames from the video with ffmpeg and look at them: fix anything overlapping, cut off or unclear.
   If either prints a WARNING (overflow or fewer than 5 slides), fix the text and render again.
4. Commit and push `content/`, `images/`, `animations/` and `videos/` to main.
5. With Buffer `create_post` (schedulingType automatic, mode customScheduled) schedule, on the India date being posted,
   with dueAt written in the Buffer account's time zone (Europe/Berlin; convert with zoneinfo), never in the past:
   - 3 carousels (metadata.instagram type "post", shouldShareToFeed true). Each post's assets = all its slides in order:
     `https://raw.githubusercontent.com/Fusionmecto/fusionmecto-posts/main/images/day-NNN-<post>-<slide>.png`
     (post 1 = 08:00, post 2 = 13:00, post 3 = 19:00), altText "FusionMecto carousel slide S of N".
   - 1 reel at 21:00 (metadata.instagram type "reel", shouldShareToFeed true), asset
     `{"video": {"url": "https://raw.githubusercontent.com/Fusionmecto/fusionmecto-posts/main/videos/day-NNN-reel.mp4"}}`.
6. Set `next_day` in `state.json` to NNN + 1, commit and push.
7. Housekeeping (keeps the repository small for a year of posting): delete images/ and videos/ files of days that
   are more than 14 days old (they are already on Instagram); keep content/ and animations/ forever. Commit and push.
