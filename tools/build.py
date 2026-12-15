"""Build Bambi's offline using the checked-in images and fonts."""
import html
import json
import os
import re
import shutil
import urllib.parse
from pathlib import Path

import aeo
import blog

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = Path(os.environ.get("BAMBIS_OUT") or ROOT / "site")
EMAIL = "Therealbambisstore@gmail.com"
LOGO = "/assets/img/Bambis_product_shots_7.png"


def template(name, **fields):
    source = (SRC / (name + ".html")).read_text()
    return re.sub(r"{{(\w+)}}", lambda match: fields[match[1]], source)


def page(title, body, desc, active=""):
    nav = [("Our story", "/story.html"), ("Why bamboo?", "/why-bamboo.html"),
           ("FAQs", "/faqs.html"), ("Blog", "/blog/"), ("Contact", "/contact.html")]
    links = ""
    for label, path in nav:
        current = ' aria-current="page"' if path == active else ""
        links += f'<a href="{path}"{current}>{label}</a>'
    social = ''.join(f'<a href="{url}">{label}</a>' for url, label in
                     zip(aeo.ORG_NODE["sameAs"], ["Instagram", "TikTok", "Facebook"]))
    bar = ""
    if 'id="buy"' in body:
        bar = '<aside class="bar">Save up to 42% · from $14.45/box <a class="button" href="#bundles">Pick a bundle →</a></aside>'
    return template("shell", title=html.escape(title), desc=html.escape(desc), logo=LOGO,
                    nav=links, email=EMAIL, body=body, social=social, bar=bar)


def _ver(name):
    import hashlib
    return hashlib.sha1((SRC / name).read_bytes()).hexdigest()[:8]


def write(name, markup):
    for asset in ("site.css", "site.js"):  # cache-bust so deploys show up immediately
        markup = markup.replace(f'"/assets/{asset}"', f'"/assets/{asset}?v={_ver(asset)}"')
    (OUT / name).write_text(markup)
    print("wrote", name, len(markup))


def shop(heading):
    photos = [("Bambis_set_Product_shot.jpg", 1024, "Bambi’s box and bamboo cutlery"),
              ("bambis-unboxing.jpg", 900, "Open box of cutlery with a note"),
              ("IMG_4544.jpg", 1600, "Outdoor table set with bamboo cutlery"),
              ("bambis-hands.jpg", 1000, "Close-up of smooth bamboo forks")]
    gallery = ""
    for i, (file, width, alt) in enumerate(photos):
        loading = "eager" if heading == "h1" and not i else "lazy"
        height = 2133 if width == 1600 else width
        gallery += (f'<a href="/assets/img/{file}"><img src="/assets/img/{file}" '
                    f'alt="{alt}" width="{width}" height="{height}" loading="{loading}"></a>')
    links = json.loads((ROOT / os.environ.get("BAMBIS_LINKS", "stripe-links.json")).read_text())
    return template("shop", gallery=gallery, heading=heading,
                    **{"link"+k: html.escape(links[k]) for k in "123"})


GEN = {
    "party-table": "Party table set with linen, plates and lime napkins, the Bambi’s box and a fan of bamboo forks, knives and spoons",
    "takeout-bag": "Paper takeout bag with bamboo forks and a knife sticking out, beside a food container and the Bambi’s box",
    "kitchen-drawer": "Kitchen drawer neatly holding bundles of bamboo forks, knives and spoons next to the Bambi’s box",
    "bamboo-grove": "Bambi’s box and bamboo utensils resting on a mossy stone in a green bamboo grove",
    "compost-bin": "Bamboo fork, knife and spoon on the soil of a backyard compost bin with the Bambi’s box on the rim",
    "hands-fork-spoon": "Two hands holding a bamboo fork and spoon in front of the Bambi’s box",
}


def gen_img(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/assets/img/gen/{name}.webp" width="1000" height="1000" '
            f'alt="{GEN[name]}" loading="lazy">')


def strip(heading, names, sub=""):
    figs = "".join(gen_img(n) for n in names)
    sub = f'<p class="sub">{sub}</p>' if sub else ""
    return f'<section class="strip"><h2>{heading}</h2>{sub}<div class="cards">{figs}</div></section>'


def split_gen(label, heading, body, name, flip=False, color=""):
    cls = "split" + (" flip" if flip else "") + (f" {color}" if color else "")
    return (f'<section class="{cls}"><div><p class="label">{label}</p><h2>{heading}</h2>{body}</div>'
            f'{gen_img(name)}</section>')


def faq(limit=11):
    questions = json.loads((SRC / "faq.json").read_text())
    rows = ''.join(f'<details><summary><h3 class="bfaq__q-text">{html.escape(q)}</h3></summary>'
                   f'<div class="bfaq__a">{html.escape(a)}</div></details>' for q, a in questions[:limit])
    more = '<p><a href="/faqs.html">All questions →</a></p>' if limit < len(questions) else ""
    return f'<section class="prose"><h2>Fork FAQs</h2>{rows}{more}</section>'


def banner(title, desc, link="/shop.html", label="Shop the Set"):
    return (f'<section class="green banner"><h1>{title}</h1><p>{desc}</p>'
            f'<a class="button" href="{link}">{label} →</a></section>')


