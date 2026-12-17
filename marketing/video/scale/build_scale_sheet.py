"""Bambi's utensil SCALE reference sheet (UGC Studio, 2026-12-17).

Upload scale-sheet.jpg (and scale-ref-hand.jpg) as the product/scale reference with EVERY
image or video generation that shows a utensil.

Truth sources:
- Jonathan's real photos of the fork in his hand: brand/base-model/fork-v2/src/fork-photo-{2,5,7}.jpg
- Master model: brand/base-model/fork-v2/fork.png; color-matched knife/spoon: site-v2/cut/
- Size: EXACT, from Jonathan 2026-12-17 (BRAIN.md): every utensil is 144 mm long, shorter than a
  woman's hand (wrist crease to fingertip ~17-18 cm), about the length of a smartphone; box 180 x 130 x 50.8 mm.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
MK = ROOT / "marketing"
OUT = Path(__file__).parent
FORK_CM, KNIFE_CM, SPOON_CM = 14.4, 14.4, 14.4   # exact, Jonathan 2026-12-17

def font(size, bold=True):
    for p in (["/System/Library/Fonts/Supplemental/Arial Black.ttf"] if bold else []) + [
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc"]:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default()

INK, CREAM, BAMBOO, RED = (20, 20, 20), (246, 241, 230), (201, 150, 72), (200, 40, 40)
W, H = 2400, 3120
sheet = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(sheet)
d.text((80, 60), "BAMBI'S UTENSILS: TRUE SIZE", font=font(96), fill=INK)
d.text((80, 180), "Every fork, knife and spoon in every frame must match this size and this honey-gold color.",
       font=font(40, False), fill=INK)

# --- Panel 1: real photos (truth) -------------------------------------------------------------
y0 = 270
srcs = ["fork-photo-7.jpg", "fork-photo-5.jpg", "fork-photo-2.jpg"]
pw = (W - 80 * 2 - 40 * 2) // 3
ph = int(pw * 4 / 3)
for i, s in enumerate(srcs):
    im = ImageOps.exif_transpose(Image.open(MK / "brand/base-model/fork-v2/src" / s)).convert("RGB")
    im = ImageOps.fit(im, (pw, ph), centering=(0.5, 0.6))
    x = 80 + i * (pw + 40)
    sheet.paste(im, (x, y0))
    d.rectangle([x, y0, x + pw, y0 + ph], outline=INK, width=4)
d.text((80, y0 + ph + 16), "1. REAL PHOTOS: in a fist, only the head + a little neck show above, a 1-2 cm stub below.",
       font=font(38), fill=INK)
d.text((80, y0 + ph + 66), "(Jonathan's hand, a man's hand. Each utensil is 144 mm: shorter than a woman's hand, about a phone.)",
       font=font(34, False), fill=INK)

# --- Panel 2: the three pieces at the same scale with a cm ruler -----------------------------
y1 = y0 + ph + 150
PX_PER_CM = 62
def cut(path, cm):
    im = Image.open(path).convert("RGBA")
    h = int(cm * PX_PER_CM)
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)
pieces = [("FORK", cut(MK / "brand/base-model/fork-v2/fork.png", FORK_CM)),
          ("KNIFE", cut(MK / "site-v2/cut/knife.png", KNIFE_CM)),
          ("SPOON", cut(MK / "site-v2/cut/spoon.png", SPOON_CM))]
rx = 180
base = y1 + 60 + int(17.6 * PX_PER_CM)
# ruler
d.line([rx, base, rx, base - 18 * PX_PER_CM], fill=INK, width=5)
for cm in range(0, 19):
    yy = base - cm * PX_PER_CM
    d.line([rx - (40 if cm % 5 == 0 else 22), yy, rx, yy], fill=INK, width=4)
    if cm % 5 == 0:
        d.text((rx - 150, yy - 24), f"{cm} cm", font=font(34), fill=INK)
x = rx + 90
for name, im in pieces:
    sheet.paste(im, (x, base - im.height), im)
    wcm = im.width / PX_PER_CM
    d.text((x + im.width // 2 - 60, base + 20), name, font=font(40), fill=INK)
    d.text((x + im.width // 2 - 90, base + 70), f"{im.height / PX_PER_CM:.1f} x {wcm:.1f} cm", font=font(30, False), fill=INK)
    x += im.width + 120
# hand outline proxy: a hand-length bar labelled
hx = x + 40
d.rectangle([hx, base - int(17.5 * PX_PER_CM), hx + 18, base], fill=(150, 150, 150))
d.rectangle([hx + 30, base - int(14.4 * PX_PER_CM), hx + 48, base], fill=BAMBOO)
d.line([rx, base - int(14.4 * PX_PER_CM), hx + 48, base - int(14.4 * PX_PER_CM)], fill=(200, 40, 40), width=3)
d.text((rx - 170, base - int(14.4 * PX_PER_CM) - 24), "14.4 cm", font=font(34), fill=(200, 40, 40))
d.text((hx + 66, base - int(17.5 * PX_PER_CM)), "grey: woman's hand,\nwrist to fingertip\n~17-18 cm\ngold: utensil 14.4 cm\n(~80% of the hand,\nabout a smartphone)", font=font(34), fill=INK)
d.text((hx + 66, base - int(8 * PX_PER_CM)), "fork head width\n~2.2 cm\n= about 2 fingers", font=font(34), fill=INK)
d.text((hx + 36, base - int(3 * PX_PER_CM)), "thickness\n~2 mm, flat plank", font=font(34), fill=INK)

# --- Panel 3: rules ---------------------------------------------------------------------------
y2 = base + 150
rules = [
    "SIZE: fork, knife, spoon are each 144 mm (Jonathan's measurement): shorter than the holder's hand, about a smartphone, ~80% of the 180 mm box.",
    "HEAD: fork head is short and about two fingers wide (~2.2 cm); 4 long pointed tines; tines are ~1/4 of the length.",
    "FLAT: thin flat plank (~2 mm), straight handle, rounded-square end, one bamboo node (knot) partway down the handle.",
    "COLOR: warm golden honey bamboo, fine straight parallel grain. Never pale/whitish, never dark brown or orange, never glossy.",
    "IN A FIST: the head sits just above the thumb; 1-2 cm of handle shows below the pinky. Laid on an open palm: heel of hand to the fingertip joints.",
    "WRONG (AI default): 1.3-1.5x too long, narrow head, round handle, chunky, extra tines. Reject those takes.",
]
for i, r in enumerate(rules):
    d.text((80, y2 + i * 62), "• " + r, font=font(31, False), fill=INK)
sheet.save(OUT / "scale-sheet.jpg", quality=90)

# --- single-image hand reference for generators (real photo, clean, no text) ------------------
im = ImageOps.exif_transpose(Image.open(MK / "brand/base-model/fork-v2/src/fork-photo-7.jpg")).convert("RGB")
im.save(OUT / "scale-ref-hand.jpg", quality=92)
# product-only strip (fork, knife, spoon at true relative scale on cream) for generators
strip = Image.new("RGB", (1600, 1400), (246, 241, 230))
x = 220
for name, p in pieces:
    q = p.resize((int(p.width * 1.15), int(p.height * 1.15)), Image.LANCZOS)
    strip.paste(q, (x, 130), q)
    x += q.width + 180
strip.save(OUT / "scale-ref-set.jpg", quality=92)
print("ok", (OUT / "scale-sheet.jpg"))
