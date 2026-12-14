# Bambi's AEO audit: report (2026-12-13)

**Verdict:** ChatGPT and Gemini named Bambi's in **0 of 48** buyer answers. World Centric was recommended 9 times and Bambu 7. Ask about Bambi's by name and both describe it mostly correctly, but quote a stale **$16.99** price that the homepage still shows.

**Assumptions:** US market. Engines: ChatGPT (GPT-6.2, Temporary Chat, Unpersonalized) and Gemini (model labeled "Hydrogen", Temporary Chat, signed in with the Rutgers EDU Google account). Each of the 29 prompts in `prompts.md` was run once per engine, 58 answers in all, all collected 2026-12-13. Answers are condensed transcriptions that keep every brand, ranking and link (`answers/<engine>/<id>.md`). **Not done:** the ×3 repeat runs (`answers-s2/`, `answers-s3/` are empty), Perplexity, Google AI Mode and Copilot. Single runs make per-prompt results noisy; the totals are still clear.

## Scoreboard (48 discovery answers)

| | ChatGPT | Gemini | Total |
|---|---|---|---|
| Bambi's named | 0/24 | 0/24 | **0/48** |
| bambis.store cited | 0/24 | 0/24 | 0/48 |
| Bambi's recommended | 0/24 | 0/24 | 0/48 |

Share of recommendations (46 recommendation slots across the 18 answers that recommend any brand):

| Brand | Recommended | Ranked first | Share |
|---|---|---|---|
| World Centric | 9 | 5 | 20% |
| Bambu | 7 | 4 | 15% |
| Eco-Products | 4 | 1 | 9% |
| EcoChoice (WebstaurantStore) | 3 | 2 | 7% |
| Karat Earth | 3 | 1 | 7% |
| Vegware | 3 | 0 | 7% |
| WinCup Phade | 3 | 0 | 7% |
| LotFancy, Bosnal, Restaurantware, Naturezway, Repurpose | 2 each | | 4% each |
| Foodstiks, Gusto Ware, Prep Naturals, PacknWood | 1 each | | 2% each |
| **Bambi's** | **0** | **0** | **0%** |

To-Go Ware was named twice but never recommended for disposables. WallyEco and BIOZOYG never appeared. Untracked brands that came up in 2+ answers were added to `brand.json`.

Most cited third-party domains: walmart.com (6), greenpaperproducts.com (3), keycompostables.com (2), plus one each for greenpondpackaging.com, BPI's product directory, the NJ Legislature and NJ DEP. ChatGPT links shopping cards; Gemini mostly shows source chips without URLs (Friendly Bamboo, Thegoodlife Designs, Ecoware, HAY! Straws, Green Pond Packaging, Cooper Levenson, centraljersey.com).

## Why Bambi's lost each question

| Label | Count | What it means |
|---|---|---|
| **Open ground**: the answer recommends no vendor | **30** (21 buyer-words, 9 category-words) | Nobody owns these. The clearest page on the exact question can win them. |
| **Not in the running**: competitors recommended, Bambi's absent | **18** (11 buyer, 7 category) | Bambi's isn't on the pages or retailers the engines pull from |
| Cited/named, not picked | 0 | |
| Wrong facts (discovery) | 0 | Wrong facts show up only in branded answers (see `accuracy.md`) |

**Buyer words vs category words:** both 0%, so there's no gap to exploit yet. But 21 of the 32 buyer-words answers name no brand at all. That's the biggest opening.

## The five most important findings

