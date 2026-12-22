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
    nav = [("Shop", "/shop.html"), ("Why bamboo?", "/why-bamboo.html"), ("Our story", "/story.html"),
           ("FAQs", "/faqs.html")]
    links = ""
    for label, path in nav:
        current = ' aria-current="page"' if path == active else ""
        links += f'<a href="{path}"{current}>{label}</a>'
    social = ''.join(f'<a href="{url}">{label}</a>' for url, label in
                     zip(aeo.ORG_NODE["sameAs"], ["Instagram", "TikTok", "Facebook"]))
    bar = ""
    if 'id="buy"' in body:
        bar = '<aside class="bar"><span>From $14.45 a box</span><a class="button light" href="#bundles">Choose a bundle</a></aside>'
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
    slides = [("v2/01-lineup.jpg", "Bambi’s bamboo fork, knife and spoon on light stone"),
              ("v2/03-vs-plastic.jpg", "A stained plastic fork shedding flakes next to a clean Bambi’s bamboo fork"),
              ("v2/04-vs-wood.jpg", "A cracked, splintered wooden fork next to a smooth Bambi’s bamboo fork"),
              ("v2/08-hosting.jpg", "A dinner table set with Bambi’s bamboo cutlery"),
              ("v2/02-the-set.jpg", "The Set: 50 forks, 25 knives and 25 spoons in one box"),
              ("v2/09-dinner.jpg", "A Bambi’s bamboo fork in a seared steak"),
              ("v2/10-grain.jpg", "Close-up of the smooth bamboo grain on a Bambi’s fork"),
              ("v2/06-110k.jpg", "110,000 plastic utensils already replaced with bamboo")]
    gallery = ""
    for i, (file, alt) in enumerate(slides):
        loading = "eager" if not i else "lazy"
        gallery += f'<img src="/assets/img/{file}" alt="{alt}" width="900" height="1125" loading="{loading}">'
    links = json.loads((ROOT / os.environ.get("BAMBIS_LINKS", "stripe-links.json")).read_text())
    return template("shop", gallery=gallery, heading=heading,
                    **{"link"+k: html.escape(links[k]) for k in "123"})


def faq(limit=11):
    questions = json.loads((SRC / "faq.json").read_text())
    rows = ''.join(f'<details><summary><h3 class="bfaq__q-text">{html.escape(q)}</h3></summary>'
                   f'<div class="bfaq__a">{html.escape(a)}</div></details>' for q, a in questions[:limit])
    more = '<p><a href="/faqs.html">All questions →</a></p>' if limit < len(questions) else ""
    return f'<section class="prose"><h2>Questions</h2>{rows}{more}</section>'


def banner(title, desc, link="/shop.html", label="Shop the Set"):
    return (f'<section class="sand banner"><h1>{title}</h1><p>{desc}</p>'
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
    close = ('<section class="close sand"><p class="label">110,000 replaced and counting</p><h2>Put a fork in plastic.</h2>'
             '<a class="button" href="/shop.html">Shop the Set →</a></section>')
    home = template("pages/home", **parts, press=press, shop=shop("h2"), faq=faq(5), close=close)
    write("index.html", page("Bambi’s — Bamboo Cutlery: Plastic’s Out, Bambi’s Is In", home,
                             "100 pieces of smooth bamboo cutlery. From $14.45 a box. Free shipping on 2+ boxes."))
    pages = [
        ("shop", "The Bambi’s Set", "100 pieces of pure bamboo cutlery per box.",
         shop("h1") + parts["inside"] + faq(5)),
        ("story", "Our story", "Two founders, one bamboo grove and a very specific problem with forks.",
         parts["story"] + close),
        ("why-bamboo", "Why bamboo?", "A fork should last through dinner. Five centuries feels excessive.",
         parts["compare"] + parts["inside"] + close),
        ("faqs", "Questions?", "From the first bite to the compost bin.", faq()),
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
