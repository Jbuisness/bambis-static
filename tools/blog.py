"""Blog for the static bambis.store build: content/blog/*.md -> site/blog/<slug>.html + index.

Drafts carry a header block (SEO title, meta description, target prompts, status, warnings);
the header is read for metadata and never published. Small markdown subset only: headings,
paragraphs, bold/italic, links, ordered/unordered lists, tables, horizontal rules.
"""
import datetime, html, json, re
from pathlib import Path

BASE = "https://bambis.store"
TODAY = datetime.date.today().isoformat()
OLD_LINKS = {"/products/eco-friendly-bamboo-cutlery-set-1": "/shop.html", "/pages/faqs": "/faqs.html",
             "/pages/why-bamboo": "/why-bamboo.html", "/pages/wholesale": "/wholesale.html",
             "/pages/our-story": "/story.html", "/pages/about-us": "/story.html", "/pages/contact": "/contact.html",
             "/pages/brand-facts": "/faqs.html", "/collections/all": "/shop.html"}


def inline(t):
    t = html.escape(t, quote=False)
    def link(m):
        href = OLD_LINKS.get(m.group(2).split("?")[0], m.group(2))
        ext = href.startswith("http") and "bambis.store" not in href
        return f'<a href="{html.escape(href)}"{" rel=\"noopener\" target=\"_blank\"" if ext else ""}>{m.group(1)}</a>'
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", t)
    return t


def md(text):
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1; continue
        if re.match(r"^-{3,}\s*$", l):
            out.append("<hr>"); i += 1; continue
        h = re.match(r"^(#{2,4})\s+(.*)", l)
        if h:
            n = len(h.group(1)); out.append(f"<h{n}>{inline(h.group(2))}</h{n}>"); i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.match(r"^:?-+:?$", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            out.append('<div class="bblog__table"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) +
                       "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) +
                       "</tbody></table></div>")
            continue
        lm = re.match(r"^(\s*)([-*]|\d+\.)\s+", l)
        if lm:
            tag = "ol" if lm.group(2)[0].isdigit() else "ul"
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])); i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{2,4}\s|\||-{3,}\s*$|\s*([-*]|\d+\.)\s+)", lines[i]):
            para.append(lines[i].strip()); i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def parse(path: Path):
    raw = path.read_text()
    title = re.search(r"^# (.+)$", raw, re.M).group(1).strip()
    meta = dict(re.findall(r"^\*\*(SEO title|Meta description):\*\*\s*(.+)$", raw, re.M))
    body = raw.split("\n---\n", 1)[1] if "\n---\n" in raw else raw
    slug = re.sub(r"^\d+-", "", path.stem)
    return {"slug": slug, "title": title, "seo": meta.get("SEO title", title + " | Bambi's"),
            "desc": meta.get("Meta description", ""), "html": md(body.strip())}


CSS = """<style>
.bblog{max-width:72rem;margin:0 auto;padding:4rem 1.6rem 6rem;font-size:1.7rem;line-height:1.65}
.bblog h1{font-size:clamp(3rem,6vw,4.6rem);line-height:1.1;margin:0 0 1rem}
.bblog h2{font-size:2.4rem;margin:3.6rem 0 1rem}.bblog h3{font-size:1.9rem;margin:2.6rem 0 .8rem}
.bblog__meta{opacity:.7;font-size:1.4rem;margin-bottom:2.4rem}
.bblog__table{overflow-x:auto;margin:2rem 0}.bblog table{border-collapse:collapse;width:100%;font-size:1.5rem}
.bblog th,.bblog td{border:1px solid rgba(31,42,36,.2);padding:.8rem 1rem;text-align:left;vertical-align:top}
.bblog th{background:rgba(35,75,53,.08)}.bblog li{margin:.4rem 0}.bblog a{text-decoration:underline}
.bblog__list{list-style:none;padding:0}.bblog__list li{margin:0 0 2.4rem}.bblog__list a{font-size:2.1rem;font-weight:700}
</style>"""


def run(out: Path, src: Path, page, write):
    posts = [parse(p) for p in sorted(src.glob("*.md"))]
    (out / "blog").mkdir(exist_ok=True)
    org = {"@id": BASE + "/#organization", "@type": "Organization", "name": "Bambi's", "url": BASE + "/"}
    for p in posts:
        url = f"{BASE}/blog/{p['slug']}.html"
        ld = {"@context": "https://schema.org", "@graph": [org,
              {"@type": "BlogPosting", "@id": url + "#post", "headline": p["title"], "description": p["desc"],
               "url": url, "mainEntityOfPage": url, "datePublished": TODAY, "dateModified": TODAY,
               "author": {"@id": org["@id"]}, "publisher": {"@id": org["@id"]}, "inLanguage": "en-US"},
              {"@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
                  {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}]}
        body = (CSS + f'<article class="bblog"><p class="bblog__meta"><a href="/blog/">Blog</a> · Last updated '
                f'{datetime.date.today():%B %-d, %Y}</p><h1>{html.escape(p["title"])}</h1>{p["html"]}'
                f'<p><a class="button" href="/shop.html">Shop the Set →</a></p></article>')
        markup = page(p["seo"], body, p["desc"], "/blog/")
        markup = markup.replace("</head>", f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="article">\n'
                                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>', 1)
        write(f"blog/{p['slug']}.html", markup)
    items = "".join(f'<li><a href="/blog/{p["slug"]}.html">{html.escape(p["title"])}</a><p>{html.escape(p["desc"])}</p></li>'
                    for p in posts)
    index = page("Blog — Bambi's", CSS + f'<section class="bblog"><h1>The Bambi\'s Blog</h1>'
                 f'<p>Straight answers about bamboo cutlery, composting and plastic-free hosting.</p>'
                 f'<ul class="bblog__list">{items}</ul></section>',
                 "Straight answers about bamboo cutlery, composting and plastic-free hosting.", "/blog/")
    index = index.replace("</head>", f'<link rel="canonical" href="{BASE}/blog/">\n</head>', 1)
    write("blog/index.html", index)
    return [f"/blog/{p['slug']}.html" for p in posts] + ["/blog/"]
