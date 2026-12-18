# Bambi's shared brain: read this first, every session, every task

One page every Bambi's agent works from. If you learn something Jonathan decided, add it here (dated) in the same commit.
Detail lives in BRAND.md (claims and rules). This file is the current picture.

## The business right now (2026-12-17)
- Retail DTC at bambis.store (static site, Stripe Payment Links). B2B is secondary.
- Site v2 is LIVE: black + beige, the bamboo is the only accent color. Hero = utensils on black, product + bundle picker right below, founders photo under the price.
- Buyer: women 30–50 who host, entertain and feed a family (birthday parties, holidays, picnics, school lunches). Speak to her: calm, polished, a little funny. No race targeting.
- Prices: 1 box $19.98 · 2 boxes $31.28 · 3 boxes $43.35. 100 pieces a box. Set = 50 forks / 25 knives / 25 spoons.
- Creator promo codes: 15% off, one per creator (marketing/growth/launch/promo-codes.md).

## What the product actually looks like (match this exactly)
- MASTER MODEL: `marketing/brand/base-model/fork-v2/fork.png` (from Jonathan's photos, hand removed). Knife and spoon are color-matched in `marketing/site-v2/cut/`.
- Color: warm golden honey bamboo with fine straight parallel grain. Jonathan wants it deeper and more golden, never pale or whitish.
- Shape: flat, thin plank (about 2 mm thick), 4 long pointed tines, a short flared head, a long straight handle that widens slightly to a rounded-square end. There is a bamboo node (knot) partway down the handle.
- SIZE (the #1 failure so far). Exact measurements from Jonathan, 2026-12-17:
  - Each utensil (fork, knife, spoon) is **144 mm (14.4 cm, about 5.7 in)** long. That is SHORTER than a woman's hand from wrist crease to fingertip (~17–18 cm): laid on an open palm, it runs from the heel of the hand to about the fingertip joints. In a fist grip, the handle end shows below the pinky by ~1–2 cm and the head sits above the thumb. About the length of a smartphone. AI keeps making them 1.3–1.5x too long; check every frame against this.
  - The box (kraft mailer, dielines in `marketing/brand/box-dielines/`) is **180 mm long x 130 mm wide**; the latest dieline shows a **50.8 mm (2 in)** depth. A utensil is ~80% of the box length. The box is about the size of a hardcover book, not a shoebox. Box art: black deer silhouette with "Bambi's" on the lid, "100% NATURAL BAMBOO" with a fork/knife/spoon icon, side panel "All Goodness, No Guilt", inside "Our Story" + QR "See our full story", recycling icons.
  - Note: the inside-lid story text says "two 17-year-olds"; check it against the founder ages in the press (see the press-conflicts note) before any video shows the inside of the lid up close.
- Box: kraft mailer with the black deer silhouette and "Bambi's". Back panel never legible on screen.

## What Jonathan said about the videos (2026-12-17) — don't repeat these mistakes
- The 8 "ready" videos were rejected: "far from ready… make it entertaining, less like a Google slideshow." Product-only box shots with captions do NOT count as UGC.
- Creator frames v3: "all the utensils are incorrect sizing." Only creator 3 looked close.
- No end card.
- He wants a real AI UGC farm: lots of entertaining, human, native-feeling videos every day, like the brands that win on TikTok (Graza, Woodsen, viral UGC farms). People talking to camera, reacting, hosting, tasting, comparing with plastic and cheap wood.
- AI creators may now taste and react on camera (label stays on).
- New look (Jonathan, 2026-12-17, relayed by Control Center): lighter, beige base with a hint of black, golden bamboo forward, deer logo. New headline: **"Plastic's out. Bambi's is in."** In visuals, plastic and cheap wood look gross and grotesque, and Bambi's looks premium, strong and sturdy.
- Photoreal stills: Codex CLI image generation (`marketing/photoreal/v1/` has prompts and refs). Size check: `marketing/video/scale/scale-ref-fork-hand-144.jpg` is the true 144 mm fork-in-fist reference. `photoreal/v1/ref-approved-fork-hand.png` and `strong-steak.png` run about 1.4x long, so don't use them as size refs (UGC Studio, 2026-12-17).

## Benefits to lead with
1. Better than plastic: plastic is made from oil and lasts up to 500 years; Bambi's composts in about 90 days.
2. Better than wood: no woody aftertaste, no splinters. Sanded smooth.
3. Looks good on the table: doesn't feel cheap.
4. 110,000 plastic utensils already replaced with bamboo.

## Hard rules (from BRAND.md)
No invented stats, reviews or testimonials. No panda. No "dishwasher safe/reusable". No 180-day figure. Jonathan never on camera. No posting, DMs, emails or spending without Jonathan.

## Team and owners
- Control Center: runs the team, the dashboard (claude.ai artifact "Bambi's Control Center"), the site.
- UGC Studio: all video. Brand & Image Studio: product model and stills. Growth: creators, DMs, blog. Ad Research: hooks, scripts, competitor teardowns. B2B: wholesale.
- Status updates go on the dashboard (control-center/AGENTS.md says how).

## Decisions 2026-12-18
- Jonathan: "you have to be at the frontier of UGC AI content, it's going to be a contest of who masters AI UGC." The video team's bar is the best AI UGC accounts out there, not "good enough". Keep testing new tools and formats, run many hooks per idea, and keep score.
- Brand accounts for everything: DMs and posts go from the Bambi's accounts, not the founders' personal ones.
- Refill subscription is live: $16.99 per box every 2 months, free shipping, https://buy.stripe.com/aFa9AVfIMfFr6yHdnubZe03 (on the shop page under the bundles). Creator codes apply to the first box only.
- Flow: Jonathan said "Yes to both" to UGC Studio accepting Google Flow's image-rights terms and downloading clips.
