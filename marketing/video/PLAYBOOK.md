# Bambi's Video Playbook — realistic AI product video

Short, practical. Written 2026-12-15 from current guides (Google Veo docs, Runway, Gemini blog) and X posts.

## The one rule
**Start from a real photo (image-to-video), never text-to-video.** The photo is frame 1; it locks the product's shape,
grain, box art and light. Text-only gets you a generic "bamboo fork" with round handles — not ours.
Runway's own guide: text-to-video takes 5–10 tries and still drifts; most realistic clips start from an image.

## Pick the right reference (`refs/`)
- Sharp, ≥1080 px, subject clearly separated from background, light with direction (window/side light, real shadows).
- Frame for the move: centered → push-in; off-center → pan/slide. Leave room around the product.
- Gemini outputs 16:9 and pads other ratios with black bars → crop/pad refs to 16:9 first (or 9:16 for ads where the tool supports it).
- Best refs: `box-01`, `box-02` (box + set), `set-01`, `fork-01/02`, `spoon-01`, `knife-01` (shows serration), `life-01/02` (food context).

## Prompt structure (write it like shot direction, not a scene description)
The image already supplies subject + style. The prompt describes **motion** only:

```
[Camera move] + [one small subject action] + [light/atmosphere] + [what must NOT change] + [audio]
```
Example:
> Starting from this exact photo. Slow, smooth dolly-in toward the bamboo fork, shallow depth of field.
> Soft morning window light drifts across the wood grain. The utensils keep their exact flat, squared
> handles and visible bamboo grain; the box and deer logo stay unchanged. No new objects, no text.
> Quiet room tone.

- **One action per clip.** Chained events → mush.
- Safest moves (least drift): slow push-in, slow orbit/arc of 15–30°, gentle lateral slide, rack focus, light sweep.
- Risky: hands picking items up, cutting food, pouring, fast moves, anything rotating the box (logo warps on the back side).
- Say what stays fixed ("exact same utensils, same box, same logo, no text appears").
- Add a lighting cue (golden hour, soft window light, overhead softbox) — light is what sells "real".

## What makes it look fake (check every clip, frame by frame)
1. **Product drift**: handles go round, tines change count (ours = 4 tines), knife loses serration, spoon bowl reshapes.
2. **Logo/text morph**: deer silhouette warps, "Bambi's" lettering melts. Trim before it happens or reject.
3. **Hands**: extra fingers, utensils passing through fingers, rubbery grip. Prefer no hands, or hands only at frame edges.
4. **Physics**: food that doesn't react, floating utensils, shadows that don't move with light.
5. **Over-smooth "AI sheen"**: too-perfect plastic-looking wood. Real grain + slight imperfections are good.
6. **Gemini watermark**: visible "Veo" mark bottom-right → crop it out only where Google's terms allow; otherwise leave it.
   (Clips also carry an invisible SynthID watermark — fine, we label them as product videos anyway.)

## Workflow
1. Pick ref → pad to 16:9 (or 9:16).
2. Generate 2–4 variations per ref with different camera moves.
3. Review frames (ffmpeg contact sheet every 0.5 s) against the real photo; keep only clips where the product matches.
4. Trim to the clean seconds (often the first 3–5 s before drift), mute, color-match lightly, export H.264.
5. Fallback that's 100% real: animated real photos (slow push-in/pan done in ffmpeg on the actual product shot).
   Zero drift, honest, and still motion. Mix these with Veo clips.

## Reference: the "2,400 ads for wooden spoons" format (X, @adamtaylorl, 2026-12-15)
Post: https://x.com/adamtaylorl/status/2132792802949923275 — an ad-strategy creator breaking down a wooden-utensil
brand's Meta creative (5-min 9:16 sample). What the format is:
- **Long, slow, cinematic AI "short film"** (minutes, not seconds), warm lived-in kitchens, film grain, natural window light,
  muted earthy grade. Looks like a documentary, not an ad.
- **Word-by-word centered captions** (white, small, mid-frame) narrating a story beat by beat ("next morning," … "his spoon down.").
- **Food close-ups do the selling**: a big pot of soup, the utensil resting in it, steam. The product is a prop in a life, not a hero shot.
- **Volume**: 2,400+ live variants — same body, many hooks/stories/settings, all sent to one product page.
- The page it lands on stacks claims (guarantee, lab tested, antimicrobial) beside a review count.

What we take vs. leave:
- TAKE: the cinematic, lived-in look (grain, window light, real kitchens, steam, food), slow pacing, word-by-word
  captions, food-first close-ups with our utensil in use, and the volume mindset (many hooks × same body).
- LEAVE: AI people as the storytellers. Their ads run on AI actors narrating a first-person "my husband…" story.
  For us that's an AI person presented as a real customer, which breaks our hard rules. Our version:
  no faces. Hands at the edge of frame at most, narration in the brand's own voice or second person
  ("Sunday soup. Bamboo spoon. Nothing tastes like wood."), clearly a product film.
- LEAVE: their claims (lifetime guarantee, antimicrobial, lab tested) — not ours.
- Our "story film" recipe: 4–8 Veo shots from real refs (soup pot + spoon, breakfast bowl, dinner plate, box on counter),
  each 3–5 s, graded warm + light grain in ffmpeg, captions one or two words at a time, end on the box. 20–45 s.

## Web export spec
`ffmpeg -i in.mp4 -an -vf "scale=960:-2,fps=24" -c:v libx264 -profile:v high -crf 26 -preset slow -pix_fmt yuv420p -movflags +faststart out.mp4`
Poster: `ffmpeg -ss 0.5 -i out.mp4 -frames:v 1 -q:v 4 out.jpg`. Target < 4 MB, 4–8 s, loop seamless if possible.

## Hard rules (brand)
- These are **product demos**. No AI person presented as a customer, no quotes, no ratings, no "I tried this".
- Claims allowed: 100% bamboo, no coatings, splinter-free, composts in ~90 days (commercial/home compost).
  Don't show anything beyond that (no dishwasher, no microwave, no "reusable forever", no cutting steak with ease if not true).
- Never mention Amazon or competitors.

## Quotas / tools (free only)
- Gemini (Veo) photo-to-video: daily cap (Pro ≈3/day, Ultra ≈5/day; free tier may be lower or none). Spend them on the best refs.
- Runway free: 125 credits (one-time) — only if the account already exists; no new accounts without asking.
- Codex / GPT-6.3 Astra: still frames (e.g. extend a ref to 16:9/9:16), never to invent product details.

## Sources
- Google, Best practices for Veo: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice
- Google, Veo prompt guide: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide
- Google blog, photo-to-video tips: https://blog.google/products/gemini/gemini-photo-to-video-tips/
- Runway, How to make realistic AI videos: https://runwayml.com/resources/tips-make-realistic-ai-videos
- Rocketship, AI ads that don't look like AI: https://www.rocketshiphq.com/ai-ads-that-dont-look-like-ai/
- Predis, Your AI video looks fake for five fixable reasons: https://predis.ai/resources/your-ai-video-looks-fake-for-five-fixable-reasons/
- X: Veo 3.1 + Nano Banana product-commercial prompt threads (structure: single product, surface, environment, light, motion)
