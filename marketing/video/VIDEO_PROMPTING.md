# Video prompting rules (summarized from a Seedance 2.0 guide Jonathan shared, 2026-12-15; apply in Gemini/Veo too)

Order every video prompt in 5 layers: **subject → action → camera → style → constraints**.

1. **Subject**: specific identity markers (age range, hair, outfit fabric, accessories, skin texture). One subject per shot is safest.
2. **Action**: present tense, ONE primary movement, written as a direction ("she lifts the lid and tilts the box toward camera"), not a mood. Separate subject motion from camera motion ("she turns; camera holds fixed framing").
3. **Camera**: one movement per shot, described by rhythm (slow, gentle, handheld, locked-off, slow push-in). No f-stops/ISO. For two moves, sequence them ("start: slow push-in, then: gentle pan right for the last 2 s").
4. **Style**: lighting matters most (golden hour, soft window light, motivated practical light, overcast diffuse). For our UGC look use the iPhone framework in INFLUENCER_PROMPT.md rather than "cinematic 35mm".
5. **Constraints** (positive phrasing): avoid jitter, avoid bent limbs, avoid identity drift, avoid temporal flicker, no distortion, maintain face consistency, keep the product shape and print identical to the reference. Suffix: "sharp clarity, natural colors, stable picture, no blur, no ghosting, no flickering".

Avoid: "fast" (unqualified), "cinematic" alone, "epic/amazing/stunning", "lots of movement", "glow/glimmer/glints".

Extras: time-coded shots in one prompt ([0-3s] ... [3-7s] ...); first-frame/last-frame interpolation; tag every reference image with an explicit role (character ref, product ref, environment ref).
Iteration: 2–3 baselines, then change ONE variable per pass; keep the best.
