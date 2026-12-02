#!/usr/bin/env python3
"""Build Egg White Science into ./public.

Usage: python3 build.py [--base https://eggwhitescience.com]
"""
import argparse
import datetime as dt
import html
import json
import re
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from content.products_lysozyme import PRODUCTS as P_LYS
from content.products_egg import PRODUCTS as P_EGG
from content.products_enzymes import PRODUCTS as P_ENZ
from content.applications import APPLICATIONS
from content.guides import GUIDES
from content.science import SCIENCE_EXTRA
from content.seo import TITLES, DESCRIPTIONS
from content.positioning import PRODUCT_POS, APP_POS, FAMILY_POS
import illustrations as ill
import photos as ph
from content.engage import EGG_ROLES, PROBLEMS
from content.shelf import SHELF, SHELF_NOTE

ROOT = Path(__file__).parent
OUT = ROOT / "public"
SITE = "Egg White Science"
REVIEWED = "December 2026"
REVIEWED_ISO = "2026-12-02"

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="https://eggwhitescience.com")
BASE = ap.parse_args().base.rstrip("/")

ORDER = [
    "lysozyme", "lysolac", "lysovin", "lysobier", "inovapure", "entegard", "api-lysozyme",
    "ovotransferrin", "ovalbumin", "ovomucoid", "avidin", "affiavidin",
    "na2r", "lysoht", "lysoguard-acnegel", "lysoguard-immune",
    "trypsin", "trypsin-i", "trypsin-ii", "trypsin-iv", "trypsin-1-250", "trypsin-vi",
    "trypsin-se-pancreatin", "phospholipase-a2", "aquatryp",
    "amcipatricin",
]
FAMILY_ORDER = ["lysozyme", "egg-proteins", "specialties", "enzymes", "pipeline"]
SCIENCE_ORDER = ["history-of-lysozyme", "what-is-lysozyme", "egg-white-proteins", "ovotransferrin-vs-lactoferrin",
                 "trypsin-grades-compared", "lysozyme-regulatory-status"]
SCIENCE_ICONS = {"what-is-lysozyme": "lysozyme", "ovotransferrin-vs-lactoferrin": "iron",
                 "trypsin-grades-compared": "enzyme", "lysozyme-regulatory-status": "assay"}
SCIENCE_TITLES = {"history-of-lysozyme": "The history of lysozyme, from Fleming's cold to E1105",
                  "egg-white-proteins": "Egg white proteins: what each one does"}

# Approximate share of hen egg-white protein (ovalbumin, ovotransferrin and ovomucoid as stated
# by Bioseutica; lysozyme and avidin are standard literature values).
FRACTIONS = [
    {"key": "ovalbumin", "name": "Ovalbumin", "pct": 54, "pct_label": "54%", "slug": "ovalbumin"},
    {"key": "ovotransferrin", "name": "Ovotransferrin", "pct": 13, "pct_label": "13%", "slug": "ovotransferrin"},
    {"key": "ovomucoid", "name": "Ovomucoid", "pct": 11, "pct_label": "11%", "slug": "ovomucoid"},
    {"key": "lysozyme", "name": "Lysozyme", "pct": 3.5, "pct_label": "3.5%", "slug": "lysozyme"},
    {"key": "avidin", "name": "Avidin", "pct": 0.05, "pct_label": "0.05%", "slug": "avidin"},
    {"key": "other", "name": "Other proteins", "pct": 18.45, "pct_label": "18%", "slug": None},
]
FRACTION_BY_KEY = {f["key"]: f for f in FRACTIONS}

ORG = {"@type": "Organization", "@id": "https://www.bioseutica.com/#org", "name": "Bioseutica BV",
       "url": "https://www.bioseutica.com", "email": "contact@bioseutica.com", "telephone": "+31 36 522 6300",
       "address": {"@type": "PostalAddress", "streetAddress": "Landbouwweg 83", "postalCode": "3899 BD",
                   "addressLocality": "Zeewolde", "addressCountry": "NL"}}

# ---------------------------------------------------------------- data prep
products = {p["slug"]: p for p in P_LYS + P_EGG + P_ENZ}
assert not (set(ORDER) ^ set(products)), set(ORDER) ^ set(products)
assert not (set(ORDER) ^ set(PRODUCT_POS)), set(ORDER) ^ set(PRODUCT_POS)
products = [products[s] for s in ORDER]
by_slug = {p["slug"]: p for p in products}

