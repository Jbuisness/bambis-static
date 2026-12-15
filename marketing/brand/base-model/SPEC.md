# Bambi's utensil spec (measured from real photos)

Paste the **Prompt constraint** block into every generation prompt. Numbers are measured on the real cutouts in `cutouts/` (top-down, straight-on; the ratios are what matter, not the pixels).

## Prompt constraint (copy/paste)
> Bamboo utensils are THIN, FLAT and LONG, never chunky: overall length is about 11 to 12 times the handle width (the handle is only about 8 to 9 percent of the length) and the pieces are only a few millimetres thick, like a wooden coffee stirrer or tongue depressor, not a spoon or fork with a rounded handle. Handles are flat, straight, and nearly constant in width, with squared-off, slightly rough ends and fine vertical bamboo grain. Colour is light honey / pale straw (about RGB 217, 185, 136, #D9B988), never orange, brown or grey. Fork: exactly 4 straight tines. Spoon: plain oval bowl, about twice the handle width at its widest, no rounded or tapered handle. Knife: blunt rounded tip, the serrated (scalloped) edge is on ONE side only, near the blade end, the other edge is straight. No logos or burn marks on the utensils.

## Measurements (px on the cutout)
| | Length | Widest (head) | Handle width | Length : handle | Head : handle | Handle % of length |
|---|---|---|---|---|---|---|
| Spoon | 608 | 122 (bowl, 15% from tip) | 54 | 11.3 : 1 | 2.3 : 1 | 8.9% |
| Fork | 641 | 95 (head, 27% from tip) | 54 | 11.9 : 1 | 1.8 : 1 | 8.4% |
| Knife | 694 | 86 (blade, 21% from tip) | 59 | 11.8 : 1 | 1.5 : 1 | 8.5% |

- The neck (40 to 55% down) is about the same width as the handle (46 to 49 px): no flare. Head, neck and handle read as one flat strip.
- The handle end is squared and cut flat (end width 58 to 72 px, a touch wider than mid-handle).
- Fork: 4 tines (counted from the mask). Knife: serration on one edge only. Spoon: plain oval bowl.
- All three are about the same length (fork about 1.05x the spoon, knife about 1.14x the spoon).
- Absolute length is NOT verified from these photos and the site copy gives no spec. Do not put a number in a prompt until someone measures with a ruler.

## Thickness: not measurable from the existing photos
Every photo is top-down; none shows an edge or side view, so the full length : handle : thickness ratio cannot be completed. What the photos do show (the thin crisp shadows, and the forks and knives standing on edge in the open box) is that these are thin sticks, not chunky. Use "about 1/4 to 1/5 of the handle width, roughly 2 to 3 mm" in prompts as an ESTIMATE until measured. To close the gap: one edge-on phone photo of a fork next to a ruler, or a calipers reading.

## Colour
- White-balanced against each photo's plain background (all were already within 1%).
- Pieces vary naturally (the spoon is slightly darker, the knife paler). Each cutout was gently matched to the group median so the set reads as one batch: about RGB(217, 185, 136) = #D9B988, light honey / straw.
- The open-box photo keeps its own colour (phone shot on grey; the utensils inside read a little paler from box shadow).

## Sources
Utensils: Base Shots 6 (spoons), 11 (forks), 8 (knives), 1080 px. Boxes: IMG_1279 (closed) and IMG_1263 (open), phone originals. Details in README.md.