1. **The engines already agree with Bambi's pitch, unattributed.** On "bamboo vs birch" (p15) and "bamboo or wooden for a wedding" (p17), both engines say bamboo wins on taste and smoothness, birch can taste "like a popsicle stick", and buyers should look for uncoated finishes. That's nearly Bambi's copy, with no brand attached. These are the easiest wins.
2. **The taste question goes against Bambi's.** On "disposable cutlery that doesn't taste like wood" (p05), ChatGPT recommends CPLA/plastic and Gemini recommends **coated** wood. On "why does wooden cutlery taste weird" (p22), ChatGPT blames the wood itself. Bambi's main claim isn't in the answer to its own best question. Sellers' pages saying "wax removes the wood taste" are the counter-source (Codex's research: `research/citation-sources.md` §2).
3. **The price AI quotes is wrong, and the site is the cause.** `site/index.html` line 179 still shows `$16.99` with `$21.89` struck through. Five branded answers quote it, and ChatGPT says the site "displays inconsistent promotional pricing". Fixing this needs no outreach.
4. **Gemini doesn't know "Bambi's" without the word "bamboo".** b05 got "Bambi-themed" party supplies and "bambino" kids' cutlery, and b02 mixed in a BioandChic "BAMBI" line.
5. **Bambu wins on proof, not product.** Both engines frame Bambi's vs Bambu as "cheaper and taste-free" against "certified (FSC, USDA Biobased, CMA, B Corp) with a track record". On price-per-piece questions the answers' price bands put Bambi's at mid-to-premium ($19.98 for 100 = "average" for ChatGPT, top of Gemini's "smooth-sanded" band). The 3-box $14.45-per-box price falls in the "good" range in both.

## Fix list, ranked

| # | Fix | Why (evidence) | Effort | Who |
|---|---|---|---|---|
| 1 | ✅ *Mostly done by the redesign (shop shows $16.99 + $2.99 = $19.98); llms.txt updated to match.* **Fix the homepage price**: replace the $16.99/$21.89 spotlight with the live tiers ($19.98 / $31.28 / $43.35). Grep the site for any other old price. | accuracy #1–3; 5 branded answers | 10 min | Claude (redesign session) |
| 2 | **Publish an answer page for "disposable cutlery that doesn't taste like wood"** that opens with a 40–60 word answer: the taste comes from rough cuts and wax/resin coatings; uncoated, sanded bamboo is neutral. Include a table of coated wood vs CPLA vs uncoated bamboo and link the existing post. | p05 ×2, p22 ×2 go against Bambi's | 1–2 h | Claude drafts, Jonathan approves |
| 3 | **Comparison pages that match the winning questions:** "Bamboo vs birch disposable cutlery" and "Bamboo or wooden cutlery for a wedding". Both engines already pick bamboo here; give them a branded page that says the same thing with prices and proof. | p15, p17: open ground, the answers already agree with the thesis | 2 h | Claude drafts |
| 4 | **Name disambiguation:** say "Bambi's bamboo cutlery" in titles, H1s, `og:site_name` and `Organization.alternateName`; keep sameAs profiles consistent. | b05, b02 | 30 min | Claude |
| 5 | **Proof Bambi's can't write itself:** real customer reviews that mention taste (Trustpilot profile, on-site), and look into FSC or BPI/CMA certification. | b04 on both engines: certifications are the deciding factor vs Bambu | ongoing | Jonathan |
| 6 | **Get listed where answers shop:** Walmart Marketplace / Google Merchant Center free listings; pitch Green Paper Products, Key Compostables, Green Pond Packaging (named for NJ cafés by both engines), Patel Sales (North Brunswick) and Garden Road Distributors as wholesale stockists. | walmart.com is the #1 cited domain; NJ supplier answers (p09) | days | Jonathan |
| 7 | **State the condition with the 90-day claim** ("in an active, hot compost; a cold backyard pile takes longer"). Add a short "how long in a backyard bin" section to the decompose post. | p21/p23: engines say 4–6 months and 1–3 years backyard; Bambi's flat "90 days" looks optimistic | 20 min | Claude |
| 8 | **Answer-first page for "how much should 100 bamboo utensils cost"**: price bands, per-piece math, and where Bambi's 1/2/3-box tiers fall. | p19 open on both engines | 1 h | Claude |
| 9 | **Reddit/YouTube:** founder-disclosed answers in wedding-planning threads (the taste angle). Avoid r/ZeroWaste. | open-ground persona prompts (p07, p08) | ongoing | Jonathan |
| 10 | Rerun these 58 the same way in 2–4 weeks into `answers-2027-01/`, adding the ×3 repeats and Perplexity / Google AI Mode. | baseline | 1 h | Claude |

## Notes
- Two early Gemini runs (p03, p04) accidentally ran in a normal chat and are saved in the Rutgers Gemini history. Both were redone in Temporary Chat, and only the temporary runs are scored.
- Annotation lines in the discovery answer files use "BRAND" instead of the name, so the scorer doesn't count our own notes as mentions.
- Per OpenAEO's rule, every number above comes from the answer files or `results.json`.
