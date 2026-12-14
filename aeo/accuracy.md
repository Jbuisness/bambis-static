# Branded accuracy check (2026-12-13)

10 branded answers: ChatGPT (GPT-6.2, temporary chat, unpersonalized) and Gemini ("Hydrogen", temporary chat), 5 questions each. The answers were compared against the live site: `site/shop.html`, `site/llms.txt`, `site/faqs.html` and `site/index.html`.

## What both engines get right
- Founders Jonathan Serur and Victor Moche, started at 17, inspired by Kyoto, launched 2025 (ChatGPT b01, Gemini b01).
- 100% bamboo, no coatings or bioplastics, sanded smooth, and that's why it isn't woody (b03 on both engines, correct).
- Composts in about 90 days, 10% of profits to pandas, 30-day guarantee, a 100-piece box of 50 forks, 25 knives and 25 spoons.
- Both cite bambis.store itself. Gemini already uses content from the new site.

## Wrong or risky claims

**Correction (later on 2026-12-13):** $16.99 is the 1-box price before $2.99 shipping ($16.99 + $2.99 = $19.98), and the redesigned shop page now shows exactly that. So the $16.99 and $2.99 figures in rows 1–2 are right without shipping, not wrong. The real problems are the $21.89 strikethrough, the old 2- and 3-box totals ($30.58, $43.32), and Gemini attaching the refill to the 2-box bundle (it belongs to the 3-box). llms.txt now spells out "$19.98 delivered ($16.99 + $2.99 shipping)".

| # | Claim in the answer | Truth | Where the AI got it | Fix |
|---|---|---|---|---|
| 1 | "$16.99, reduced from $21.89" per box (ChatGPT b02, b04; Gemini b01, b02, b04) | Live checkout: 1 box $19.98 shipped, 2 for $31.28, 3 for $43.35 | **`site/index.html` line 179** still shows `$16.99` with `$21.89` struck through (the old spotlight block from the Shopify snapshot) | Replace the homepage spotlight price with the live tiers. One price everywhere. |
| 2 | 2-box "$30.58" and 3-box "$43.32" (ChatGPT b02); "$30.58 + free refill", "$2.99/box shipping" (Gemini b02) | $31.28 and $43.35. No $2.99 shipping. | Old Shopify pages still in AI indexes, plus "refill" wording on `site/index.html` / `site/shop.html` | Check every "refill" and price string against PRICING.md. Once Shopify is paused, its old URLs 404 or redirect. |
| 3 | ChatGPT b04: "website also displays inconsistent promotional pricing" | True: homepage $16.99 vs shop $19.98 | Same as #1 | Same as #1. This one costs trust, not just accuracy. |
| 4 | Gemini b05: doesn't recognize "Bambi's cutlery". Guesses a Bambi-themed party line or "bambino" kids' cutlery. | Bambi's is the bamboo cutlery brand | Name collision (Disney film, "bambino", BioandChic/Nature's Party "BAMBI" line in Gemini b02) | Say "Bambi's bamboo cutlery" everywhere, in titles, H1s, schema `alternateName`, and sameAs profiles. Build third-party mentions that pair the name with "bamboo cutlery". |
| 5 | Gemini b02 mixes in "Nature's Party / BioandChic BAMBI bamboo cutlery" | A different company | Similar name | Add BioandChic / Nature's Party to `not_confused_with`. The site can't fix this; consistent naming helps. |
| 6 | Gemini b04: Bambi's "explicitly notes that it does not hold formal third-party eco-certifications" | Accurate in spirit: blog post `where-the-ten-percent-goes` says "We don't claim a certification we don't hold" | Bambi's own blog | No change needed. AI uses it against Bambi's vs Bambu (FSC, USDA Biobased, CMA, B Corp), so getting a certification (FSC or BPI/CMA) is the real lever. |
| 7 | ChatGPT b04: "Some customers report a woody taste" about Bambu; Bambi's taste is "marketed as taste-free", "not verified" | Unverified both ways | Reviews | Add real customer reviews that mention taste (Trustpilot, on-site) so the claim has third-party proof. |

## Discovery answers that contradict Bambi's claims
- **"Doesn't taste like wood" (p05):** ChatGPT sends people to CPLA and plastic. Gemini says to use **coated** wood (carnauba wax / resin), the opposite of Bambi's thesis. Neither offers uncoated sanded bamboo.
- **"Why does wooden cutlery taste weird" (p22):** ChatGPT blames the wood itself (tannins, porosity) and never mentions coatings. Gemini partly agrees with Bambi's (sanding, wax residue) but lumps bamboo in with birch.
- **Decompose time:** ChatGPT says 4–6 months (p21) and 6 months–2 years in a backyard (p23). Gemini says 1–3 years in a backyard (p23) and 6–12 weeks industrial (p21). Bambi's "about 90 days in an active compost environment" fits the industrial range but sounds optimistic next to the backyard figures. The FAQ says home-compostable, which is fine, but the 90-day line should always carry its condition ("active, hot compost").
