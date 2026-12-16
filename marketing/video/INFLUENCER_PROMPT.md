# AI influencer prompt framework (from Jonathan, 2026-12-15)

Use this for every AI creator image/first frame. Output a JSON object per shot, then feed `full_prompt_string` (+ the approved product base model as reference) to Gemini/Veo.

Rules:
- iPhone 16/17 Pro Max look only: 24mm main (f/1.78), 13mm ultra wide, or 77mm tele. Apple ProRAW color, Deep Fusion detail, Smart HDR, portrait-mode bokeh.
- "Plandid" influencer vibe: natural window light, golden hour, or hard flash at night. Vertical 9:16, selfie or POV framing.
- Imperfection = realism: digital noise (not film grain), real skin texture, slightly blown highlights, snapshot framing, light motion blur.
- If the scene brief is vague, invent the missing environment, lighting and styling details.
- Product: must match the APPROVED base model in `marketing/brand/base-model/` exactly (box, deer, utensils). Never let the generator redesign the box.
- Demo only: creators show/open/use the product; no first-person customer claims.

Schema:
```json
{
  "meta_data": {"style": "iPhone Pro Max Photography", "aspect_ratio": "9:16"},
  "prompt_components": {
    "subject": "person, styling, pose (mirror selfie, 0.5x angle, POV...)",
    "environment": "background, location, social setting",
    "lighting": "Smart HDR natural source or direct flash",
    "camera_gear": "iPhone 16 Pro Max, Main Camera 24mm f/1.78 | Ultra Wide 13mm",
    "processing": "Apple ProRAW, Deep Fusion, Shot on iPhone",
    "imperfections": "digital noise, motion blur, authentic skin texture, screen reflection if mirror"
  },
  "full_prompt_string": "combined comma-separated prompt",
  "negative_prompt": "standard negatives + professional camera, DSLR, bokeh balls, anamorphic, cinema lighting, studio lighting"
}
```
