"""Product-gallery slides for the v2 site (Woodsen-style, Bambi's black + beige).

Run with the scratchpad venv python (needs PIL, numpy, scipy):
  python make_slides.py  -> slides/*.jpg (1200x1500) and site/assets/img/v2/*.jpg
Only verified claims from BRAND.md go on slides.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance
from scipy import ndimage as ndi

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
IMG = ROOT / "site/assets/img"
BASE = ROOT / "marketing/brand/base-model"
OUT = HERE / "slides"
WEB = ROOT / "site/assets/img/v2"
OUT.mkdir(exist_ok=True); WEB.mkdir(parents=True, exist_ok=True)
FONTS = ROOT / "site/assets/fonts"
BOLD = str(next(FONTS.glob("dmsans_n7-*.woff2")))
REG = str(next(FONTS.glob("dmsans_n4-*.woff2")))

W, H = 1200, 1500
INK = (20, 18, 16); SAND = (237, 228, 211); CREAM = (246, 241, 231)
BAMBOO = (217, 185, 135); MUTE = (128, 117, 100); WHITE = (250, 247, 240)
RNG = np.random.default_rng(7)


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def cut(name):
    return Image.open(HERE / "cut" / f"{name}.png").convert("RGBA")


def fit(im, h=None, w=None):
    im = im.copy()
    if h: im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    return im


def shadow(canvas, im, xy, blur=28, off=(18, 26), alpha=90):
    a = im.split()[3].point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(a)
    pad = blur * 3
    layer = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    layer.paste(sh, (pad, pad)); layer = layer.filter(ImageFilter.GaussianBlur(blur))
    canvas.alpha_composite(layer, (xy[0] - pad + off[0], xy[1] - pad + off[1]))
    canvas.alpha_composite(im, xy)


def text(d, xy, s, size, fill, bold=True, anchor="la", spacing=10):
    d.multiline_text(xy, s, font=font(size, bold), fill=fill, anchor=anchor, spacing=spacing,
                     align="center" if anchor[0] == "m" else "left")


def cover(path, size):
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, size, Image.LANCZOS, centering=(0.5, 0.5))


def deer(h, fill):
    src = Image.open(IMG / "Bambis_product_shots_7.png").convert("RGBA")
    a = np.asarray(src).astype(float); lum = a[..., :3].mean(-1)
    m = ((lum < 90) & (a[..., 3] > 128)).astype("uint8") * 255
    al = Image.fromarray(m); bb = al.getbbox(); al = al.crop(bb)
    im = Image.new("RGBA", al.size, fill + (255,)); im.putalpha(al)
    return fit(im, h=h)


def save(c, name):
    c = c.convert("RGB")
    c.save(OUT / f"{name}.jpg", quality=90)
    c.resize((900, 1125), Image.LANCZOS).save(WEB / f"{name}.jpg", quality=84, optimize=True, progressive=True)
    print("slide", name)


# 1 · the lineup ------------------------------------------------------------
def s1():
    c = Image.new("RGBA", (W, H), INK + (255,)); d = ImageDraw.Draw(c)
    text(d, (W // 2, 120), "One box. 100 pieces.", 64, WHITE, anchor="ma")
    text(d, (W // 2, 205), "100% bamboo, sanded smooth.", 34, BAMBOO, bold=False, anchor="ma")
    names = ["fork", "knife", "spoon"]; xs = [300, 600, 900]
    for n, x in zip(names, xs):
        u = fit(cut(n), h=1000)
        shadow(c, u, (x - u.width // 2, 330), blur=30, off=(0, 24), alpha=160)
        text(d, (x, 1360), n.capitalize(), 38, WHITE, anchor="ma")
    save(c, "01-lineup")


# 2 · what's in the box -----------------------------------------------------
def s2():
    c = Image.new("RGBA", (W, H), SAND + (255,)); d = ImageDraw.Draw(c)
    text(d, (90, 110), "The Set", 76, INK)
    text(d, (90, 205), "Everything for the party,\nin one box.", 38, MUTE, bold=False)
    box = Image.open(BASE / "cutouts/box-open-set.png").convert("RGBA"); box = fit(box, h=1140)
    shadow(c, box, (W - box.width - 80, 330), alpha=110)
    rows = [("50", "forks"), ("25", "knives"), ("25", "spoons")]
    y = 520
    for num, lab in rows:
        text(d, (90, y), num, 120, INK); text(d, (90, y + 135), lab, 36, MUTE, bold=False); y += 250
    text(d, (90, 1330), "Or 100 of one kind.", 34, INK, bold=False)
    save(c, "02-the-set")


# helpers for comparison forks ---------------------------------------------
def plastic_fork(h):
    f = fit(cut("fork"), h=h); a = np.asarray(f).astype(float)
    lum = a[..., :3].mean(-1, keepdims=True) / 255
    base = 200 + 45 * (lum - lum.mean()) * 3  # flat, glossy white plastic
    rgb = np.repeat(base, 3, -1)
    rgb[..., 2] += 6  # cold
    # yellowed grime streaks + residue blotches
    hgt, wid = a.shape[:2]
    noise = ndi.gaussian_filter(RNG.random((hgt, wid)), 9)
    noise = (noise - noise.min()) / (noise.max() - noise.min())
    stain = np.clip((noise - 0.42) * 2.6, 0, 1)[..., None]
    rgb = rgb * (1 - stain) + np.array([138, 124, 84]) * stain
    rgb = rgb * .9 + np.array([120, 118, 110]) * .1
    scratch = np.zeros((hgt, wid))
    for _ in range(70):
        y0, x0 = RNG.integers(0, hgt), RNG.integers(0, wid); L = RNG.integers(20, 90); ang = RNG.normal(1.45, .25)
        for t in range(L):
            yy, xx = int(y0 + t * np.sin(ang)), int(x0 + t * np.cos(ang))
            if 0 <= yy < hgt and 0 <= xx < wid: scratch[yy, xx] = 1
    rgb -= ndi.gaussian_filter(scratch, .7)[..., None] * 70
    # gloss highlight down the left side
    xs = np.linspace(0, 1, wid)[None, :, None]
    rgb += 40 * np.exp(-((xs - .3) / .07) ** 2)
    out = np.dstack([np.clip(rgb, 0, 255), a[..., 3:]]).astype("uint8")
    # chipped tines: knock random bites out of the alpha near the top
    al = out[..., 3].copy()
    for _ in range(14):
        y0 = RNG.integers(0, int(hgt * .3)); x0 = RNG.integers(0, wid); r = RNG.integers(4, 11)
        yy, xx = np.ogrid[:hgt, :wid]; al[(yy - y0) ** 2 + (xx - x0) ** 2 < r * r] = 0
    out[..., 3] = al
    return Image.fromarray(out, "RGBA")


def microplastics(c, box, n=900):
    d = ImageDraw.Draw(c, "RGBA"); x0, y0, x1, y1 = box
    cols = [(235, 235, 232), (210, 208, 200), (190, 182, 150), (170, 170, 168), (225, 220, 190), (140, 150, 160)]
    for _ in range(n):
        cx = (x0 + x1) / 2
        x, y = RNG.normal(cx, (x1 - x0) / 3.2), RNG.uniform(y0, y1); r = RNG.gamma(1.3, 2.4) + .8
        if not x0 < x < x1: continue
        pts = [(x + r * np.cos(t) * RNG.uniform(.5, 1.3), y + r * np.sin(t) * RNG.uniform(.5, 1.3))
               for t in np.linspace(0, 2 * np.pi, RNG.integers(3, 6), endpoint=False)]
        col = cols[RNG.integers(len(cols))]; d.polygon(pts, fill=col + (int(RNG.uniform(110, 230)),))


def wood_fork(h):
    """Cheap birch-style wooden fork, deliberately ugly: blotchy grey-brown stain, cracks,
    fuzzy fibrous edges, chipped tines, big splinters and dirty water marks."""
    f = fit(cut("fork"), h=h); a = np.asarray(f).astype(float); hgt, wid = a.shape[:2]
    R = np.random.default_rng(11)
    grain = ndi.gaussian_filter(R.random((hgt, wid)), (60, .8)); grain = (grain - grain.min()) / np.ptp(grain)
    blot = ndi.gaussian_filter(R.random((hgt, wid)), 18); blot = (blot - blot.min()) / np.ptp(blot)
    blot2 = ndi.gaussian_filter(R.random((hgt, wid)), 6); blot2 = (blot2 - blot2.min()) / np.ptp(blot2)
    base = np.array([150, 118, 82]) * (0.7 + .45 * grain[..., None])
    grey = np.array([112, 102, 88])
    k = np.clip((blot - .45) * 2.5, 0, 1)[..., None]           # grey, washed-out patches
    base = base * (1 - k) + grey * k
    stain = np.clip((blot2 - .62) * 4, 0, 1)[..., None]         # dark water/food stains
    base = base * (1 - .55 * stain)
    fuzz = ndi.gaussian_filter(R.normal(0, 1, (hgt, wid)), .6) * 14  # raised, furry fibres
    base += fuzz[..., None]
    al = a[..., 3].copy()
    inside = al > 128
    # fuzzy, torn edges: random bites along the outline
    edge = inside & ~ndi.binary_erosion(inside, iterations=5)
    al[edge & (R.random((hgt, wid)) < .55)] = 0
    for _ in range(40):
        ys, xs = np.where(edge); j = R.integers(len(ys)); r = R.integers(3, 9)
        yy, xx = np.ogrid[:hgt, :wid]; al[(yy - ys[j]) ** 2 + (xx - xs[j]) ** 2 < r * r] = 0
    # chipped / snapped tine tips
    top = np.where(inside.any(1))[0].min()
    for _ in range(3):
        cx = R.integers(0, wid); al[top:top + R.integers(25, 70), max(0, cx - 14):cx + 14] = 0
    img = np.dstack([np.clip(base, 0, 255), al]).astype("uint8")
    im = Image.fromarray(img, "RGBA"); d = ImageDraw.Draw(im)
    # cracks running with the grain
    for _ in range(7):
        x = R.uniform(wid * .3, wid * .7); y = R.uniform(hgt * .25, hgt * .85); L = R.uniform(60, 220)
        pts = [(x, y)]
        for t in range(12):
            x += R.normal(0, 1.8); y += L / 12; pts.append((x, y))
        d.line(pts, fill=(52, 38, 26, 255), width=int(R.integers(2, 4)))
    # splinters peeling off both sides
    alpha_np = np.asarray(im)[..., 3]
    for _ in range(22):
        side = R.choice([0, 1]); y = int(R.integers(int(hgt * .08), int(hgt * .92)))
        row = np.where(alpha_np[y] > 128)[0]
        if not len(row): continue
        x = row[0] if side == 0 else row[-1]; dx = -1 if side == 0 else 1
        L = R.integers(50, 130); w = R.uniform(3, 7)
        d.polygon([(x, y), (x + dx * L * .35, y - L), (x + dx * (L * .35 + w), y - L + 4), (x + dx * w, y - 4)],
                  fill=(122, 94, 64, 255), outline=(70, 52, 36, 255))
    return im


def label_block(d, x, y, title, lines, good, dark):
    col = WHITE if dark else INK
    text(d, (x, y), title, 46, col, anchor="ma")
    yy = y + 84
    for ln in lines:
        mark = "✓" if good else "✕"
        f = font(31, False); tw = d.textlength(f"{mark}  {ln}", font=f)
        d.text((x - tw / 2, yy), mark, font=font(31), fill=(BAMBOO if good else (214, 96, 80)))
        d.text((x - tw / 2 + d.textlength(mark + "  ", font=f), yy), ln, font=f, fill=col)
        yy += 54


# 3 · bamboo vs plastic ------------------------------------------------------
def s3():
    c = Image.new("RGBA", (W, H), INK + (255,))
    left = np.zeros((H, W // 2, 3)) + np.array([52, 50, 46])
    left += ndi.gaussian_filter(RNG.normal(0, 30, (H, W // 2)), 2)[..., None]
    c.paste(Image.fromarray(np.clip(left, 0, 255).astype("uint8")), (0, 0))
    c.paste(Image.new("RGB", (W // 2, H), SAND), (W // 2, 0))
    pf = plastic_fork(960); shadow(c, pf, (300 - pf.width // 2, 300), alpha=170)
    microplastics(c, (40, 260, W // 2 - 30, 1300), n=700)
    bf = fit(cut("fork"), h=960); shadow(c, bf, (900 - bf.width // 2, 300), alpha=110)
    d = ImageDraw.Draw(c)
    d.rectangle((W // 2 - 1, 180, W // 2 + 1, H - 40), fill=(90, 84, 76))
    label_block(d, 300, 1300, "Plastic", ["Made from oil", "Up to 500 years"], False, True)
    label_block(d, 900, 1300, "Bambi’s", ["100% bamboo", "Composts in ~90 days"], True, False)
    # title band sits on both halves, repaint right half title in ink
    band = Image.new("RGBA", (W // 2, 180), SAND + (255,)); c.alpha_composite(band, (W // 2, 0))
    d = ImageDraw.Draw(c)
    d.text((W // 2 - 8, 80), "Plastic  vs", font=font(60), fill=WHITE, anchor="ra")
    d.text((W // 2 + 8, 80), "Bambi’s", font=font(60), fill=INK, anchor="la")
    save(c, "03-vs-plastic")


# 4 · bamboo vs wood ---------------------------------------------------------
def s4():
    c = Image.new("RGBA", (W, H), CREAM + (255,))
    c.paste(Image.new("RGB", (W // 2, H), (226, 216, 198)), (0, 0))
    wf = wood_fork(960); shadow(c, wf, (300 - wf.width // 2, 300), alpha=110)
    bf = fit(cut("fork"), h=960); shadow(c, bf, (900 - bf.width // 2, 300), alpha=110)
    d = ImageDraw.Draw(c)
    d.text((W // 2 - 8, 80), "Wood  vs", font=font(60), fill=MUTE, anchor="ra")
    d.text((W // 2 + 8, 80), "Bambi’s", font=font(60), fill=INK, anchor="la")
    d.rectangle((W // 2 - 1, 180, W // 2 + 1, H - 40), fill=(200, 188, 168))
    label_block(d, 300, 1300, "Cheap wood", ["Woody aftertaste", "Splinters and cracks"], False, False)
    label_block(d, 900, 1300, "Bambi’s", ["No woody taste", "Sanded smooth"], True, False)
    save(c, "04-vs-wood")


# 5 · what's not in it (icon list beside the macro) ---------------------------
def s5():
    c = Image.new("RGBA", (W, H), SAND + (255,)); d = ImageDraw.Draw(c)
    sp = fit(cut("fork"), h=1340)
    shadow(c, sp, (W - sp.width - 150, 80), alpha=110)
    text(d, (80, 110), "Just\nbamboo.", 92, INK, spacing=4)
    items = ["No coatings", "No bioplastic", "No woody taste", "Splinter-free"]
    y = 520
    for it in items:
        d.ellipse((80, y, 150, y + 70), outline=INK, width=4)
        d.line((98, y + 36, 112, y + 50, 133, y + 22), fill=INK, width=5, joint="curve")
        text(d, (180, y + 12), it, 40, INK); y += 140
    text(d, (80, 1300), "Nothing between you\nand your food.", 32, MUTE, bold=False)
    save(c, "05-just-bamboo")


# 6 · 110,000 ------------------------------------------------------------------
def s6():
    c = Image.new("RGBA", (W, H), SAND + (255,))
    parts = [cut(n) for n in ("fork", "knife", "spoon")]
    for i in range(150):
        u = fit(parts[i % 3], h=int(RNG.uniform(380, 520)))
        u = u.rotate(RNG.uniform(0, 360), expand=True, resample=Image.BICUBIC)
        x = int(RNG.uniform(-150, W - 100)); y = int(H - 560 + abs(RNG.normal(0, 1)) * 160 + RNG.uniform(-40, 200))
        shadow(c, u, (x, y), blur=10, off=(4, 8), alpha=70)
    d = ImageDraw.Draw(c)
    text(d, (W // 2, 200), "110,000", 200, (150, 108, 48), anchor="ma")
    text(d, (W // 2, 450), "plastic utensils\nalready replaced\nwith bamboo.", 64, INK, anchor="ma", spacing=14)
    save(c, "06-110k")


# 7 · in use -----------------------------------------------------------------
def s7():
    c = cover(IMG / "bambis-hero.jpg", (W, H)).convert("RGBA")
    grad = Image.linear_gradient("L").resize((W, 520)).point(lambda v: int(v * .8))
    shade = Image.new("RGBA", (W, 520), INK + (255,)); shade.putalpha(grad)
    c.alpha_composite(shade, (0, H - 520)); d = ImageDraw.Draw(c)
    text(d, (80, H - 270), "Tastes like nothing.", 70, WHITE)
    text(d, (80, H - 175), "Just your food.", 46, BAMBOO, bold=False)
    save(c, "07-in-use")


if __name__ == "__main__":
    for f in (s1, s2, s3, s4, s5, s6, s7):
        f()
