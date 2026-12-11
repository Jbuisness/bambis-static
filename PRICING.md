# Bambi's pricing (matches the Shopify checkout as of the Sep 9 2026 fix)

Every box is 100 pieces: Set (50 forks, 25 knives, 25 spoons), 100 Forks, 100 Spoons, or 100 Knives. Customers can mix types.

| Tier | Boxes | Per box | Total charged | Shipping | Saving vs $24.88/box anchor |
|---|---|---|---|---|---|
| The Switch | 1 | $16.99 + $2.99 ship = $19.98 | **$19.98** | $2.99 | 20% |
| The Host's Set (MOST POPULAR) | 2 | $15.64 | **$31.28** | Free | 37% |
| The Full Switch (BEST DEAL) | 3 (or more, at the same rate) | $14.45 | **$43.35** | Free | 42% |

- Retail price: $16.99 per box. Compare-at (strikethrough) price: $21.89. Anchor: $24.88 = $21.89 + $2.99 shipping.
- Shopify does this with automatic discounts: 8% off at 2 boxes, 15% off at 3 or more. Orders under $25 pay $2.99 shipping.
- Free with 2 or more boxes: shipping, a handwritten card, and the digital eco guide. Plus a 30-day money-back guarantee.
- 3 or more boxes: a free 100-pack refill on the next order (any type). Nothing tracks this automatically; honor it by hand.
- Homepage headline: "Save up to 42%". The old "51%" claim counted the refill as a discount, so it was dropped.

## Stripe Payment Links (to create)
One link each for 1, 2 and 3 boxes at the totals above, shipping included. Each box gets its own dropdown for the box type (Set/Forks/Spoons/Knives). Collect a US shipping address. Turn on automatic tax. After payment, redirect to /thanks.html.
