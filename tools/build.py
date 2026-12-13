#!/usr/bin/env python3
"""Build the Bambi's static site from snapshots of the live Shopify pages.

Reuses the rendered section HTML/CSS from bambis.store so the design matches,
swaps the Shopify header/footer/cart for a static shell, downloads every image,
font and stylesheet locally (the Shopify CDN goes away with the store), and
replaces checkout with Stripe Payment Links from stripe-links.json.

Usage: python3 tools/build.py        (writes ./site)
"""
import hashlib, html, json, os, re, shutil, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "snapshot"
SRC = ROOT / "src"
OUT = Path(os.environ["BAMBIS_OUT"]) if os.environ.get("BAMBIS_OUT") else ROOT / "site"
CACHE = ROOT / ".cache"
EMAIL = "Therealbambisstore@gmail.com"
UA = {"User-Agent": "Mozilla/5.0 (bambis-static build)"}

LINKS = {
    "/products/eco-friendly-bamboo-cutlery-set-1": "/shop.html",
    "/collections/all": "/shop.html",
    "/cart": "/shop.html",
    "/pages/about-us-1": "/story.html",
    "/pages/why-bamboo": "/why-bamboo.html",
    "/pages/contact": "/contact.html",
    "/pages/faqs": "/faqs.html",
    "/pages/wholesale": "/wholesale.html",
    "/policies/refund-policy": "/refund-policy.html",
    "/policies/privacy-policy": "/privacy-policy.html",
    "/policies/terms-of-service": "/terms-of-service.html",
    "/policies/contact-information": "/contact.html",
    "/pages/data-sharing-opt-out": "/contact.html",
}

CDN_RE = re.compile(r'(?:https?:)?//(?:bambis\.store|cdn\.shopify\.com)/[^"\'\s)<>]+')
ASSET_EXT = re.compile(r'\.(jpe?g|png|webp|gif|svg|avif|woff2?|ttf|otf)$', re.I)


def fetch(url):
    CACHE.mkdir(exist_ok=True)
    key = CACHE / hashlib.sha1(url.encode()).hexdigest()
    if not key.exists():
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            key.write_bytes(r.read())
    return key.read_bytes()


_assets = {}


def localize_url(raw):
    """Download a Shopify CDN asset and return its local site path."""
    url = html.unescape(raw)
    if url.startswith("//"):
        url = "https:" + url
    base, _, query = url.partition("?")
    if not ASSET_EXT.search(base):
        return None
    if base in _assets:
        return _assets[base]
    name = base.rsplit("/", 1)[-1]
    is_font = re.search(r'\.(woff2?|ttf|otf)$', name, re.I)
    sub = "fonts" if is_font else "img"
    dl = base
    if not is_font and "/files/" in base and not name.lower().endswith(".svg"):
        dl = base + "?width=1600"  # cap uploaded images at 1600px
    data = fetch(dl)
    stem, ext = os.path.splitext(name)
    stem = re.sub(r'[^A-Za-z0-9_-]+', '-', stem)[:80]
    path = f"/assets/{sub}/{stem}{ext.lower()}"
    dest = OUT / path.lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    _assets[base] = path
    return path


def localize(markup):
    markup = re.sub(r'\s(?:srcset|sizes|data-srcset)="[^"]*"', "", markup)

    def sub(m):
        local = localize_url(m.group(0))
        return local if local else m.group(0)

    return CDN_RE.sub(sub, markup)


def relink(markup):
    def sub(m):
        attr, url = m.group(1), m.group(2)
        path, hashpart = (url.split("#", 1) + [""])[:2]
        path = path.split("?")[0].rstrip("/") or "/"
        if path in LINKS:
            url = LINKS[path] + (("#" + hashpart) if hashpart else "")
        elif path.startswith("/products/"):
            url = "/shop.html"
        return f'{attr}="{url}"'

    return re.sub(r'(href)="(/[^"]*)"', sub, markup)


