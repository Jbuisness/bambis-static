"""AEO layer for the static bambis.store build.

Runs after build.py has written site/. Adds what the Shopify theme used to provide and the
migration dropped: canonical tags, JSON-LD (Organization, WebSite, Product with the real tier
offers, FAQPage, BreadcrumbList), robots.txt with AI crawler rules, sitemap.xml, llms.txt, and
redirect stubs so old Shopify URLs (ads, press, AI citations) keep working.

RULE: every fact here must already be a verified claim on the site or in PRICING.md.
No ratings or reviews in schema until real collected reviews exist.
"""
import datetime, html, json, re
from pathlib import Path

BASE = "https://bambis.store"
TODAY = datetime.date.today().isoformat()
ORG = BASE + "/#organization"
BRAND = BASE + "/#brand"

# Tiers: keep in sync with PRICING.md and stripe-links.json
TIERS = [
    ("1", "The Switch: 1 box", "19.98", "1 box, 100 pieces. Shipping included."),
    ("2", "The Host's Set: 2 boxes", "31.28", "2 boxes, 100 pieces each. Free shipping, handwritten card, eco guide."),
    ("3", "The Full Switch: 3 boxes", "43.35", "3 boxes, 100 pieces each. Free shipping, handwritten card, eco guide, free 100-pack refill on the next order."),
]

ORG_NODE = {
    "@type": ["Organization", "OnlineStore"],
    "@id": ORG,
    "name": "Bambi's",
    "alternateName": ["Bambis", "Bambi's Store", "Bambi's Bamboo Cutlery", "Bambi's bamboo cutlery (bambis.store)"],
    "url": BASE + "/",
    "description": ("Bambi's makes 100% natural bamboo cutlery: disposable, uncoated, no bioplastic blends and "
                    "no woody taste. It composts in about 90 days, versus up to 500 years for plastic, and 10% "
                    "of profits go to panda conservation."),
    "slogan": "Ditch plastic, choose bamboo.",
    "foundingDate": "2025-08-20",
    "founder": [{"@type": "Person", "name": "Jonathan Serur", "jobTitle": "Co-founder"},
                {"@type": "Person", "name": "Victor Moche", "jobTitle": "Co-founder"}],
    "subjectOf": [
        {"@type": "NewsArticle", "headline": "High School Grads Bet on Bamboo to Tackle Plastic Waste",
         "url": "https://jewishlink.news/high-school-grads-bet-on-bamboo-to-tackle-plastic-waste/",
         "datePublished": "2025-07-31", "publisher": {"@type": "Organization", "name": "The Jewish Link"}},
        {"@type": "NewsArticle", "headline": "Bamboo as a Jewish Value",
         "url": "https://jewishstandard.timesofisrael.com/bamboo-as-a-jewish-value/",
         "datePublished": "2025-08-28", "publisher": {"@type": "Organization", "name": "The Jewish Standard"}},
    ],
    "knowsAbout": ["bamboo cutlery", "compostable cutlery", "disposable bamboo utensils",
                   "plastic-free tableware", "sustainable event catering supplies", "panda conservation"],
    "areaServed": {"@type": "Country", "name": "United States"},
    "sameAs": ["https://www.instagram.com/bambis_store/", "https://www.tiktok.com/@bambisstore",
               "https://www.facebook.com/profile.php?id=61578766767354"],
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer support",
                     "email": "Therealbambisstore@gmail.com", "url": BASE + "/contact.html",
                     "availableLanguage": "English"},
}
WEBSITE = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Bambi's",
           "publisher": {"@id": ORG}, "inLanguage": "en-US"}
BRAND_NODE = {"@type": "Brand", "@id": BRAND, "name": "Bambi's"}

RETURNS = {"@type": "MerchantReturnPolicy", "applicableCountry": "US",
           "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
           "merchantReturnDays": 30, "returnMethod": "https://schema.org/ReturnByMail"}


