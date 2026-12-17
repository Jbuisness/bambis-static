"""Hero, bundle and founder images for the v2 site. Reuses helpers from make_slides."""
from make_slides import *

def hero():
    for name, (w, h), hh, gap in (("hero", (1400, 1100), 980, 300), ("hero-m", (900, 820), 720, 210)):
        c = Image.new("RGBA", (w, h), INK + (255,))
        for i, (n, ang) in enumerate((("fork", 9), ("knife", 0), ("spoon", -9))):
            u = fit(cut(n), h=hh).rotate(ang, expand=True, resample=Image.BICUBIC)
            x = w // 2 + (i - 1) * gap - u.width // 2; y = (h - u.height) // 2 + (abs(i - 1) * 30)
            shadow(c, u, (x, y), blur=34, off=(0, 30), alpha=190)
        c.convert("RGB").save(WEB / f"{name}.jpg", quality=86, optimize=True, progressive=True); print(name)

def bundles():
    box = Image.open(BASE / "cutouts/box-closed-3q.png").convert("RGBA"); box = fit(box, w=300)
    for n in (1, 2, 3):
        c = Image.new("RGBA", (460, 760), (0, 0, 0, 0))
        for k in range(n):
            y = 760 - box.height - 30 - k * int(box.height * .5)
            x = 60 + (k % 2) * 30 - (n == 1) * 0
            shadow(c, box, (x, y), blur=10, off=(4, 8), alpha=80)
        c = c.crop(c.getbbox()); c.thumbnail((360, 360))
        c.save(WEB / f"bundle-{n}.png", optimize=True); print("bundle", n, c.size)

def founders():
    src = Path("/Users/jserur/Downloads/Bambis product shots (2).png")
    full = HERE / "founders-full.jpg"
    im = Image.open(full if full.exists() else src).convert("RGB")
    if not full.exists():  # temporary: top of the press graphic, above the overlay text
        w, h = im.size; im = im.crop((w // 2 + 20, int(h * .3), w, int(h * .3) + 215))
    im = ImageOps.fit(im, (800, 800) if full.exists() else im.size, Image.LANCZOS, centering=(.5, .3))
    im.save(WEB / "founders.jpg", quality=88); print("founders", im.size, "full" if full.exists() else "TEMP")

if __name__ == "__main__":
    hero(); bundles(); founders()
