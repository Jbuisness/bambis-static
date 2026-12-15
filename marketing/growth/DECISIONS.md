# Decisions for Jonathan (growth plan, 2026-12-15)

Already done without accounts (committed locally, **not deployed**):
- **New `/cutlery-calculator.html`**: guest count and serving style in, pieces, boxes and price out. Added to the sitemap and llms.txt.
- **Fuller `/wholesale.html`**: why kitchens switch, how ordering works, a sample-pack offer, and a careful NJ law note.
- **Two new answer posts** for open AEO prompts: `bamboo-vs-pla-compostable-cutlery` (p16) and `plastic-free-cutlery-backyard-bbq` (p06, p08, p11).
- **A fix to an inaccurate claim**: "one Set serves about 33 guests a full place setting" was wrong, because a Set has only 25 knives and 25 spoons. It now says 25, in blog post 04 and the FAQ. ⚠️ The same "33 guests" line is in the copy bank's Google RSA description ("Forks, knives and spoons for 33 guests"). Change it before the next ads build.
- **Drafts**: `b2b-outreach.md`, `reddit-drafts.md`, `press-pitches.md`, `campus-outreach.md`.

## To deploy

`site/` was **not** rebuilt in the commit, because Video Studio has unfinished placeholder edits in `src/shop.html` ("CLIP2", "CLIP2CAP"). Once that's finished, run `python3 tools/build.py` and deploy as usual. ⚠️ My test build already rewrote `site/` in the working tree with those placeholders (uncommitted). A clean rebuild after Video Studio finishes overwrites it. Don't commit `site/` before then.

## Decisions (each needs Jonathan's account, money or voice)

| # | Decision | What it unlocks | Cost |
|---|---|---|---|
| 1 | Create and verify **Google Merchant Center** + **Bing Webmaster/Merchant Center** | Free product listings in Shopping, AI Mode, Gemini and Copilot. The agent builds the feed. | 30 min |
| 2 | Approve the weekly **filming session** and posting cadence (3–5 videos a week) | The "Will it taste?" series | 60–90 min/week |
| 3 | **Send B2B emails** from `b2b-outreach.md` and set a **monthly sample cap** | Caterer and café accounts | ~$4.30 landed + postage per sample |
| 4 | Add a **"How did you hear about us?"** field to the Stripe Payment Links (check the free custom-field slots) | Free attribution | 10 min |
| 5 | Claim a **Trustpilot** business profile; approve the insert card wording | Honest reviews, proof vs Bambu | 15 min |
| 6 | Create a **Pinterest** business account and claim the site | Wedding and party pins | 15 min |
| 7 | Sign up for **Source of Sources** (and Qwoted's free tier) | Journalist requests | 5 min |
| 8 | Opt in to **Faire** (use Faire Direct links only for retailers you bring) | 0% commission wholesale, 60-day terms for buyers | 30 min |
| 9 | Post the **Reddit drafts** from your own account (disclosed) | Trust and AI citations | 10 min/week |
| 10 | **Creator seeding**: 10 boxes/month? Affiliate % on Stripe codes? | Micro-creator UGC | Inventory + postage |
| 11 | Start the **campus pilot** (emails in `campus-outreach.md`, student brand managers) | Event orders | Your time |
| 12 | Replace or source the **"40 billion"** hook in the copy bank | Guardrail | — |
