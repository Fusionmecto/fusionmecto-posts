# Daily posting procedure (for Claude)

Instagram account: fusionmecto (Buffer channel id 6b1515cf5ead0a865d2ec6f6, Buffer organization "My organization").
Audience: mechatronics students in India. Post times: 08:00, 13:00 and 19:00 India time (Asia/Kolkata).

1. Read `state.json` for `next_day`, and find that day's topic in `PLAN.md`.
   Check `content/` so you never repeat an earlier day.
2. Write `content/day-NNN.json` (NNN = next_day, zero-padded) in the shape documented
   at the top of `tools/render.py`, with 3 posts on that day's topic:
   - morning: label "BASICS"/"CORE"/"CONTROL"/"ADVANCED" (by level), layout "grid" (4 items), concept explained clearly
   - midday: label "REAL LIFE", layout "list" (4–5 items with icons), where students meet it in real life
   - evening: label "REAL WORLD", layout "steps" (3–5 steps), how one real machine or system uses it
   EVERY post is a carousel of at least 5 slides: every item needs a "detail" block (definition, 4 key points,
   example or formula) that explains that term in depth, and every post needs a "recap". Grid posts have 4 items
   (6 slides), list posts 4-5 items, steps posts 4-5 items. Keep the facts correct and simple. Item text max ~60 characters. Title max ~28 characters, use [..] for the
   blue accent word and | for the line break. Each post has a full Instagram caption with emojis, a short
   explanation, a question or call to save/follow, and 10–12 relevant hashtags ending with #fusionmecto.
3. Run `python3 tools/render.py content/day-NNN.json`. If it prints any WARNING (overflow or fewer than 5 slides), fix that post's text and render again.
4. Commit and push `content/` and `images/` to main.
5. With Buffer `create_post` (schedulingType automatic, mode customScheduled, metadata.instagram type post,
   shouldShareToFeed true) schedule the 3 images, using
   `https://raw.githubusercontent.com/Fusionmecto/fusionmecto-posts/main/images/day-NNN-1.png` (-2, -3)
   at 08:00, 13:00 and 19:00 Asia/Kolkata on the date being posted, written as ISO times in the
   Buffer account's time zone (Europe/Berlin; convert with zoneinfo). Never schedule a time in the past.
6. Set `next_day` in `state.json` to NNN + 1, commit and push.
