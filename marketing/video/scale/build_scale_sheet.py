"""Bambi's utensil SCALE reference sheet (UGC Studio, 2026-12-17).

Upload scale-sheet.jpg (and scale-ref-hand.jpg) as the product/scale reference with EVERY
image or video generation that shows a utensil.

Truth sources:
- Jonathan's real photos of the fork in his hand: brand/base-model/fork-v2/src/fork-photo-{2,5,7}.jpg
- Master model: brand/base-model/fork-v2/fork.png; color-matched knife/spoon: site-v2/cut/
- Size: fork ~17 cm (about an adult hand, wrist crease to fingertips). BRAIN.md is the authority;
  change FORK_CM / KNIFE_CM / SPOON_CM here when Jonathan's measurements land, then re-run.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
MK = ROOT / "marketing"
OUT = Path(__file__).parent
FORK_CM, KNIFE_CM, SPOON_CM = 17.0, 17.0, 17.0   # all three pieces same length (pending exact numbers)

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
W, H = 2400, 3000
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
d.text((80, y0 + ph + 16), "1. REAL PHOTOS (the truth): the whole fork is about as long as the hand, wrist to fingertips.",
       font=font(38), fill=INK)
d.text((80, y0 + ph + 66), "Held in a fist, only the tines + head stick out the top and a short stub of handle at the bottom.",
       font=font(34, False), fill=INK)

# --- Panel 2: the three pieces at the same scale with a cm ruler -----------------------------
y1 = y0 + ph + 150
PX_PER_CM = 62                     # 17 cm -> 1054 px tall
def cut(path, cm):
    im = Image.open(path).convert("RGBA")
    h = int(cm * PX_PER_CM)
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)
pieces = [("FORK", cut(MK / "brand/base-model/fork-v2/fork.png", FORK_CM)),
          ("KNIFE", cut(MK / "site-v2/cut/knife.png", KNIFE_CM)),
          ("SPOON", cut(MK / "site-v2/cut/spoon.png", SPOON_CM))]
rx = 180
base = y1 + 40 + int(FORK_CM * PX_PER_CM)
# ruler
d.line([rx, base, rx, base - 18 * PX_PER_CM], fill=INK, width=5)
for cm in range(0, 19):
    yy = base - cm * PX_PER_CM
    d.line([rx - (40 if cm % 5 == 0 else 22), yy, rx, yy], fill=INK, width=4)
    if cm % 5 == 0 or cm == 17:
        d.text((rx - 150, yy - 24), f"{cm} cm", font=font(34), fill=RED if cm == 17 else INK)
x = rx + 90
for name, im in pieces:
    sheet.paste(im, (x, base - im.height), im)
    wcm = im.width / PX_PER_CM
    d.text((x + im.width // 2 - 60, base + 20), name, font=font(40), fill=INK)
    d.text((x + im.width // 2 - 90, base + 70), f"{im.height / PX_PER_CM:.0f} x {wcm:.1f} cm", font=font(30, False), fill=INK)
    x += im.width + 120
# hand outline proxy: a hand-length bar labelled
hx = x + 40
d.rectangle([hx, base - int(17.5 * PX_PER_CM), hx + 18, base], fill=BAMBOO)
d.text((hx + 36, base - int(17.5 * PX_PER_CM)), "adult hand,\nwrist crease\nto fingertip\n~17-19 cm", font=font(34), fill=INK)
d.text((hx + 36, base - int(9 * PX_PER_CM)), "fork head width\n~2.6 cm\n= about 2 fingers\nside by side", font=font(34), fill=INK)
d.text((hx + 36, base - int(3 * PX_PER_CM)), "thickness\n~2 mm, flat plank", font=font(34), fill=INK)

# --- Panel 3: rules ---------------------------------------------------------------------------
y2 = base + 150
rules = [
    "SIZE: fork, knife, spoon are each ~17 cm, the length of the hand. NEVER longer than the forearm-to-wrist of the person holding it.",
    "HEAD: fork head is short and about two fingers wide (~2.6 cm); 4 long pointed tines; tines are ~1/4 of the length.",
    "FLAT: thin flat plank (~2 mm), straight handle, rounded-square end, one bamboo node (knot) partway down the handle.",
    "COLOR: warm golden honey bamboo, fine straight parallel grain. Never pale/whitish, never dark brown or orange, never glossy.",
    "IN A FIST: only the head + 2-3 cm of neck show above the fingers; 1-2 cm of handle shows below the pinky.",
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
