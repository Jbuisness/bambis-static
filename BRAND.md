# BRAND.md — Bambi's in one page

Read this first. If anything here conflicts with older notes, this file wins (it reflects the founders' latest brief, 2026-12).

## What we are
Bambi's (bambis.store) sells boxes of **100 bamboo utensils**. **The Set** = 50 forks, 25 knives, 25 spoons. Or 100 of one kind. Two founders, launched Aug 2025. Static site: `src/` → `python3 tools/build.py` → `site/` → GitHub Pages on push to `main`.

## Voice and vibe
Plain, warm, a little playful, never preachy. Talk like a friend who found a better fork, not like a charity ad.
- Short sentences. Concrete nouns. One joke max per section. Puns on forks, spoons and plastic are fine.
- Switching is easy and a bit funny; guilt is not our tool.
- "No woody taste" is our signature line. Show, don't lecture.
- Lines we use: "Small Change, Big Impact." (inside lid) · "All Goodness, No Guilt." (box side) · "Put a fork in plastic."

## Visual identity
- **Palette:** green `#1F4D33` · cream `#F6F1E6` · lime `#C8E64A` · pink `#F6CFC9` (accent) · ink `#14271C`.
- **Type:** Archivo Black for display, DM Sans for body (fonts in `site/assets/fonts/`).
- **Buttons/cards:** rounded, ink outline, offset hard shadow. Playful, not corporate.
- **The box:** plain kraft cardboard mailer box, black deer silhouette on the lid with "Bambi's" in white serif across it. "All Goodness, No Guilt." printed along the side. Inside lid: "Small Change, Big Impact."
- **The utensils:** pale golden bamboo, flat squared handles, visible vertical grain, smooth sanded finish, knife has a serrated edge. No coatings, no gloss, no logos burned into the utensils.
- **Photo style:** bright natural daylight, warm and clean, real surfaces (marble, wood, linen, kraft paper), shallow depth of field, product clearly the hero. Hands are fine, faces are not needed. No neon, no stock-photo smiles, no text baked into images.

## Verified claims (use these)
- 100% bamboo, no coatings.
- Splinter-free.
- No woody taste.
- Composts in about 90 days (in active compost; break up pieces).
- Plastic can take up to 500 years to break down.
- Box of 100 pieces; The Set is 50 forks / 25 knives / 25 spoons.
- "We've already replaced 110,000 plastic utensils with bamboo." (founder-confirmed by Jonathan, 2026-12-17; use this exact framing)
- Founders: Jonathan Serur and Victor Moche; started right out of high school; raised about $10k; launched Aug 2025; covered by The Jewish Link.

## Banned or unverified (do not use)
- Vague eco words: "eco-friendly", "green", "sustainable", "biodegradable" used loosely.
- Any certification, lab result, review quote, press outlet or stat not listed above.
- Medical or food-safety claims beyond "no coatings, splinter-free".
- "Dishwasher safe", "reusable" (these are disposable utensils).
- Invented impact numbers. Old figures (11,000+, 93,200) are retired (the 110,000 utensils figure above is approved); check before quoting any swap count or panda donation figure.
- Fake people, fake testimonials, AI faces presented as customers.
- **Open flag:** older site copy says the idea came from a Kyoto bamboo grove trip. The press-verified origin is below. Founders should confirm before the story page is rewritten.

## Founder story (press-verified)
Jonathan Serur and Victor Moche started Bambi's right out of high school. The idea came on a family trip to Japan: Jonathan's uncle mentioned his bamboo toothbrush, and later that day Jonathan ate with plastic utensils (The Jewish Link): if a toothbrush could be bamboo, why not a fork? They raised about $10k, launched in August 2025, and were covered by The Jewish Link.

## Audiences
1. **Hosts and party people** — birthdays, cookouts, picnics, holidays; want a full place setting without the plastic pile.
2. **Everyday switchers** — lunchboxes, office drawers, takeout nights; want something that just works.
3. **Small food businesses (B2B)** — cafés, caterers, food trucks, venues in NJ/NYC; see `/wholesale.html`.
4. **Gifters and eco-curious families** who dislike being preached at.

## Do / Don't
**Do:** show the real box and utensils; lead with how it feels and tastes; be specific; keep copy short; write alt text that describes what's pictured.
**Don't:** guilt-trip; claim anything unverified; show the box with the wrong colors, wrong logo or garbled text; invent utensil shapes (round handles, glossy finish, pointed handles).

## Where assets live
- Core real photos (never replace): `site/assets/img/Bambis_set_Product_shot.jpg`, `bambis-hands.jpg`, `bambis-unboxing.jpg`.
- Other site images: `site/assets/img/`; generated lifestyle scenes: `site/assets/img/gen/` (webp, ≤250 KB, each with alt text in `src/`).
- Real video frames and refs: `marketing/video/refs/` (incl. `unbox/` from Jonathan's IMG_5059/5060).
- Page copy/markup: `src/pages/*.html`, `src/faq.json`; build in `tools/build.py`.
- Marketing: `marketing/` (video studio, B2B outreach), blog in `content/`; the `bambis-marketing` skill (in `~/.claude/skills`) holds ad history and channel playbooks.
- Ownership: Video Studio owns video; Growth owns blog; B2B owns `marketing/b2b`. Don't edit another session's area.

## Faces and AI creators (Jonathan, 2026-12-17)
- Jonathan does not appear on camera. All people in Bambi's videos are original AI UGC creators (no real-person or celebrity likeness).
- Creators can tell the founder story in the third person ("two friends started this right out of high school..."). They never pose as the founders, and never claim to be real customers (no "I've used these for months", no reviews or testimonials).
- Every post that shows an AI person gets the platform's AI label.
- AI creators ARE allowed in the shop-page videos (Jonathan, 2026-12-17).
- AI creators MAY taste and react on camera (Jonathan, 2026-12-17). Keep it to the verified claim ("no woody taste"); no "I've used these for months" or review-style lines, and the AI label stays on.
- No end card on videos (Jonathan, 2026-12-17).
