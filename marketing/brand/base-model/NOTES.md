# Base model redo: progress notes (stopped at usage cap)

## Done (commit 692a7fd, local only, nothing pushed)
- Gen images reverted from live pages (003e0d2, pushed, deploy confirmed).
- Base model v2 built from real phone originals and 1080 px Base Shots: cutouts/ (box-closed-3q, box-open-set, fork, spoon, knife), cream/ JPGs, base-model-sheet.jpg, SPEC.md (measured ratios plus the prompt constraint), README.md (sources). Sheet copy: side-session-notes/.../base-model-sheet-v2.jpg.
- Method: scratchpad venv with rembg, scikit-image, scipy. The final masks use chroma distance from the plain photo background (alpha ramp 5 to 14 or 6 to 16 on Lab a/b), hole fill, edge colour decontamination. Scripts are in the session scratchpad (extract.py, run3 to run5); build_sheet.py in this folder only rebuilds the sheet.

## Open items
1. Awaiting the user's approval of the v2 sheet.
2. Thickness is unmeasured: no edge or side photo exists. SPEC.md carries an estimate (about 1/4 to 1/5 of handle width, 2 to 3 mm), flagged as such. Ask for one edge-on fork photo next to a ruler or a calipers reading.
3. Utensil cutouts are only about 650 px long. Ask for a straight-overhead flat-lay on white paper for higher resolution (the fallback if v2 is judged too soft).
4. Absolute utensil length is unverified; do not state it in prompts.
5. Not yet done (waiting on approval): generate SCENES only in Gemini, composite the cutouts with matched light and shadow, or use the sheet as a strict reference and reject any take where the product differs. Follow marketing/video/INFLUENCER_PROMPT.md for the iPhone-realism look.
6. Optional: rectify the closed-box lid to a flat front-on view from IMG_1279 (real pixels, perspective warp).

## Resume
Re-run is not needed; cutouts are saved. Next step after approval is item 5. Check get_usage first; the cap was 50% of the 5-hour window and the window resets around 2026-12-16T01:30Z.
