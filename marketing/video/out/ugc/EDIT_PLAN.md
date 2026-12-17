# UGC test videos: scripts, captions, edit plan (2026-12-17)

When Jonathan says yes to downloads, save each Flow clip to `out/ugc/raw/` under the name in the "raw file" column, then run:

```bash
cd marketing/video && for s in out/ugc/specs/*.json; do python tools/ugc_cut.py $s; done
```
(Use any Python that has Pillow. System python3 doesn't have it.) The cut points below were read from Flow previews. Re-time `ss`/`to` and the caption `t0`/`t1` against the real audio before rendering; that takes about 2 minutes per video.

Shared rules for all five:
- 9:16, 1080x1920, VO is the creator's own Veo voice (no TTS).
- No end card.
- AI label ON when posting.
- Captions are 1–6 words, white pill or white-with-black-outline, centered at ~61% height, inside the safe zone.
- Music: none baked in. The voice carries it. At posting, add a quiet sound from TikTok's Commercial Music Library / Reels audio at 10–15% so it reads native. The mood for each video is listed below.

---

## V1 · Hosting (F1 "party POV") · ~13 s · spec `specs/v1-hosting.json`
Creator: Latina woman ~45, denim shirt, kid's birthday table, string lights.

| t | Shot (raw file) | VO (spoken in clip) | Caption |
|---|---|---|---|
| 0–4.8 | **V1-A** selfie, fork wiggle (`v1a.mp4`, the **re-render** with the 144 mm fork) | "Twenty kids. One cake. And not a single plastic fork." | 0–2.2 **20 kids. 1 cake.** · 2.2–4.8 **0 plastic forks.** |
| 4.8–5.8 | Still punch-in: open box with deer (`stills/cut-party-box.jpg`), room audio from A | (laugh / party chatter) | **100 pieces. 1 box.** |
| 5.8–13.1 | **V1-B** laying utensils on plates (`v1b.mp4`, 0.3–7.6) | "One box, a hundred pieces. Fifty forks, twenty-five knives, twenty-five spoons." | 6.4–10 **50 forks · 25 knives · 25 spoons** · 10.2–13.1 **100% bamboo. No coatings.** |

Hook: she is talking and moving in frame 1, and the "20 kids" number is the stop. Music mood: upbeat, light party pop.

## V2 · Plastic vs Bambi's (F2 "reaction") · ~9.6 s · spec `specs/v2-plastic.json`
Creator: woman ~33, mustard sweater, backyard cookout.

| t | Shot (raw file) | VO | Caption |
|---|---|---|---|
| 0–1.6 | Still punch-in: snapped white plastic fork in potato salad (`stills/cut-plastic-snap.jpg`). Audio is borrowed from a failed snap clip (`v2snap.mp4`, the part where she says the line) | "Every. Single. Cookout." | **Every. Single. Cookout.** |
| 1.6–9.6 | **V2 bite clip**: bamboo fork, bite, line (`v2bite.mp4`, 0–8) | "Bamboo. About ninety days in compost. Plastic? Up to five hundred years." | 1.8–4.6 **Bamboo: ~90 days in compost** · 4.6–7.2 **Plastic: up to 500 years** · 7.2–9.6 **Sturdy. Smooth. 100% bamboo.** |

Why a still: Veo 3.1 Lite won't break a fork (two tries, and it "heals" the plastic). The gross snapped still plus a hard cut reads as the snap. If the snap-clip audio has no clean line, use the bite clip's first 1.6 s of room tone and let the caption carry it. Music mood: sarcastic, deadpan beat.

## V3 · Cheap wood vs Bambi's (F3 "side-by-side test") · ~14 s · spec `specs/v3-wood.json`
Creator: South Asian woman ~38, rust dress, kitchen.

| t | Shot (raw file) | VO | Caption |
|---|---|---|---|
| 0–1.3 | **Hook** still punch-in: splintering pale fork scratching a thumb next to the smooth honey fork (`stills/cut-wood-splinter.jpg`) | (room tone from L's end) | **Cheap wood forks do THIS** |
| 1.3–9.1 | **Clip L**: pale cheap fork vs honey Bambi's fork (`v3l.mp4`) | "Cheap wooden fork. Splinters." / "Bambi's. Sanded smooth." | 1.3–4.7 **Cheap wood fork = splinters** · 4.7–9.1 **Bambi's: sanded smooth** |
| 9.1–14.1 | **V3 bite** (`v3bite.mp4`, 0–5) | "And no woody taste." | 9.3–11.6 **No woody taste.** · 11.6–14.1 **100% bamboo. No coatings.** |

Note: L has a slight wobble at ~1.5 s. If it shows at full res, start L at 1.7 s and open on the still instead. Music mood: "satisfying test" lo-fi.

## V4 · Taste reaction (F4) · ~10.2 s · spec `specs/v4-taste.json`
Creator: auburn woman ~40, grey sweatshirt, kitchen, ice-cream pint.

| t | Shot (raw file) | VO | Caption |
|---|---|---|---|
| 0–8.0 | **Clip M**: upright spoon, skeptical, then a bite (`v4m.mp4`) | "Wooden spoon plus ice cream equals popsicle stick. Let's see." … "Huh. It just tastes like ice cream." | 0–3 **Wood spoon + ice cream = popsicle stick?** · 5.4–8 **"It just tastes like ice cream."** |
| 8.0–10.2 | Still punch-in: spoon in the pint (`stills/cut-icecream-spoon.jpg`), tail audio from M | (room tone) | **No woody taste. 100% bamboo.** |

Taste is allowed with the AI label on. She reacts to the taste and makes no "I've used these" claim. Music mood: none, or a soft "huh" sting.

## V5 · Storytime "110,000 replaced" (F5, third person) · ~23 s · spec `specs/v5-storytime.json`
Creator: Black woman ~42, cream cable-knit sweater, parked car, holds a Bambi's fork upright.

| t | Shot (raw file) | VO | Caption |
|---|---|---|---|
| 0–8.0 | **Car 1** (`v5c1.mp4`) | "Okay, so. Two friends, right out of high school. One of them is on a family trip to Japan, and his uncle won't stop talking about his bamboo toothbrush." | 0–2.4 **How 2 friends replaced 110,000 plastic utensils** (hook) · 2.4–5.4 **Right out of high school. Japan trip.** · 5.4–8 **Uncle's bamboo toothbrush.** |
| 8.0–15.8 | **Car 2** (`v5c2.mp4`, 0.2–8) | "Same day, he's eating with a plastic fork. And he thinks: if a toothbrush can be bamboo... why not a fork?" | 8–11 **Same day: a plastic fork.** · 12.4–15.8 **Why not a bamboo fork?** |
| 15.8–23.1 | **Car 3** (`v5c3.mp4`, 0.2–7.5; drops the last 0.5 s where the hand ghosts) | "So they made one. Bambi's has already replaced a hundred and ten thousand plastic utensils with bamboo." | 15.8–18.4 **So they made one.** · 18.4–23.1 **110,000 plastic utensils replaced with bamboo** |

The founders are told in the third person ("they"), so the creator presents the story and doesn't claim it. The claim wording matches BRAND.md. Music mood: soft acoustic "storytime" bed.

---

## Flow clip → raw file map (find them in the grid with the Videos filter)
| raw file | Flow clip |
|---|---|
| v1a.mp4 | Newest denim-shirt selfie (made 2026-12-17 from the 144 mm remake still, left image) |
| v1b.mp4 | Denim shirt laying utensils on plates at the party table |
| v2snap.mp4 | Mustard sweater with the white plastic fork that won't snap (audio only) |
| v2bite.mp4 | Mustard sweater, bamboo fork, "ninety days in compost" line |
| v3l.mp4 | Rust dress, pale fork + honey fork, newest take |
| v3bite.mp4 | Rust dress bite, "And no woody taste." |
| v4m.mp4 | Auburn / grey sweatshirt, spoon UPRIGHT, newest take |
| v5c1–3.mp4 | Cream sweater in the car, three parts in story order |
