# Bambi's video farm

A system, not one-off videos: generate a shot once, reuse it in many variants. `tools/farm.py` assembles daily variants with ffmpeg only (no Veo calls).

```bash
python3 tools/farm.py --date 2026-12-18 --n 24            # plan: farm/specs/<date>/, farm/plan-<date>.md
python3 tools/farm.py --date 2026-12-18 --n 24 --render   # render to out/farm/<date>/, check, log farm/scores.csv
```
(Needs Pillow. Rendering takes about 80 s per variant on this Mac, so 20 take about 25–30 min.)

## Pieces
- **library.json:** the hook clips and bodies. It's seeded from the approved real-footage batch (`specs3/`): 8 hook clips × 8 bodies = 56 hook-clip/body pairs. Add AI creator hook clips here with `"ai": true`.
- **Hook captions:** HOOK_BANK.md h01–h56, plus the exact line "We've already replaced 110,000 plastic utensils with bamboo." Price hooks (h57–h66) stay off until prices are checked on the live site. 110,000 rows worded differently are skipped. A hook isn't reused within 2 days (`used.csv`).
- **Fit rules:** a hook is only paired with footage that shows what it promises. Story, test, soup, ice cream, cake, picnic, beach, lunchbox and office hooks stay off until a body with that hook id in its `fits` list exists. The lid hook needs the real lid clip, and occasion hooks need the counts body.
- **End card:** the same every time: `out/ready/endcard.png`.
- **Hard checks per variant:**
  - Encoding is 1080x1920 H.264, 10–20 s, under 30 MB.
  - No banned words, the 110,000 wording is exact, and the hook is 3 lines at most.
  - AI variants are marked "review" and never auto-shipped.
- **scores.csv:** one row per variant with auto-estimated scores. Realism and accuracy are fixed by source (real = 9/10, AI = needs a human pass), so a human should still watch the first few of each new hook clip.
- **ROSTER.md:** the recurring AI creators and their shot list.

## Capacity per day
| Input | Limit | Output |
|---|---|---|
| ffmpeg assembly | ~45 variants/hour of Mac time | not the bottleneck |
| Fresh hook captions | 30 fit the real-footage library (21 need footage we don't have, 10 are price hooks); 2-day cooldown | about 15 fresh hooks a day now; 18 on day 1 |
| Hook-clip × body pairs | 8 × 8 real now (56 pairs) | 20+ distinct variants a day from real footage alone |
| Veo (Gemini Pro, in browser) | observed: blocked after about 5–6 clips on Dec 15 ("limit resets" next day); 4 clips on Dec 17 without a block | plan on **3–5 new 10 s clips a day**, each giving 1–2 hook cuts (only 0–2 s of a closed box is needed) |
| Gemini images (character frames) | a capacity refusal now and then, Redo works | a new creator's reference frame in about 1–2 min |

So: **about 15–18 variants a day are possible now** from the real library, with no Veo. 20+ needs either reusing a hook on a second body the same day (allowed, but test it) or new bodies that unlock the 21 footage-gated hooks (story, taste test, picnic, lunchbox, cake: see `NEEDS_FOOTAGE` in tools/farm.py). Each day of Veo adds 3–5 AI creator hook clips, roughly +25–40 new hook-clip/body pairs a day. AI-hook variants need the AI label and a human look.

## Not done yet
- AI hook clips for C1/C2/C4–C7 (C3 has one candidate). Utensil and eating shots wait for the new utensil model.
- Per-platform caption text is still in out/ready/POSTING.md for the launch 8. Farm variants reuse the hook as the post caption; add `--captions` output when posting volume starts.
