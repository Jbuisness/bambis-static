# Bambi's site redesign brief

Repo: this folder (static site for bambis.store, GitHub Pages). `python3 tools/build.py` writes `site/`. Preview with `python3 -m http.server -d site 4173`.

## Goal
Fully redesign bambis.store so it looks and sells like today's best DTC food and lifestyle brands: **Grüns (gruns.co)** first, plus Graza (graza.co), Olipop and Fishwife. The current site is a static copy of an old Shopify theme (the `snapshot/` sections), and it looks dated. Replace it with a hand-built, modern, conversion-focused design.

### What to take from those brands
- **Grüns:** a punchy hero. One huge bold headline with one phrase in an accent color, the price ("from $14.45 a box"), a big pill CTA, and micro-trust lines under it ("30-day money-back guarantee · Free shipping on 2+ boxes"). Then a row of 3 big round stat badges (100 pieces · ~90 days to compost · 10% to pandas). A press bar. Full-bleed color-blocked sections. A giant all-caps stat wall ("100 PIECES / 0 COATINGS / 0 WOODY TASTE / 1 BOX"). An on-page **buy box** on the homepage (gallery left; title, check-list benefits and the 3 bundle tiers right). A "how it works / what's in the box" 3-card row. FAQ accordion. A big closing CTA.
- **Graza:** a playful but premium type pairing, a warm off-white background, pill buttons with a hard offset shadow, dashed or rounded image frames, a scrolling marquee strip.
- Overall: chunky display headlines, generous whitespace, rounded 20–28px cards, bold color blocking, sticky header with a "Shop" pill, a sticky mobile buy bar on shop and home, and a confident, funny voice.