def strip_shopify(markup):
    markup = re.sub(r'<script[^>]*src="[^"]*(shopify|shop\.app|judgeme|klaviyo)[^"]*"[^>]*>\s*</script>', "", markup)
    markup = re.sub(r'<script type="application/(ld\+)?json"[^>]*>.*?</script>', "", markup, flags=re.S)
    markup = re.sub(r'<link[^>]+stylesheet[^>]*>', "", markup)  # theme CSS is bundled into site.css
    markup = re.sub(r'https?://(?:www\.)?bambis\.store(?=/(?:pages|policies|products|collections|cart)\b)', "", markup)
    return markup


def main_of(name):
    h = (SNAP / name).read_text()
    a = h.find(">", h.find("<main")) + 1
    b = h.find("</main>")
    return h[a:b]


def section(markup, key):
    """Return one rendered shopify-section (by id suffix) from a page body."""
    i = markup.find(f'__{key}"')
    start = markup.rfind("<", 0, i)
    nxt = re.search(r'<(?:section|div) id="shopify-section-', markup[i:])
    end = i + nxt.start() if nxt else len(markup)
    return markup[start:end]


def mail_form(title, subject, blurb):
    return f'''
<div class="bs-mail page-width">
  <h2 class="bs-mail__title">{title}</h2>
  <p>{blurb}</p>
  <a class="button" href="mailto:{EMAIL}?subject={urllib.request.quote(subject)}">Email us</a>
  <p class="bs-mail__addr">{EMAIL}</p>
</div>'''


def replace_forms(markup, title, subject, blurb):
    return re.sub(r'<form.*?</form>', mail_form(title, subject, blurb), markup, count=1, flags=re.S)


# ---------------------------------------------------------------- shell
def head_css():
    """Theme CSS: inline :root/color-scheme/font-face block + the theme files."""
    h = (SNAP / "home.html").read_text()
    head = h[: h.find("</head>")]
    inline = [m for m in re.findall(r'<style[^>]*>(.*?)</style>', head, re.S) if "--color" in m or "@font-face" in m]
    files = []
    for f in ["home.html", "pages_about-us-1.html", "pages_contact.html", "pages_faqs.html"]:
        for href in re.findall(r'<link[^>]+stylesheet[^>]*href="([^"]+)"', (SNAP / f).read_text()) + \
                re.findall(r'<link[^>]+href="([^"]+\.css[^"]*)"[^>]*stylesheet', (SNAP / f).read_text()):
            href = html.unescape(href)
            if any(k in href for k in ("shopifycloud", "judgeme", "extensions")):
                continue
            if href not in files:
                files.append(href)
    css = []
    for href in files:
        url = "https:" + href if href.startswith("//") else href
        css.append(f"/* {url.split('?')[0].rsplit('/', 1)[-1]} */\n" + fetch(url).decode())
    css = "\n".join(inline) + "\n" + "\n".join(css)
    css = re.sub(r'url\(\s*["\']?([^"\')]+)["\']?\s*\)',
                 lambda m: f'url("{localize_url(m.group(1)) or m.group(1)}")' if CDN_RE.match(m.group(1)) else m.group(0), css)
    return css


def logo():
    h = (SNAP / "home.html").read_text()
    m = re.search(r'<img src="([^"]+)"[^>]*class="header__heading-logo"', h)
    return localize_url(m.group(1))


def page(title, body, desc, active=""):
    nav = [("Shop", "/shop.html"), ("Our Story", "/story.html"), ("Why Bamboo?", "/why-bamboo.html"),
           ("FAQ", "/faqs.html"), ("Blog", "/blog/"), ("Contact", "/contact.html")]
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == active else ""}>{t}</a>' for t, u in nav)
    shell = (SRC / "shell.html").read_text()
    return (shell.replace("{{title}}", html.escape(title))
                 .replace("{{desc}}", html.escape(desc))
                 .replace("{{logo}}", LOGO)
                 .replace("{{nav}}", links)
                 .replace("{{email}}", EMAIL)
                 .replace("{{body}}", body))


def write(name, markup):
    (OUT / name).write_text(markup)
    print("wrote", name, len(markup))


