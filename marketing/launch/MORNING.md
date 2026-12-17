# Launch pack · Thu Dec 17, 2026 (retail)

Built overnight by the Control Center. Everything here is a draft: nothing has been posted, sent or bought, and the site is untouched.

## (a) Post today: 3 videos, in this order

All 8 videos in `marketing/video/out/ready/` passed review: real footage only, 1080x1920, 14–16 s, verified claims, and the box back panel never shows. **None uses AI, so none needs the AI label.** The other 5 are queued in `out/ready/POSTING.md` for Fri–Mon.

**1 · 12:00 · `R02-h47-110k.mp4`** (hook: "We've already replaced 110,000 plastic utensils with bamboo.")
- TikTok: `We've already replaced 110,000 plastic utensils with bamboo. 100 pieces a box → bambis.store #bambooutensils #plasticfree #partysupplies #hostingtips`
- Instagram: `We've already replaced 110,000 plastic utensils with bamboo. 100% bamboo, no coatings, no woody taste. 100 pieces a box. Link in bio. #bambooutensils #plasticfree #partysupplies #hostingtips`

**2 · 17:00 · `R07-cheap.mp4`** (hook: "Disposable cutlery that doesn't feel cheap.")
I moved this up from Sunday because it's the only cut with a plate of food, which is the closest we have to a use shot.
- TikTok: `Disposable cutlery that doesn't feel cheap. #hosting #dinnerparty #bambooutensils #partysupplies`
- Instagram: `Disposable, but it doesn't feel like it: 100% bamboo, splinter-free, serrated knife, no woody taste. Link in bio. #hosting #dinnerparty #bambooutensils #partysupplies`

**3 · 20:30 · `R04-h27-partymath.mp4`** (hook: "Birthday party math:")
- TikTok: `Birthday party math: 50 forks, 25 knives, 25 spoons. One box. #partyplanning #birthdayparty #bambooutensils #hostingtips`
- Instagram: `Party math, solved: 50 forks, 25 serrated knives, 25 spoons in one box of 100. 100% bamboo, no coatings. Link in bio. #partyplanning #birthdayparty #bambooutensils #hostingtips`

Make sure the bio link is `bambis.store` on both accounts. Reply to every comment within 2 hours, using only claims from BRAND.md.

**Known weakness:** all 8 videos are box and product shots, with no hands or people. R01 and R08 share the same body, so don't post them on the same day.

## (b) Creators to DM first (drafts in `marketing/growth/launch/dm-drafts.md`, #1–10)

| # | Creator | Platform | Size | Angle | Send via |
|---|---|---|---|---|---|
| 1 | @dineinaflash | IG + TikTok | 63K / 46.5K | NJ food, a fellow Jersey brand | email in bio |
| 2 | @tulipsforthetable | TikTok | 28K | NYC tablescapes | DM |
| 3 | @noshandnourish | IG | ~30K | themed kids' lunchboxes | email |
| 4 | @lilbarbiekay | TikTok | 32K | hot-lunch packing series | email |
| 5 | @jc_eats | IG | 26K | Jersey City food | email |
| 6 | @thespilledsugar | IG | ~99K | seasonal tablescapes | DM |
| 7 | @eatsbysar | IG + TikTok | ~53K | kosher family spreads | email |
| 8 | @hilauwine | TikTok | 20K | packed office lunches | email |
| 9 | @withloveandbrie | TikTok | 16K | charcuterie and grazing boards | DM |
| 10 | @skysaba | TikTok | ~92K | low-waste swaps, no guilt | email |

Before sending:
- Replace `{{CODE}}` (see decision 1) and `{{NAME}}`.
- Recheck the follower counts for #6 and #10, which are near 100K.
- Growth has already replaced the unverified "won't snap" claims in #4 and two other drafts.

The other 40 creators are ranked in `creators.csv`.

## (c) AI UGC media farm: status

**Video Studio**
- **Roster** (`marketing/video/farm/ROSTER.md`): 7 original AI creators.
  - C1–C3 are approved, with reference frames.
  - C4–C7 (a man in his late 60s, a South Asian woman in her late 30s, an East Asian man in his mid 20s, a Latina woman in her late 40s) are written up but have no frames yet.