for p in products:
    pos = PRODUCT_POS[p["slug"]]
    p.update(h1=pos["h1"], url=pos["url"], icon=pos["icon"], title=pos["title"],
             href=f"/products/{pos['url']}/", icon_svg=ill.icon(pos["icon"]))
    p["description"] = DESCRIPTIONS.get(p["slug"], p["description"])
    assert len(p["title"]) <= 60, (p["slug"], len(p["title"]))
    pk = ph.PRODUCT_PHOTOS[p["slug"]]
    p["photo_hero"] = ph.img(pk, (4, 3), "(max-width: 700px) 100vw, 420px", eager=True)
    p["photo_finder"] = ph.img(pk, (4, 3), "(max-width: 800px) 100vw, 440px")
for f in FRACTIONS:
    f["href"] = by_slug[f["slug"]]["href"] if f["slug"] else None

apps_by_slug = {a["slug"]: a for a in APPLICATIONS}
for a in APPLICATIONS:
    a.update(APP_POS[a["slug"]])
    a["href"] = f"/applications/{a['slug']}/"
    a["icon_svg"] = ill.icon(a["icon"])
    a["title"] = TITLES.get(a["slug"], a["title"])
    a["description"] = DESCRIPTIONS.get(a["slug"], a["description"])
    a["prod_names"] = ", ".join(by_slug[s]["h1"] for s in a["products"])
    pk = ph.APP_PHOTOS[a["slug"]]
    a["photo_card"] = ph.img(pk, (4, 3), "(max-width: 640px) 50vw, (max-width: 1080px) 33vw, 240px", alt="")
    a["photo_thumb"] = ph.img(pk, (1, 1), "72px", widths=(160, 320), alt="")
    a["photo_hero"] = ph.img(pk, (16, 7), "100vw", eager=True, widths=(800, 1200, 1800, 2400))

science = {g["slug"]: g for g in GUIDES + SCIENCE_EXTRA}
science = [science[s] for s in SCIENCE_ORDER]
for g in science:
    g["href"] = f"/science/{g['slug']}/"
    g["icon_svg"] = ill.icon(g.get("icon") or SCIENCE_ICONS[g["slug"]])
    g["title"] = SCIENCE_TITLES.get(g["slug"]) or TITLES.get(g["slug"], g["title"])
    g["description"] = DESCRIPTIONS.get(g["slug"], g["description"])
    pk = ph.SCIENCE_PHOTOS[g["slug"]]
    g["photo_card"] = ph.img(pk, (16, 10), "(max-width: 600px) 100vw, 380px", alt="")
    g["photo_hero"] = ph.img(pk, (16, 7), "100vw", eager=True, widths=(800, 1200, 1800, 2400))

for p in products:
    for s in p["related"]:
        assert s in by_slug, (p["slug"], s)
    for s in p["apps"]:
        assert s in apps_by_slug, (p["slug"], s)

families = []
for k in FAMILY_ORDER:
    fp = FAMILY_POS[k]
    families.append({"key": k, "name": fp["name"], "blurb": fp["blurb"], "products": [p for p in products if p["family"] == k],
                     "photo": ph.img(ph.FAMILY_PHOTOS[k], (16, 9), "(max-width: 640px) 100vw, 300px", alt="")})
FAMILY_NAME = {f["key"]: f["name"] for f in families}

DIAGRAMS = {
    "mechanism": ill.mechanism(),
    "trp": ill.trp(),
    "lateblowing": ill.lateblowing(),
    "composition": ill.composition_figure(FRACTIONS),
}
LINK_MAP = {f"/products/{p['slug']}/": p["href"] for p in products}


def render_body(s):
    s = re.sub(r"\[\[diagram:(\w+)\]\]", lambda m: DIAGRAMS[m.group(1)], s)
    s = re.sub(r'href="(/products/[^"#]+/)', lambda m: f'href="{LINK_MAP.get(m.group(1), m.group(1))}', s)
    s = s.replace('href="/guides/', 'href="/science/').replace('href="/request/', 'href="/ask/')
    s = s.replace('<table class="spec compare">', '<div class="table-scroll"><table class="spec compare">')
    s = re.sub(r'(<table class="spec compare">.*?</table>)', r'\1</div>', s, flags=re.S)
    return s


env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]),
                  trim_blocks=True, lstrip_blocks=True)
VERSION = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M")
COMMON = dict(shelf_note=SHELF_NOTE, site_name=SITE, version=VERSION, year=2026, reviewed=REVIEWED, fractions=FRACTIONS,
              families=families, products=products, by_slug=by_slug, applications=APPLICATIONS,
              science=science, all_products=products)
