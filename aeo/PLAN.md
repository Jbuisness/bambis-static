# Bambi's AEO plan (started 2026-12-13)

Goal: when someone asks ChatGPT, Claude, Gemini, Perplexity or Google AI Mode for plastic-free or compostable cutlery, Bambi's gets named and its own pages get cited.

Baseline (2026-08-25): Bambi's appeared in 0 answers. The AI consensus also ran *against* the core claim: engines said "coated = taste-free, untreated = woody".

## Done (2026-12-13)
- [x] Moved to a static site with no JavaScript needed to read content: every page is plain HTML that crawlers can read
- [x] robots.txt allows every answer engine; blocks CCBot (training-only, never cites)
- [x] sitemap.xml with lastmod dates, linked from robots.txt
- [x] llms.txt: brand summary, all 3 prices, pages, blog, press
- [x] JSON-LD restored (the Shopify move had dropped it): Organization + press `subjectOf`, Product with the 3 real offers, FAQPage (11 Q&As), BreadcrumbList, BlogPosting
- [x] Canonical tags on every page; noindex on thanks and 404
- [x] 21 redirects from the old Shopify URLs (ads landing page, /pages/*, /policies/*, /blogs/news)
- [x] Prices readable as plain text on /shop.html and in schema
- [x] 8 answer-first blog posts published at /blog/ (decompose time, bamboo vs wood vs plastic, why wooden cutlery tastes bad, 50-guest math, home composting, plastic-free party, caterers' guide, where the 10% goes)
- [x] OpenAEO site check: no problems found
- [x] OpenAEO skill installed (~/.claude/skills/openaeo); brand.json + draft prompt set in this folder

## Needs Jonathan
1. **Edit the prompt set** in `prompts.md` (24 discovery + 5 branded). It drives the whole audit.
2. **Collect answers** (ChatGPT + Gemini done by Claude 2026-12-13; still open:) Perplexity and Google AI Mode, using a temporary or incognito chat, into `answers/<engine>/<id>.md`. About an hour per engine. Claude answers can be collected from a clean folder with the `claude` CLI, which isn't installed on this Mac yet.
3. **Google Search Console + Bing Webmaster Tools**: verify bambis.store and submit the sitemap. Bing feeds ChatGPT search and Copilot. Note that the move to GitHub Pages dropped the Google verification meta tag; the DNS TXT record still verifies the domain.
4. **Google Merchant Center** free listings, so the product appears in Shopping and AI Mode.
5. ~~Post 07~~ published 2026-12-13 (laws confirmed by Jonathan).
6. ~~Post 09~~ published 2026-12-13 (founders at 17).
7. **Trustpilot profile** and review requests to past buyers. There's no review schema until real reviews exist.
8. Approve the backlink submissions in `BACKLINKS.md` (each one creates an account and publishes a listing).

## Audit 1 done (2026-12-13)
- [x] 58 answers collected by Claude in Chrome: ChatGPT + Gemini, 24 discovery + 5 branded each (temporary chats). Codex mapped citation sources (`research/citation-sources.md`).
- [x] Scored with OpenAEO: Bambi's named 0/48, recommended 0/48. World Centric 20%, Bambu 15% of recommendations. See `report.md` (ranked fixes), `accuracy.md`, `results.json`.
- [ ] Fix #1 from report: homepage still shows $16.99/$21.89 (AI quotes it)
- [ ] Not run yet: x3 repeats, Perplexity, Google AI Mode, Copilot

## Next (OpenAEO steps 3-9, ongoing)
- Score mentions, citations and recommendations separately; share of voice vs Bambu, To-Go Ware, WallyEco, PacknWood, BIOZOYG; find untracked competitors
- Branded accuracy: check what AI says about price, coatings and founders against the site
- Save every cited URL; find the listicles, Reddit threads and YouTube videos the answers lean on; pitch or reply there
- Find prompts where nobody gets recommended (up for grabs)
- Draft fixes: comparison pages (Bambi's vs birchwood, vs PLA), corrections, outreach
- Track AI referrals: chatgpt.com, perplexity.ai, gemini.google.com and copilot referrers in analytics. The static site has no analytics yet, so add one.
- Rerun the same prompts the same way every 2-4 weeks into `answers-<date>/`

## Not relevant
The devtool/agent checklist (SDK installs, coding agents, API docs) doesn't apply. Bambi's isn't a devtool.
