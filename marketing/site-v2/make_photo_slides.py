"""Photoreal slides (OpenAI images via Codex, marketing/photoreal/v1) with exact text overlays."""
from make_slides import *

PR = ROOT / "marketing/photoreal/v1"

def photo(name):
    return Image.open(PR / f"{name}.png").convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")

def topbar(src, bar=190):
    """Photo pushed down under a solid ink title bar, so titles never sit on the product."""
    c = Image.new("RGBA", (W, H), INK + (255,))
    ph = photo(src).crop((0, 0, W, H - bar + 40))
    c.alpha_composite(ph, (0, bar - 40))
    band(c, bar - 40, bar + 60, INK, 255, 0)
    return c

def band(c, y0, y1, color, a0, a1):
    g = Image.linear_gradient("L").resize((W, y1 - y0)).point(lambda v: int(a0 + (a1 - a0) * v / 255))
    lay = Image.new("RGBA", (W, y1 - y0), color + (255,)); lay.putalpha(g); c.alpha_composite(lay, (0, y0))

def versus(src, out, left, lgood, right_lines):
    c = topbar(src)
    band(c, H - 420, H, INK, 0, 225)
    d = ImageDraw.Draw(c)
    d.text((W // 2 - 10, 60), f"{left}  vs", font=font(62), fill=(205, 200, 192), anchor="ra")
    d.text((W // 2 + 10, 60), "Bambi’s", font=font(62), fill=BAMBOO, anchor="la")
    label_block(d, 300, H - 290, left, lgood, False, True)
    label_block(d, 900, H - 290, "Bambi’s", right_lines, True, True)
    save(c, out)

def hero_slide():
    c = photo("hero-light"); d = ImageDraw.Draw(c)
    text(d, (W // 2, 90), "One box. 100 pieces.", 66, INK, anchor="ma")
    text(d, (W // 2, 178), "100% golden bamboo, sanded smooth.", 34, (150, 108, 48), bold=False, anchor="ma")
    save(c, "01-lineup")


def caption_slide(src, out, line1, line2):
    c = photo(src); band(c, H - 480, H, INK, 0, 215); d = ImageDraw.Draw(c)
    text(d, (80, H - 260), line1, 66, WHITE)
    text(d, (80, H - 165), line2, 42, BAMBOO, bold=False)
    save(c, out)

if __name__ == "__main__":
    hero_slide()
    versus("vs-plastic", "03-vs-plastic", "Plastic", ["Made from oil", "Up to 500 years"], ["100% bamboo", "Composts in ~90 days"])
    versus("vs-wood", "04-vs-wood", "Cheap wood", ["Woody aftertaste", "Splinters and cracks"], ["No woody taste", "Sanded smooth"])
    caption_slide("hosting-table", "08-hosting", "Set the table.", "Not the landfill.")
    caption_slide("strong-steak", "09-dinner", "Made for real dinners.", "Steak night included.")
    caption_slide("macro-tines", "10-grain", "Just bamboo.", "No coatings. No bioplastic.")