pages = []


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s))).strip()


def ld(obj):
    return json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False).replace("</", "<\\/")


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + h} for i, (n, h) in enumerate(items)]}


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def full_title(t):
    suffix = " | Egg White Science"
    return t + suffix if len(t) + len(suffix) <= 66 else t


def write(path, template, priority=0.6, **ctx):
    out = OUT / "404.html" if path == "/404" else OUT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    ctx.setdefault("canonical", BASE + path)
    out.write_text(env.get_template(template).render(**COMMON, **ctx), encoding="utf-8")
    if path != "/404":
        pages.append((path, priority))


# ---------------------------------------------------------------- build
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
shutil.copytree(ROOT / "static", OUT / "static")

def safe_json(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


egg_json = safe_json({f["key"]: {"name": f["name"], "pct": f["pct_label"], "role": EGG_ROLES[f["key"]],
                                 "href": f["href"], "cta": f"Explore {f['name'].lower()}" if f["href"] else ""} for f in FRACTIONS})
problems = []
for pid, q, slug, why in PROBLEMS:
    pr = by_slug[slug]
    problems.append({"id": pid, "q": q, "slug": slug, "h1": pr["h1"], "name": pr["name"], "why": why,
                     "href": pr["href"], "photo": pr["photo_finder"]})
finder_json = safe_json({p["id"]: p for p in problems})

shelf = []
for e in SHELF:
    pr = by_slug[e["ingredient"]]
    shelf.append({**e, "ing_href": pr["href"], "icon_svg": ill.icon(e["icon"])})
LYSO_FAMILY = {p["slug"] for p in products if p["family"] == "lysozyme"}
def shelf_for(slug):
    if slug == "lysozyme":
        return [e for e in shelf if e["ingredient"] in LYSO_FAMILY]
    return [e for e in shelf if e["ingredient"] == slug]

website_ld = {"@type": "WebSite", "@id": BASE + "/#site", "name": SITE, "url": BASE + "/",
              "publisher": {"@id": ORG["@id"]}, "inLanguage": "en"}

write("/", "home.html", 1.0, section="home",
      page_title="Egg White Science: lysozyme, egg proteins and enzymes",
      description="The science of egg-white proteins and enzymes: how lysozyme, ovotransferrin, avidin and trypsin work, and how food, feed and pharma companies use them.",
      egg_chart=ill.egg_chart(FRACTIONS), mechanism=DIAGRAMS["mechanism"],
      egg_roles=EGG_ROLES, egg_json=egg_json, problems=problems, finder_json=finder_json, shelf=shelf,
      history_photo=ph.img("antique_scope", (4, 3), "(max-width: 860px) 100vw, 50vw", alt=""),
      jsonld=[ld(ORG), ld(website_ld)])

write("/products/", "pages.html", 0.9, section="products", kind="products_index",
      heading="Products", tagline="Every ingredient, explained by what it is and what it does. Each page links to Bioseutica for specifications and ordering.",
      crumbs=[("Home", "/"), ("Products", None)], hero_icon=ill.icon("egg"), hero_photo=ph.img("eggshell", (16, 7), "100vw", eager=True, widths=(800, 1200, 1800, 2400)),
      page_title=full_title("Egg-white proteins, lysozyme and enzymes explained"),
      description="Lysozyme for cheese, wine, beer and feed; ovotransferrin, ovalbumin, ovomucoid and avidin; NA2R®; trypsin, pancreatin and PLA2. What each is and does.",
      jsonld=[ld(breadcrumb([("Home", "/"), ("Products", "/products/")]))])

for p in products:
    fam = FAMILY_NAME[p["family"]]
    crumbs = [("Home", "/"), (fam, f"/products/#{p['family']}"), (p["h1"], p["href"])]
    page_ld = {"@type": "WebPage", "name": p["h1"], "description": strip_tags(p["lede"]), "url": BASE + p["href"],
               "publisher": {"@id": ORG["@id"]}, "isPartOf": {"@id": BASE + "/#site"},
               "about": {"@type": "Product", "name": strip_tags(p["name"]), "brand": {"@type": "Brand", "name": "Bioseutica"},
                         "manufacturer": {"@id": ORG["@id"]}, "url": p["official"]}}
    blocks = [ld(page_ld), ld(breadcrumb(crumbs))] + ([ld(faq_ld(p["faqs"]))] if p["faqs"] else [])
    write(p["href"], "product.html", 0.8, section="products", p=p, family_name=fam,
          page_title=full_title(p["title"]), description=p["description"],
          fraction=FRACTION_BY_KEY.get(p["fraction"]) if p["fraction"] else None,
          body=render_body(p["body"]), apps=[apps_by_slug[a] for a in p["apps"]],
          related=[by_slug[s] for s in p["related"]], shelf_items=shelf_for(p["slug"]), jsonld=blocks)

write("/applications/", "pages.html", 0.9, section="applications", kind="applications_index",
      heading="Applications", tagline="What each protein and enzyme does in brewing, winemaking, cheese, food, feed, supplements, the lab and medicine.",
      crumbs=[("Home", "/"), ("Applications", None)], hero_icon=ill.icon("food"), hero_photo=ph.img("cheese_shelves", (16, 7), "100vw", eager=True, widths=(800, 1200, 1800, 2400)),
      page_title=full_title("Applications of egg-white proteins and enzymes"),
      description="How lysozyme, egg-white proteins and enzymes are used in brewing, wine, cheese, food, animal nutrition, supplements, cell culture, diagnostics and pharma.",
      jsonld=[ld(breadcrumb([("Home", "/"), ("Applications", "/applications/")]))])
for a in APPLICATIONS:
    crumbs = [("Home", "/"), ("Applications", "/applications/"), (a["name"], a["href"])]
    write(a["href"], "pages.html", 0.8, section="applications", kind="application",
          heading=a["name"], tagline=a["lede"], body=render_body(a["body"]), faqs=a["faqs"],
          page_products=[by_slug[s] for s in a["products"]], show_form=True, hero_icon=a["icon_svg"], hero_photo=a["photo_hero"],
          official=a["official"], official_intro="Bioseutica's view of this market:", official_label=f"{a['name']} on bioseutica.com",
          crumbs=crumbs[:-1] + [(a["name"], None)], page_title=full_title(a["title"]), description=a["description"],
          jsonld=[ld(breadcrumb(crumbs)), ld(faq_ld(a["faqs"]))])

write("/science/", "pages.html", 0.8, section="science", kind="science_index",
      heading="Science", tagline="How egg-white proteins and enzymes work, where they came from and how they are regulated.",
      crumbs=[("Home", "/"), ("Science", None)], hero_icon=ill.icon("lysozyme"), hero_photo=ph.img("microscope", (16, 7), "100vw", eager=True, widths=(800, 1200, 1800, 2400)),
      page_title=full_title("The science of lysozyme and egg-white proteins"),
      description="Explainers on lysozyme's history and mechanism, the proteins in egg white, ovotransferrin vs. lactoferrin, trypsin grades and lysozyme regulation.",
      jsonld=[ld(breadcrumb([("Home", "/"), ("Science", "/science/")]))])
for g in science:
    crumbs = [("Home", "/"), ("Science", "/science/"), (g["name"], g["href"])]
    article = {"@type": "Article", "headline": g["title"], "description": g["description"], "author": {"@id": ORG["@id"]},
               "publisher": {"@id": ORG["@id"]}, "datePublished": REVIEWED_ISO, "dateModified": REVIEWED_ISO,
               "mainEntityOfPage": BASE + g["href"], "inLanguage": "en"}
    write(g["href"], "pages.html", 0.8, section="history" if g["slug"] == "history-of-lysozyme" else "science", kind="science",
          heading=g["name"], tagline=g["lede"], body=render_body(g["body"]), faqs=g["faqs"],
          page_products=[by_slug[s] for s in g["products"]], hero_icon=g["icon_svg"], hero_photo=g["photo_hero"],
          crumbs=crumbs[:-1] + [(g["name"], None)], og_type="article",
          page_title=full_title(g["title"]), description=g["description"],
          jsonld=[ld(article), ld(breadcrumb(crumbs)), ld(faq_ld(g["faqs"]))])

ABOUT = render_body((ROOT / "content" / "about.html").read_text(encoding="utf-8"))
write("/about/", "pages.html", 0.5, section="about", kind="about", heading="About Egg White Science",
      tagline="Who publishes this site, and the company behind the proteins.", body=ABOUT, hero_icon=ill.icon("history"), hero_photo=ph.img("egg_cracked", (16, 7), "100vw", eager=True, widths=(800, 1200, 1800, 2400)),
      crumbs=[("Home", "/"), ("About", None)],
      official="https://www.bioseutica.com/the-group/about-us", official_intro="More about the group:", official_label="Bioseutica on bioseutica.com",
      page_title=full_title("About Egg White Science and Bioseutica"),
      description="Egg White Science is published by Bioseutica BV (Zeewolde, NL): history since 1947, group companies, certifications and contact details.",
      jsonld=[ld(ORG), ld(breadcrumb([("Home", "/"), ("About", "/about/")]))])

write("/ask/", "pages.html", 0.6, section="ask", kind="ask", heading="Ask a specialist",
      tagline="Questions about an ingredient, an application or the science? Bioseutica's technical team will reply.",
      body="<p>Choose an ingredient if you know which one you're asking about, or describe your application. For specifications and ordering, you can also go straight to <a href=\"https://www.bioseutica.com/products\">Bioseutica's product pages</a>, email <a href=\"mailto:contact@bioseutica.com\">contact@bioseutica.com</a> or call +31 36 522 6300.</p>",
      show_form=True, form_heading="Your question", crumbs=[("Home", "/"), ("Ask a specialist", None)], hero_icon=ill.icon("brain"),
      page_title=full_title("Ask a specialist about egg-white proteins"),
      description="Ask Bioseutica's technical team about lysozyme, egg-white proteins, NA2R® or enzymes, including documents, samples and how to formulate with them.",
      jsonld=[ld(breadcrumb([("Home", "/"), ("Ask a specialist", "/ask/")]))])

PRIVACY = (ROOT / "content" / "privacy.html").read_text(encoding="utf-8").replace("the request form on this site", "the question form on Egg White Science")
write("/privacy/", "pages.html", 0.2, section="privacy", kind="privacy", heading="Privacy notice",
      body=PRIVACY, crumbs=[("Home", "/"), ("Privacy", None)],
      page_title=full_title("Privacy notice"),
      description="How Egg White Science handles the details you send through its question form. No cookies and no tracking.", jsonld=[])

write("/404", "pages.html", section="", kind="404", heading="That page isn't here",
      body='<p>The address may have changed. Try <a href="/products/">products</a>, <a href="/applications/">applications</a> or the <a href="/">home page</a>.</p>',
      page_title="Page not found | Egg White Science", description="Page not found.", jsonld=[], canonical=BASE + "/404")

# Redirects from v1 URLs, and the production-host noindex exemption
redirects = [{"source": f"/products/{p['slug']}/", "destination": p["href"], "permanent": True}
             for p in products if p["slug"] != p["url"]]
redirects += [{"source": "/guides/:slug/", "destination": "/science/:slug/", "permanent": True},
              {"source": "/guides/", "destination": "/science/", "permanent": True},
              {"source": "/request/", "destination": "/ask/", "permanent": True}]
vj = json.loads((ROOT / "vercel.json").read_text())
vj["redirects"] = redirects
for h in vj["headers"]:
    for m in h.get("missing", []):
        if m.get("type") == "host":
            m["value"] = "(www\\.)?eggwhitescience\\.com"
(ROOT / "vercel.json").write_text(json.dumps(vj, indent=2) + "\n")

# ---------------------------------------------------------------- crawl files
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
urls = "\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{REVIEWED_ISO}</lastmod><priority>{pr:.1f}</priority></url>" for p, pr in pages)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n', encoding="utf-8")
llms = ["# Egg White Science", "",
        "> Explainers on egg-white proteins (lysozyme, ovotransferrin, ovalbumin, ovomucoid, avidin), egg-white hydrolysates, "
        "and allied enzymes (trypsin, pancreatin, phospholipase A2): what they are, how they work, where they are used, and their history. "
        "Published by Bioseutica BV, Zeewolde, the Netherlands. B2B audience. Product specifications and ordering: https://www.bioseutica.com/products", "",
        "## Science"] + [f"- [{g['name']}]({BASE}{g['href']}): {g['lede']}" for g in science]
llms += ["", "## Applications"] + [f"- [{a['name']}]({BASE}{a['href']}): {a['lede']}" for a in APPLICATIONS]
llms += ["", "## Products"] + [f"- [{p['h1']} ({strip_tags(p['name'])})]({BASE}{p['href']}): {p['tagline']}" for p in products]
llms += ["", "## Contact", f"- [Ask a specialist]({BASE}/ask/)", "- Email: contact@bioseutica.com", ""]
(OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")

print(f"Built {len(pages)} pages into {OUT} for {BASE}")
