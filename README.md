# Bambi's static site

bambis.store rebuilt as a static site (no Shopify). Checkout = Stripe Payment Links.

- `snapshot/` — saved HTML of the live Shopify pages (source of copy + design)
- `src/` — static shell (header/footer), shop page, styles, JS
- `stripe-links.json` — paste the three Stripe Payment Link URLs (1, 2, 3 boxes)
- `site/` — built output; this is what gets hosted

Build: `python3 tools/build.py`
Preview: `python3 -m http.server 4173 --directory site`

Orders: Stripe Dashboard → Payments (customer, shipping address, boxes picked in custom fields).