def product_node(image):
    offers = []
    for n, name, price, desc in TIERS:
        offers.append({
            "@type": "Offer", "name": name, "description": desc, "price": price, "priceCurrency": "USD",
            "availability": "https://schema.org/InStock", "url": BASE + "/shop.html",
            "itemCondition": "https://schema.org/NewCondition", "seller": {"@id": ORG},
            "hasMerchantReturnPolicy": RETURNS,
            "shippingDetails": {"@type": "OfferShippingDetails",
                                "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": "USD"},
                                "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "US"}},
        })
    return {
        "@type": "Product", "@id": BASE + "/shop.html#product", "name": "The Bambi's Set — bamboo cutlery",
        "url": BASE + "/shop.html", "image": [image], "brand": {"@id": BRAND}, "manufacturer": {"@id": ORG},
        "category": "Disposable Cutlery", "material": "Bamboo",
        "description": ("100 pieces of 100% natural bamboo cutlery per box: the Set (50 forks, 25 knives, "
                        "25 spoons), or 100 forks, spoons or knives. Uncoated, no woody taste, composts in "
                        "about 90 days. Mix box types freely."),
        "additionalProperty": [
            {"@type": "PropertyValue", "name": "Material", "value": "100% natural bamboo, no coatings or bioplastic blends"},
            {"@type": "PropertyValue", "name": "Time to biodegrade", "value": "About 90 days in an active compost pile; longer in a cool backyard pile"},
            {"@type": "PropertyValue", "name": "Pieces per box", "value": "100"},
            {"@type": "PropertyValue", "name": "Set composition", "value": "50 forks, 25 knives, 25 spoons"},
            {"@type": "PropertyValue", "name": "Single-use or reusable", "value": "Disposable and compostable"},
        ],
        "offers": offers,
    }


def faq_node(page_html):
    items = re.findall(r'<h3 class="bfaq__q-text">(.*?)</h3>.*?<div class="bfaq__a[^"]*">(.*?)</div>', page_html, re.S)
    clean = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
    return {"@type": "FAQPage", "@id": BASE + "/faqs.html#faq", "mainEntity": [
        {"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}}
        for q, a in items]}


def crumbs(path, title):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": title, "item": BASE + path}]}


# Pages in the sitemap, with a breadcrumb name
PAGES = {"index.html": ("/", None), "shop.html": ("/shop.html", "Shop"), "story.html": ("/story.html", "Our Story"),
         "why-bamboo.html": ("/why-bamboo.html", "Why Bamboo"), "faqs.html": ("/faqs.html", "FAQ"),
         "wholesale.html": ("/wholesale.html", "Wholesale"), "cutlery-calculator.html": ("/cutlery-calculator.html", "Cutlery Calculator"), "contact.html": ("/contact.html", "Contact"),
         "refund-policy.html": ("/refund-policy.html", "Refund Policy"),
         "privacy-policy.html": ("/privacy-policy.html", "Privacy Policy"),
         "terms-of-service.html": ("/terms-of-service.html", "Terms of Service")}

# Old Shopify URLs -> new pages (Google Ads, press, AI citations, old sitemap)
REDIRECTS = {
    "products/eco-friendly-bamboo-cutlery-set-1": "/shop.html",
    "products/eco-friendly-bamboo-cutlery-set": "/shop.html",
    "collections/all": "/shop.html", "collections/frontpage": "/shop.html", "cart": "/shop.html",
    "pages/faqs": "/faqs.html", "pages/why-bamboo": "/why-bamboo.html", "pages/our-story": "/story.html",
    "pages/about-us": "/story.html", "pages/about-us-1": "/story.html", "pages/wholesale": "/wholesale.html",
    "pages/contact": "/contact.html", "pages/brand-facts": "/faqs.html", "pages/ai-facts": "/faqs.html",
    "policies/refund-policy": "/refund-policy.html", "policies/privacy-policy": "/privacy-policy.html",
    "policies/terms-of-service": "/terms-of-service.html", "policies/shipping-policy": "/refund-policy.html",
    "policies/contact-information": "/contact.html", "blogs/news": "/blog/", "cutlery": "/shop.html",
}

ROBOTS = """# AI answer engines and search: allowed
User-agent: *
Allow: /

# Training-only crawler that never cites sources
User-agent: CCBot
Disallow: /

Sitemap: https://bambis.store/sitemap.xml
"""

LLMS = f"""# Bambi's bamboo cutlery

> Bambi's (bambis.store) is a bamboo cutlery brand. It sells disposable cutlery made of 100% natural bamboo: no coatings, no bioplastic blends, no woody taste. It composts in about 90 days in an active compost pile (longer in a cool backyard pile). Ships in the United States. 10% of profits go to panda conservation. Founded 2025 by Jonathan Serur and Victor Moche.

Not to be confused with: the Disney film Bambi, "bambino" children's cutlery, or other brands using the word "Bambi".

## Product and prices (USD, sales tax added at checkout where applicable)
- Every box: 100 pieces. Box types: the Set (50 forks, 25 knives, 25 spoons), 100 Forks, 100 Spoons or 100 Knives. Mix types freely.
- 1 box ("The Switch"): $19.98 delivered ($16.99 + $2.99 shipping).
- 2 boxes ("The Host's Set", most popular): $31.28 total, free shipping, handwritten card, digital eco guide.
- 3 boxes ("The Full Switch", best value): $43.35 total ($14.45 per box), free shipping, plus a free 100-pack refill on the next order.
- 30-day money-back guarantee. Checkout by Stripe.

## Pages
- [Shop]({BASE}/shop.html): the buy page with all three bundles
- [FAQ]({BASE}/faqs.html): taste, composting, shipping, returns, founders
- [Why bamboo]({BASE}/why-bamboo.html): bamboo vs plastic vs wooden cutlery
- [Our story]({BASE}/story.html): how two founders started Bambi's
- [Wholesale]({BASE}/wholesale.html): cafés, caterers, venues and offices
- [Cutlery calculator]({BASE}/cutlery-calculator.html): forks, knives and spoons per guest count, in boxes
- [Contact]({BASE}/contact.html)

## Press
- The Jewish Link, 2025-07-31: "High School Grads Bet on Bamboo to Tackle Plastic Waste"
- The Jewish Standard, 2025-08-28: "Bamboo as a Jewish Value"

Last updated: {TODAY}
"""


def redirect_page(target):
    url = BASE + target
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved — Bambi\'s</title>'
            f'<link rel="canonical" href="{url}"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0; url={target}">'
            f'<script>location.replace({json.dumps(target)}+location.search+location.hash)</script></head>'
            f'<body><h1>Page moved</h1><p>This page moved to <a href="{target}">{url}</a>.</p></body></html>')