def mail_form(title, subject, blurb):
    return (f'<section class="prose" id="email"><h2>{title}</h2><p>{blurb}</p>'
            f'<a class="button" href="mailto:{EMAIL}?subject={urllib.parse.quote(subject)}">Email us</a>'
            f'<p>{EMAIL}</p></section>')


def policy(slug):
    snapshot = (ROOT / "snapshot" / f"policies_{slug}.html").read_text()
    body = re.search(r'<main\b[^>]*>(.*?)</main>', snapshot, re.S)[1]
    body = re.sub(r'<a\b[^>]*href="https://bambis.store/[^"]+"[^>]*>', '<a href="/contact.html">', body)
    body = re.sub(r'<a\b[^>]*href="https?://[^"]+"[^>]*>(.*?)</a>', r'\1', body, flags=re.S)
    body = body.replace("https://globalprivacycontrol.org/", "the Global Privacy Control website")
    body = body.replace("https://privacy.shopify.com/en", "the Shopify Privacy Portal")
    return f'<article class="prose">{body}</article>'


def build():
    assets = OUT / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("fonts", "img"):
        source = ROOT / "site" / "assets" / name
        if source.resolve() != (assets / name).resolve():
            shutil.copytree(source, assets / name, dirs_exist_ok=True)
    for name in ("site.css", "site.js"):
        shutil.copy(SRC / name, assets / name)

    parts = {name: template("pages/" + name) for name in ("compare", "story", "panda", "inside", "calculator", "wholesale")}
    press = ''.join(f'<a href="{item["url"]}">{item["publisher"]["name"]}</a>'
                    for item in aeo.ORG_NODE["subjectOf"])
    close = ('<section class="banner lime"><h2>Put a fork in plastic.</h2>'
             '<a class="button" href="/shop.html">Shop the Set →</a></section>')
    home = template("pages/home", **parts, press=press, shop=shop("h2"), faq=faq(5), close=close)
    write("index.html", page("Bambi’s — Bamboo Cutlery That Tastes Like Nothing", home,
                             "100 pieces of smooth bamboo cutlery. From $14.45 a box. Free shipping on 2+ boxes."))
    pages = [
        ("shop", "The Bambi’s Set", "100 pieces of pure bamboo cutlery per box.",
         shop("h1") + parts["inside"] + faq(5)),
        ("story", "Our story", "Two founders, one bamboo grove and a very specific problem with forks.",
         parts["story"].replace('/story.html', '/blog/kyoto-bamboo-grove.html').replace(
             'Meet the founders', 'Read our Kyoto story') + strip("Made for real tables", ["hands-fork-spoon", "party-table", "takeout-bag"]) + parts["panda"] + close),
        ("why-bamboo", "Why bamboo?", "A fork should last through dinner. Five centuries feels excessive.",
         parts["compare"] + split_gen("Back to the soil", "Break it up. Bury it. Done.", "<p>Bambi’s is plain bamboo with no coatings, so it composts in about 90 days in an active bin. Snap the pieces, bury them with your scraps and let the worms handle the rest.</p><a href=\"/blog/compost-bamboo-cutlery-at-home.html\">Read the composting guide →</a>", "compost-bin", flip=True, color="pink") + split_gen("Where it starts", "Bamboo, minus the tree.", "<p>Bamboo grows fast, about three feet a day. We sand it smooth and leave it at that: flat handles, visible grain, nothing added.</p>", "bamboo-grove") + parts["inside"] + close),
        ("faqs", "Questions?", "From the first bite to the compost bin.", strip("Where Bambi’s ends up", ["takeout-bag", "kitchen-drawer", "party-table"], "Takeout nights, junk drawers and long tables.") + faq()),
        ("wholesale", "Feed a crowd.", "Bamboo cutlery for cafés, caterers, venues and offices.",
         parts["wholesale"] + mail_form("Tell us what you serve", "Wholesale inquiry",
                   "Send your business name, monthly piece count and menu. Jonathan will reply with volume pricing.")),
        ("cutlery-calculator", "Cutlery calculator", "How many forks, knives and spoons for your guest count, in boxes.",
         parts["calculator"] + close),
        ("contact", "Say hello.", "Order questions, returns or a strong opinion about spoons?",
         mail_form("Get in touch", "Hello from bambis.store",
                   "Jonathan reads your email. For order help, include your order number."))]
    for slug, title, desc, body in pages:
        if slug in ("contact", "wholesale"):
            body = banner(title, desc, "#email", "Get in touch") + body
        elif slug != "shop":
            body = banner(title, desc) + body
        path = slug + ".html"
        write(path, page(title + " — Bambi’s", body, desc, "/" + path))
    for slug in ("refund-policy", "privacy-policy", "terms-of-service", "thanks", "404"):
        title = {"thanks": "Order confirmed", "404": "Page not found"}.get(slug, slug.replace("-", " ").title())
        body = template(slug) if slug in ("thanks", "404") else policy(slug)
        write(slug + ".html", page(title + " — Bambi’s", body, title))
    (OUT / "CNAME").write_text("bambis.store\n")
    posts = blog.run(OUT, ROOT / "content" / "blog", page, write)
    aeo.run(OUT, posts)


if __name__ == "__main__":
    build()