- **Shot library** (`farm/library.json`): 8 real hook clips × 8 real bodies, which is 56 pairs.
  - AI hook clips: only C1 and C3 have a closed-box opener, and both still need review.
  - AI utensil and eating shots stay on hold until the utensil model is approved.
- **`tools/farm.py`:** builds hook caption × hook clip × body × the fixed end card with ffmpeg, runs hard checks, and logs to `farm/scores.csv`. It has a 2-day hook cooldown.
  - Fit rules (commit 7900cef) turn off the 21 hooks that promise footage we don't have (story, taste tests, soup, picnic, etc.; listed in NEEDS_FOOTAGE). They come back once a matching body exists.
  - Dec 18: 18 variants are rendered in `out/farm/2026-12-18/` (not committed). All pass the hard checks, with means of 8.6–8.8. They're real footage only, so they need no AI label. The plan is in `farm/plan-2026-12-18.md`.
- **Variants per day:**
  - About 15–18 a day from real footage, with no Veo. Getting past 20 needs new bodies (story, taste test, occasion scenes) or AI creator hook clips.
  - Veo yields 3–5 new AI hook clips a day, which adds about 25–40 hook/body pairs a day. Those need the AI label and a human check.
- **Before posting:** watch a few of the Dec 18 cuts. Their scores are estimated automatically, not checked by a person.

**Brand Studio:** the utensil model is done (`marketing/brand/base-model/utensil-pack/`, SPEC v2, `test-comparison.jpg`).
- Gemini now gets the shapes right: flat planks, a 4-tine fork, one-sided serration, pale matte colour.
- It still renders the pieces about 1.3–1.5x too long, the spoon bowl too small, and the fork head and knife blade too narrow.
- Fixing that needs the 3 photos in decision 3.

**Ad Research** is done (`marketing/ad-research/`):
- `CREATOR_SCRIPTS.md`: 11 scripts (CS01–CS11). Creators are presenters only, speak about the founders in the third person, and never act out a taste reaction.
- `HOOK_BANK.md`: 66 hooks in 6 tags. The price hooks (h57–h66) stay off until prices are checked on the live site.
- `SWIPE.md`: the Graza teardown. Graza runs about 340 active ads and cuts one concept into 8 lengths ("FACT:" style, one fact said with a smile). There's also a Woodsen vs Graza table that sets Bambi's version: the kraft box in every frame, and a pile of utensils to show the 110,000.

## (d) Decisions only you can make

1. **Promo code for creators.** The DMs can't go out until this is set.
   - **A:** one code, 15% off, created in Stripe. Fastest.
   - **B:** one code per creator. Tracks each creator's sales but takes about 10 min more.
   - **C:** no code, just a free box. Simplest, but you can't measure creator sales.
2. **Which account sends DMs and posts.**
   - **A:** founders' personal accounts for DMs, brand accounts for videos. These usually get the most replies.
   - **B:** brand accounts for everything.
3. **Unlock AI creators faster.** Brand Studio needs 3 phone photos to fix utensil scale:
   - all 3 pieces flat on white paper, shot from straight above, next to a ruler;
   - a fork lying on its edge next to a ruler;
   - a fork and a knife held in a hand.
   - **A:** shoot them today (about 5 min), and AI creator utensil shots can start tonight.
   - **B:** skip them and post only closed-box AI hooks (with the AI label) for now.

Also check: `growth/launch/week1-calendar.md` starts Fri 12/18, so today's 3 posts come first. Its Day 7 founder story is written in your voice, which works as a voiceover. On camera, an AI creator must tell it in the third person.

## (e) What to measure today

| Metric | Where | Read at | What it tells you |
|---|---|---|---|
| 3-second hold and average watch time, per video | TikTok and IG analytics | 2 h and 24 h | which hook wins; rotate that hook over other bodies first |
| Views per post | same | 24 h | baseline for the farm (under 300 on TikTok = account or hook problem) |
| Profile visits → link taps | IG insights, TikTok profile views | 24 h | whether the end card converts |
| Site visits | GitHub Pages / analytics | end of day | traffic baseline |
| Orders and Payment Link sessions started vs completed | Stripe | end of day | checkout friction |
| DM reply rate | count by hand | 48 h | target 20%+ before changing the script |

Tomorrow: post the 2 best hooks again over different bodies (from the farm plan), and keep the hooks that lose.
