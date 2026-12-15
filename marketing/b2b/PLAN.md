# B2B outreach plan

Status: drafted 2026-12-15. **Nothing has been sent and no accounts have been created.** Jonathan sends every message himself.

Files:
- `leads.csv`: 160 NJ and NYC businesses (81 NJ, 79 NY), ranked. `tier` A = top 10, B = ranks 11–50, C = the rest. 96 have a public business email, 49 have only a contact-form URL, and 15 have neither (reach those by Instagram or in person).
- `emails.md`: one cold email per segment, the day-4 follow-up, the day-8 IG DM, a reply for "yes", and a personalized first line for each of the top 50.

## The offer

One free sample box (100 pieces: forks, spoons, knives or the Set), shipped or dropped off. Wholesale pricing on request, 5-box minimum. Don't name a price in the first email. Quote it once they've tried the sample.

## Sequence (per lead)

| Day | Step | Notes |
|---|---|---|
| 0 | Cold email (segment template + first line) | From hello@bambis.store. Plain text, no attachment, at most one link. |
| 4 | Follow-up in the same thread | Two lines, same offer. Skip anyone who replied. |
| 8 | Instagram DM from @bambis_store | Only if there was no reply and they have an IG handle. Mention the email. |
| 14 | Stop | Mark "no reply" and leave it alone for 90 days. |
| Sample +7 | Check-in | "Did the team get to try them?" Then send wholesale pricing. |

For local NJ leads (Englewood, Teaneck, Fort Lee, Edgewater, Hackensack, Ridgewood), walking in with a box usually beats email. Use the in-person script in the bambis-marketing skill's copy bank.

## Order of attack

**Week 1: tier A (10 leads), then tier B ranks 11–25.** Send about 10–15 a day. A new sending address that blasts 50 at once looks like spam to Gmail and Outlook.

Top 10:

1. **Purslane** (Brooklyn caterer): zero-waste, plastic-free caterer with a drop-off service. info@purslane.com
2. **Le Botaniste** (7 NYC shops): already uses compostable packaging, does office catering. catering@lebotaniste.us
3. **Springbone Kitchen** (Manhattan + DUMBO): catering normally goes out in compostable packaging. catering@springbone.com
4. **Pinch Food Design** (Chelsea caterer): has a zero-waste page that lists biodegradable serveware. info@pinchfooddesign.com
5. **Dobbin St** (Williamsburg venue): its sustainable bar package eliminates plastic. hello@dobbinst.com
6. **WG Caters** (Englewood): local catering kitchen on W Palisade Ave. info@wgcaters.com
7. **Parathas & Platters** (Englewood): halal boxed lunches, 10-box minimum, so every order needs cutlery.
8. **The Good Neighbor Juice Bar** (Englewood): organic vegan juice bar that gives back locally. tgnstore@goodneighborjuicebar.com
9. **Power Plant Kitchen / Boycemode** (Jersey City): all-plant-based office catering. info@boycemode.com
10. **Magic Mike's Smoked Meat** (Teaneck): BBQ truck doing private and corporate catering, 10 minutes away.

**Week 2:** ranks 26–50, plus follow-ups and DMs for week 1.
**Week 3+:** tier C in batches, starting with priority-4 leads and anyone you can visit in person.

**Referral angle:** Common Ground Compost (rank 11) advises event clients on what serviceware to buy. One yes there could send you many customers. It's worth a call, not just an email.

## What needs Jonathan

1. **Sending from hello@bambis.store.** Right now that address only forwards. To send from it, set up Gmail "Send mail as" or a Google Workspace / Shopify email mailbox, and make sure the bambis.store domain has SPF and DKIM records. Otherwise cold emails will land in spam. This is the blocker.
2. **Sample budget.** Landed cost is $4.30 per box. 50 samples is about $215 in product, plus shipping for anyone you can't drop off. Check the per-box rate on your shipping tool before committing. Dropping off at local NJ leads costs only time.
3. **Wholesale price sheet for replies.** Internal tiers (brand.md): $5.80/box at 5–24, $5.40 at 25–39, $5.20 at 40–79. Don't quote 100+ until supplier cost is renegotiated. Terms: new accounts pay 100% upfront.
4. **Update the wholesale PDF before sending it to anyone.** `Bambis_Wholesale_Info.pdf` lists a personal Gmail address and names you as the only founder. Swap in hello@bambis.store, and use the two-founder line so it matches the site.
5. **Wholesale page.** The repo has `site/wholesale.html`. Confirm it's live at bambis.store/wholesale.html, and if so add it as the one link in the email signature.
6. **Phone number** for the signature (optional, but replies go up when there's a real number).
7. **Tracking.** Add `status`, `sent_date`, `followup_date`, `dm_date` and `notes` columns to leads.csv (or copy it to a Google Sheet) as you go.

## Before sending: checks on the data

- Each personal first line is based on the business's own site, as researched on 2026-12-15. Open the `source_url` and check the line before sending. Two are softer: Choc O Pain's composting comes from a 2022 report, and Dimes' bowl counts may have changed.
- Some contacts are Gmail addresses or a named person's address (e.g. Orchard Grocer's sara@). Each one is published by the business on its own site as its contact. No emails were guessed.
- A few rows rest on weaker checks (city from a directory, site blocks automated access). They're marked in `personal_note`/`source_url` and mostly sit in tier C.
- Gaps: campus vendors and dining offices weren't researched (web search hit its usage limit), and there are only 11 food trucks. Fill those next time if wanted.
- One agent flagged a Montclair "Skip the Stuff" single-use ordinance as an angle for the six Montclair leads. It's unverified, so check the ordinance before mentioning it.

## Guardrails (from the brand skill)

- Claims limited to: 100% bamboo, no coatings, splinter-free / won't snap, no woody taste, composts in ~90 days, 10% of profits to panda conservation.
- No invented stats, no competitor or Amazon mentions, at most one exclamation point.