def clean(markup):
    return relink(localize(strip_shopify(markup)))


# ---------------------------------------------------------------- pages
def build():
    global LOGO
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    LOGO = logo()
    css = head_css() + "\n" + (SRC / "site.css").read_text()
    (OUT / "assets" / "site.css").write_text(css)
    shutil.copy(SRC / "site.js", OUT / "assets" / "site.js")

    write("index.html", page(
        "Bambi's — Bamboo Cutlery That Tastes Like Nothing",
        clean(main_of("home.html")),
        "100-piece bamboo cutlery set. No coatings, no woody taste, composts in ~90 days. 10% of profits to pandas."))

    write("story.html", page("Our Story — Bambi's", clean(main_of("pages_about-us-1.html")),
                             "Two 17-year-olds from NYC, one bamboo grove in Kyoto.", "/story.html"))
    write("why-bamboo.html", page("Why Bamboo — Bambi's", clean(main_of("pages_why-bamboo.html")),
                                  "Why bamboo beats plastic and wood.", "/why-bamboo.html"))
    write("faqs.html", page("FAQ — Bambi's", clean(main_of("pages_faqs.html")),
                            "Straight answers about bamboo cutlery.", "/faqs.html"))
    write("wholesale.html", page("Wholesale — Bambi's", replace_forms(
        clean(main_of("pages_wholesale.html")), "Tell us what you serve", "Wholesale inquiry",
        "Email us your business, roughly how many pieces a month, and what you're serving. Jonathan replies with pricing for your volume."),
        "Bamboo cutlery for cafés, caterers, venues and offices."))
    write("contact.html", page("Contact — Bambi's", replace_forms(
        clean(main_of("pages_contact.html")), "Get in touch", "Hello from bambis.store",
        "Questions, orders, returns or just saying hi — email us and a real human (Jonathan) writes back."),
        "Get in touch with Bambi's.", "/contact.html"))
    for slug, title in [("refund-policy", "Refund Policy"), ("privacy-policy", "Privacy Policy"),
                        ("terms-of-service", "Terms of Service")]:
        write(f"{slug}.html", page(f"{title} — Bambi's", clean(main_of(f"policies_{slug}.html")), title))

    # Shop page: hand-built buy box (src/shop.html) + product gallery + reviews from home
    prod = json.loads((SNAP.parent / "snapshot" / "products.json").read_text())["products"][0]
    gallery = "".join(
        f'<img src="{localize_url(im["src"])}" alt="{html.escape(prod["title"])}" loading="{"eager" if i == 0 else "lazy"}" width="{im["width"]}" height="{im["height"]}">'
        for i, im in enumerate(prod["images"]))
    links = json.loads((ROOT / os.environ.get("BAMBIS_LINKS", "stripe-links.json")).read_text())
    shop = (SRC / "shop.html").read_text().replace("{{gallery}}", gallery)
    for k in ("1", "2", "3"):
        url = links.get(k) or ""
        shop = shop.replace("{{link" + k + "}}", url or "#")
    reviews = clean(section(main_of("home.html"), "bambis_reviews"))
    write("shop.html", page("Shop The Bambi's Set — Bambi's", shop + reviews,
                            "The Bambi's Set: 100 pieces of pure bamboo cutlery.", "/shop.html"))
    write("thanks.html", page("Thank you — Bambi's", (SRC / "thanks.html").read_text(), "Order confirmed."))
    write("404.html", page("Not found — Bambi's", (SRC / "404.html").read_text(), "Page not found."))
    (OUT / "CNAME").write_text("bambis.store\n")
    import aeo, blog
    posts = blog.run(OUT, ROOT / "content" / "blog", page, write)
    aeo.run(OUT, posts)
    leftover = [p for p in OUT.rglob("*.html") if re.search(r'bambis\.store/cdn|cdn\.shopify\.com', p.read_text())]
    print("pages still referencing Shopify CDN:", [p.name for p in leftover])


if __name__ == "__main__":
    build()