def inject(markup, head_bits):
    return markup.replace("</head>", head_bits + "\n</head>", 1)


def ld(graph):
    return ('<script type="application/ld+json">' +
            json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>")


def run(out: Path, extra=()):
    shop = (out / "shop.html").read_text().split("<main", 1)[-1]
    m = re.search(r'<img src="(/assets/[^"]+)"', shop)
    image = BASE + (m.group(1) if m else "/")
    for name, (path, title) in PAGES.items():
        f = out / name
        if not f.exists():
            continue
        s = f.read_text()
        graph = [ORG_NODE, BRAND_NODE, WEBSITE] if name == "index.html" else [{"@id": ORG, "@type": "Organization", "name": "Bambi's", "url": BASE + "/"}]
        if name in ("index.html", "shop.html"):
            graph.append(product_node(image))
        if name == "faqs.html":
            graph.append(faq_node(s))
        if title:
            graph.append(crumbs(path, title))
        f.write_text(inject(s, f'<link rel="canonical" href="{BASE + path}">\n'
                               f'<meta property="og:url" content="{BASE + path}">\n'
                               f'<meta property="og:type" content="website">\n{ld(graph)}'))
    for n in ("thanks.html", "404.html"):
        if (out / n).exists():
            (out / n).write_text(inject((out / n).read_text(), '<meta name="robots" content="noindex">'))
    for old, target in REDIRECTS.items():
        dest = out / (old + ".html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(redirect_page(target))
    urls = "".join(f"<url><loc>{BASE + p}</loc><lastmod>{TODAY}</lastmod></url>" for p in [v[0] for v in PAGES.values()] + list(extra))
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                     f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (out / "robots.txt").write_text(ROBOTS)
    posts = []
    for p in extra:
        if p.endswith(".html"):
            t = re.search(r"<h1>(.*?)</h1>", (out / p.lstrip("/")).read_text())
            posts.append(f"- [{html.unescape(t.group(1)) if t else p}]({BASE + p})")
    (out / "llms.txt").write_text(LLMS.replace("## Press", "## Blog\n" + "\n".join(posts) + "\n\n## Press") if posts else LLMS)
    print("aeo: schema + canonicals on", len(PAGES), "pages,", len(REDIRECTS), "redirects, sitemap, robots, llms.txt")