### Brand system
- Colors: deep bamboo green (around #1F4D33) as the main color, cream/off-white background (around #F6F1E6), a bright accent for highlights (a fresh lime around #C8E64A or a warm sun yellow; pick one and use it consistently), ink near-black, and a soft panda-pink or sky tint used sparingly. Make sure text contrast passes WCAG AA.
- Type: Archivo Black (already in `site/assets/fonts`) for display headings; DM Sans (already there) for body. No external font or CDN requests.
- Logo: keep the existing deer logo image the build already uses (see `logo()` in build.py).
- Photos: use the real product photos in `site/assets/img` (bambis-hero.jpg, bambis-hands.jpg, bambis-unboxing.jpg, bambis-doorstep.jpg, bambis-finish.jpg, bambis-luxury.jpg, bambis-bamboo.jpg, bambis-plastic-pile.jpg, Bambis_set_Product_shot.jpg, Bambis_product_shots_4/7.png, Panda.png, IMG_4544.jpg and the rest). Open them to choose. Don't hotlink anything.

## Content and facts (must stay accurate)
- Product: The Bambi's Set: 100 pieces of 100% natural bamboo cutlery (50 forks, 25 knives, 25 spoons). No coatings, no bioplastics, sanded smooth, so no woody taste. Won't snap mid-bite, splinter-free. Composts in about 90 days (plastic: up to 500 years). 10% of profits go to panda conservation. 93,000+ plastic utensils replaced.
- Prices (see PRICING.md; don't change them): 1 box $19.98 (compare $21.89); 2 boxes $31.28 total, $15.64/box, SAVE 37%, free shipping; 3 boxes $43.35 total, $14.45/box, SAVE 42%, free shipping, "Best value". 30-day money-back guarantee.
- Checkout: each tier links to its Stripe Payment Link from `stripe-links.json` (keys "1", "2", "3"). The current build inserts these into `src/shop.html`; keep that mechanism. Every buy button on home and shop must use them. The links must stay plain `<a href>` that work without JS.
- Story: two founders (Jonathan Serur and Victor Moche) who started it at 17 after a trip to a bamboo grove in Kyoto. Est. 2025, NYC. Keep the two-founder NYC story.
- Press: the two existing articles are already in the build or schema (see tools/aeo.py ORG_NODE `subjectOf`). Show them as an "As featured in" strip with the publication names as text, linking to the articles.
- Reuse the existing copy and its voice from the current pages (`site/*.html` after a build) wherever it's good, tightened.

### Hard rules
- **Never invent** reviews, star ratings, review counts, customer numbers, certifications (no "BPI certified", "FSC", etc.), lab tests or stats. Use only the facts above. No star rating line like Grüns has, since we don't have real ratings; use "30-day money-back guarantee" and "93,000+ plastic utensils replaced" in that slot instead.
- Never mention Amazon or name any competitor brand in site copy.
- No external JS frameworks, CDNs, analytics or trackers. Plain HTML, CSS and a little vanilla JS (accordion, gallery, mobile menu, sticky bar). The site must fully work and read with JS off.
- Keep every existing URL and filename working: index.html, shop.html, story.html, why-bamboo.html, faqs.html, wholesale.html, contact.html, refund-policy.html, privacy-policy.html, terms-of-service.html, thanks.html, 404.html, /blog/ and the blog posts, plus the redirect stubs, sitemap.xml, robots.txt, llms.txt and CNAME. Don't touch `content/`, `stripe-links*.json` or `aeo/`.
- **AEO must keep working:** `tools/aeo.py` runs at the end of build() and injects canonical/JSON-LD before `</head>`. Its `faq_node()` extracts FAQs from faqs.html with the regex `<h3 class="bfaq__q-text">(.*?)</h3>.*?<div class="bfaq__a[^"]*">(.*?)</div>`. Either keep that markup in the new FAQ, or update the regex in aeo.py to match the new markup. Either way, the FAQPage must still come out with all 11 Q&As (same questions and answers as the current faqs page). `tools/blog.py` calls `page(title, body, desc, active)` and has its own `.bblog` CSS. Keep that signature, and restyle the blog to the new system (update blog.py CSS if needed).
- Semantic HTML: one h1 per page, real `<button>`/`<details>` for accordions, alt text on every image, `width`/`height` on images, `loading="lazy"` below the fold. Mobile-first and responsive down to 360px, no horizontal scroll.
- Keep the wholesale and contact forms working the way the build does now (`mail_form` / `replace_forms`: mailto-based). Restyle them.

## Implementation guidance
- Replace the snapshot-based page bodies for index, shop, story, why-bamboo, faqs, wholesale and contact with hand-written templates (e.g. `src/pages/*.html`) and a new `src/shell.html` (header, footer, announcement bar), `src/site.css` and `src/site.js`. Policy pages can keep their snapshot text, wrapped in the new shell with a clean, readable prose style. Remove the now-unused Shopify theme CSS from `<head>`, so pages ship only the new CSS.
- Refactor `tools/build.py` as needed, but `python3 tools/build.py` must still run with no network (assets are cached in `.cache/` and already in `site/assets`) and print no errors.
- The homepage should run roughly: announcement bar → header → hero → press strip → stat badges → marquee → "Why it tastes like nothing" (comparison: plastic vs Bambi's) → giant stat wall → buy box with the 3 tiers → what's in the box (3 cards) → founders/Kyoto story teaser → panda mission block → FAQ (top 5) → final CTA → footer (shop, company and help links, policies, email, Instagram/TikTok/Facebook links from aeo.py sameAs).
- Shop page: gallery plus a tier picker with "Best value" on 3 boxes, per-box price, savings and free-shipping badges, then details, what's included, guarantee, a short FAQ and a sticky mobile buy bar.
- Inner pages (story, why-bamboo, wholesale, contact, faqs): the same system, each with a color-blocked hero and a CTA.

## Done when
1. `python3 tools/build.py` succeeds, and `site/` has every page listed above.
2. Every page's JSON-LD parses as JSON. faqs.html has a FAQPage with 11 questions. index.html and shop.html have a Product with offers 19.98 / 31.28 / 43.35.
3. All 3 live Stripe links (from stripe-links.json) appear on shop.html and index.html, and no `href="#"` buy buttons remain.
4. No references to cdn.shopify.com or other external hosts except the Stripe links, press links and social links.
5. No invented ratings or reviews anywhere (`grep -i "review\|★\|stars"` shows nothing fake).
6. Commit on the current branch (`redesign`) with a clear message ending in a `Co-Authored-By: Codex <noreply@openai.com>` line. Don't push.
End your reply with a short summary of what changed and anything you weren't sure about.
