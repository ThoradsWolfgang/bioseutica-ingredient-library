#!/usr/bin/env python3
"""Build the Bioseutica Ingredient Library into ./public.

Usage: python3 build.py [--base https://bioseuticaingredients.com]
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
from content.seo import TITLES, DESCRIPTIONS

ROOT = Path(__file__).parent
OUT = ROOT / "public"
REVIEWED = "December 2026"
REVIEWED_ISO = "2026-12-02"

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="https://bioseuticaingredients.com")
args = ap.parse_args()
BASE = args.base.rstrip("/")

ORDER = [
    "lysozyme", "lysolac", "lysovin", "lysobier", "inovapure", "entegard", "api-lysozyme",
    "ovotransferrin", "ovalbumin", "ovomucoid", "avidin", "affiavidin",
    "na2r", "lysoht", "lysoguard-acnegel", "lysoguard-immune",
    "trypsin", "trypsin-i", "trypsin-ii", "trypsin-iv", "trypsin-1-250", "trypsin-vi",
    "trypsin-se-pancreatin", "phospholipase-a2", "aquatryp",
    "amcipatricin",
]
FAMILIES = [
    ("lysozyme", "Lysozyme range"),
    ("egg-proteins", "Egg-white proteins"),
    ("specialties", "Specialty ingredients"),
    ("enzymes", "Enzymes"),
    ("pipeline", "Pipeline"),
]
FAMILY_NAME = dict(FAMILIES)
SOURCE_SHORT = {
    "na2r": "Egg-white hydrolysate",
    "lysoguard-acnegel": "Egg-white proteins",
    "lysoguard-immune": "Egg-white lysozyme, zinc",
    "aquatryp": "Cold-water aquatic source",
    "amcipatricin": "Semi-synthetic",
}

# Approximate share of hen egg-white protein. Ovalbumin, ovotransferrin and ovomucoid
# shares as stated by Bioseutica; lysozyme and avidin are standard literature values.
FRACTIONS = [
    {"key": "ovalbumin", "name": "Ovalbumin", "pct": 54, "pct_label": "54%", "slug": "ovalbumin",
     "uses": "Model antigen, lab standard, BSA alternative"},
    {"key": "ovotransferrin", "name": "Ovotransferrin", "pct": 13, "pct_label": "13%", "slug": "ovotransferrin",
     "uses": "Lactoferrin alternative, natural antimicrobial, emulsifier"},
    {"key": "ovomucoid", "name": "Ovomucoid", "pct": 11, "pct_label": "11%", "slug": "ovomucoid",
     "uses": "Serum-free trypsin inhibitor, egg allergen Gal d 1"},
    {"key": "lysozyme", "name": "Lysozyme", "pct": 3.5, "pct_label": "3.5%", "slug": "lysozyme",
     "uses": "Cheese, wine, beer, feed, pharma and personal care"},
    {"key": "avidin", "name": "Avidin", "pct": 0.05, "pct_label": "0.05%", "slug": "avidin",
     "uses": "Biotin binding for assays and purification"},
    {"key": "other", "name": "Other proteins", "pct": 18.45, "pct_label": "18%", "slug": None,
     "uses": "Ovomucin, ovoglobulins and minor proteins"},
]
FRACTION_BY_KEY = {f["key"]: f for f in FRACTIONS}

ORG = {
    "@type": "Organization",
    "@id": "https://www.bioseutica.com/#org",
    "name": "Bioseutica BV",
    "url": "https://www.bioseutica.com",
    "email": "contact@bioseutica.com",
    "telephone": "+31 36 522 6300",
    "address": {"@type": "PostalAddress", "streetAddress": "Landbouwweg 83", "postalCode": "3899 BD",
                "addressLocality": "Zeewolde", "addressCountry": "NL"},
    "subOrganization": [
        {"@type": "Organization", "name": "Neova Technologies Inc.", "address": {"@type": "PostalAddress", "addressLocality": "Abbotsford", "addressCountry": "CA"}},
        {"@type": "Organization", "name": "Fordras SA", "address": {"@type": "PostalAddress", "addressLocality": "Lugano", "addressCountry": "CH"}},
        {"@type": "Organization", "name": "Healiva SA", "address": {"@type": "PostalAddress", "addressLocality": "Lugano", "addressCountry": "CH"}},
    ],
}

# ---------------------------------------------------------------- data prep
for item in P_LYS + P_EGG + P_ENZ + APPLICATIONS + GUIDES:
    item["title"] = TITLES.get(item["slug"], item["title"])
    item["description"] = DESCRIPTIONS.get(item["slug"], item["description"])
products = {p["slug"]: p for p in P_LYS + P_EGG + P_ENZ}
missing = set(ORDER) ^ set(products)
assert not missing, f"order/product mismatch: {missing}"
products = [products[s] for s in ORDER]
by_slug = {p["slug"]: p for p in products}
apps_by_slug = {a["slug"]: a for a in APPLICATIONS}

for p in products:
    assert p["family"] in FAMILY_NAME, p["slug"]
    for s in p["related"]:
        assert s in by_slug, (p["slug"], s)
    for a in p["apps"]:
        assert a in apps_by_slug, (p["slug"], a)
    if p["slug"] in SOURCE_SHORT:
        p["source_short"] = SOURCE_SHORT[p["slug"]]
    elif p["family"] in ("lysozyme", "egg-proteins") or p["slug"] == "lysoht":
        p["source_short"] = "Hen egg white"
    else:
        p["source_short"] = "Porcine pancreas"
    p["app_names"] = [apps_by_slug[a]["name"] for a in p["apps"]]
    text = " ".join([p["name"], p["tagline"], p["lede"], p["source_short"], " ".join(p["app_names"]),
                     " ".join(f"{k} {v}" for k, v in p["facts"]), re.sub("<[^>]+>", " ", p["body"])])
    p["search_text"] = re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", text))).lower()

for a in APPLICATIONS:
    for s in a["products"]:
        assert s in by_slug, (a["slug"], s)
for g in GUIDES:
    for s in g["products"]:
        assert s in by_slug, (g["slug"], s)

families = [{"key": k, "name": n, "products": [p for p in products if p["family"] == k]} for k, n in FAMILIES]

env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]),
                  trim_blocks=True, lstrip_blocks=True)
VERSION = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M")
COMMON = dict(version=VERSION, year=2026, reviewed=REVIEWED, nav_apps=APPLICATIONS[:6],
              fractions=FRACTIONS, families=families, products=products, by_slug=by_slug,
              applications=APPLICATIONS, guides=GUIDES, all_products=products)

pages = []  # (path, priority) for the sitemap


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s))).strip()


def ld(obj):
    obj = {"@context": "https://schema.org", **obj}
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + h} for i, (n, h) in enumerate(items)]}


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def full_title(t):
    suffix = " | Bioseutica"
    return t + suffix if len(t) + len(suffix) <= 65 else t


def write(path, template, priority=0.6, **ctx):
    out = OUT / path.strip("/") / "index.html" if path != "/404" else OUT / "404.html"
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

website_ld = {"@type": "WebSite", "@id": BASE + "/#site", "name": "Bioseutica Ingredient Library", "url": BASE + "/",
              "publisher": {"@id": ORG["@id"]}, "inLanguage": "en"}

# Home
write("/", "home.html", 1.0, section="home",
      page_title="Bioseutica Ingredient Library: egg proteins and enzymes",
      description="Specs, applications and regulatory status for Bioseutica's lysozyme, egg-white proteins, NA2R® and enzymes, for food, feed, pharma and lab buyers.",
      jsonld=[ld({**ORG}), ld(website_ld), ld({"@type": "ItemList", "name": "Bioseutica ingredients", "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "url": f"{BASE}/products/{p['slug']}/", "name": p["name"]} for i, p in enumerate(products)]})])

# Products index
write("/products/", "pages.html", 0.9, section="products", kind="products_index",
      heading="All ingredients", tagline="Lysozyme products, egg-white proteins, specialty ingredients and enzymes from the Bioseutica group.",
      crumbs=[("Library", "/"), ("Products", None)],
      page_title=full_title("All ingredients: lysozyme, egg proteins, enzymes"),
      description="The complete Bioseutica catalog of 25 ingredients: lysozyme for cheese, wine, beer and feed, egg-white proteins, NA2R®, trypsin grades, PLA2 and more.",
      jsonld=[ld(breadcrumb([("Library", "/"), ("Products", "/products/")]))])

# Product pages
for p in products:
    fam = FAMILY_NAME[p["family"]]
    crumbs = [("Library", "/"), (fam, f"/products/#{p['family']}"), (strip_tags(p["name"]), f"/products/{p['slug']}/")]
    props = [{"@type": "PropertyValue", "name": k, "value": v} for k, v in p["facts"]]
    product_ld = {"@type": "Product", "name": strip_tags(p["name"]), "description": strip_tags(p["lede"]),
                  "url": f"{BASE}/products/{p['slug']}/", "category": fam,
                  "brand": {"@type": "Brand", "name": "Bioseutica"}, "manufacturer": {"@id": ORG["@id"]},
                  "additionalProperty": props, "sameAs": p["official"]}
    blocks = [ld(product_ld), ld(breadcrumb(crumbs))]
    if p["faqs"]:
        blocks.append(ld(faq_ld(p["faqs"])))
    body = p["body"].replace('<table class="spec compare">', '<div class="table-scroll"><table class="spec compare">')
    body = re.sub(r'(<table class="spec compare">.*?</table>)', r'\1</div>', body, flags=re.S)
    write(f"/products/{p['slug']}/", "product.html", 0.8, section="products", p=p, family_name=fam,
          page_title=full_title(p["title"]), description=p["description"], og_type="product",
          fraction=FRACTION_BY_KEY.get(p["fraction"]) if p["fraction"] else None,
          body=body, apps=[apps_by_slug[a] for a in p["apps"]],
          related=[by_slug[s] for s in p["related"]], jsonld=blocks)

# Applications
write("/applications/", "pages.html", 0.8, section="applications", kind="applications_index",
      heading="Applications", tagline="Find the right ingredient by the industry you work in.",
      crumbs=[("Library", "/"), ("Applications", None)],
      items=[{"href": f"/applications/{a['slug']}/", "name": a["name"], "lede": a["lede"],
              "prods": ", ".join(strip_tags(by_slug[s]["name"]) for s in a["products"])} for a in APPLICATIONS],
      page_title=full_title("Applications: beer, wine, cheese, feed, cell culture"),
      description="Bioseutica ingredients by application: brewing, wine, cheese, food, animal nutrition, supplements, cell culture, diagnostics, pharma and personal care.",
      jsonld=[ld(breadcrumb([("Library", "/"), ("Applications", "/applications/")]))])
for a in APPLICATIONS:
    crumbs = [("Library", "/"), ("Applications", "/applications/"), (a["name"], f"/applications/{a['slug']}/")]
    write(f"/applications/{a['slug']}/", "pages.html", 0.7, section="applications", kind="application",
          heading=a["name"], tagline=a["lede"], body=a["body"], faqs=a["faqs"],
          page_products=[by_slug[s] for s in a["products"]], show_form=True,
          official=a["official"], official_label=f"{a['name']} on bioseutica.com",
          crumbs=[(n, h) for n, h in crumbs[:-1]] + [(a["name"], None)],
          page_title=full_title(a["title"]), description=a["description"],
          jsonld=[ld(breadcrumb(crumbs)), ld(faq_ld(a["faqs"]))])

# Guides
write("/guides/", "pages.html", 0.7, section="guides", kind="guides_index",
      heading="Guides", tagline="Longer answers to the questions buyers ask most.",
      crumbs=[("Library", "/"), ("Guides", None)],
      items=[{"href": f"/guides/{g['slug']}/", "name": g["name"], "lede": g["lede"]} for g in GUIDES],
      page_title=full_title("Guides to lysozyme, ovotransferrin and trypsin"),
      description="Guides to lysozyme, its regulatory status, ovotransferrin compared with lactoferrin, and how to choose a trypsin grade.",
      jsonld=[ld(breadcrumb([("Library", "/"), ("Guides", "/guides/")]))])
for g in GUIDES:
    crumbs = [("Library", "/"), ("Guides", "/guides/"), (g["name"], f"/guides/{g['slug']}/")]
    body = g["body"].replace('<table class="spec compare">', '<div class="table-scroll"><table class="spec compare">')
    body = re.sub(r'(<table class="spec compare">.*?</table>)', r'\1</div>', body, flags=re.S)
    article = {"@type": "Article", "headline": g["title"], "description": g["description"],
               "author": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]},
               "datePublished": REVIEWED_ISO, "dateModified": REVIEWED_ISO,
               "mainEntityOfPage": f"{BASE}/guides/{g['slug']}/", "inLanguage": "en"}
    write(f"/guides/{g['slug']}/", "pages.html", 0.7, section="guides", kind="guide",
          heading=g["name"], lede=g["lede"], body=body, faqs=g["faqs"],
          page_products=[by_slug[s] for s in g["products"]], products_heading="Ingredients covered in this guide",
          crumbs=[(n, h) for n, h in crumbs[:-1]] + [(g["name"], None)], og_type="article",
          page_title=full_title(g["title"]), description=g["description"],
          jsonld=[ld(article), ld(breadcrumb(crumbs)), ld(faq_ld(g["faqs"]))])

# About
ABOUT = (ROOT / "content" / "about.html").read_text(encoding="utf-8")
write("/about/", "pages.html", 0.5, section="about", kind="about", heading="About Bioseutica",
      tagline="A group of protein and enzyme manufacturers with roots going back to 1947.",
      body=ABOUT, crumbs=[("Library", "/"), ("About", None)],
      official="https://www.bioseutica.com/the-group/about-us", official_label="The Bioseutica group on bioseutica.com",
      page_title=full_title("About Bioseutica: history, group, certifications"),
      description="Bioseutica BV (Zeewolde, NL) and group companies Neova Technologies, Fordras and Healiva: history since 1947, certifications and contact details.",
      jsonld=[ld({**ORG}), ld(breadcrumb([("Library", "/"), ("About", "/about/")]))])

# Request
write("/request/", "pages.html", 0.6, section="request", kind="request", heading="Request a spec sheet, sample or quote",
      tagline="One form for documents, samples, pricing and technical questions on any Bioseutica ingredient.",
      body="<p>Pick a product if you know which one you need, or leave it blank and describe your application. You can also email <a href=\"mailto:contact@bioseutica.com\">contact@bioseutica.com</a> or call +31 36 522 6300.</p>",
      show_form=True, form_heading="Your request", crumbs=[("Library", "/"), ("Request", None)],
      page_title=full_title("Request a spec sheet, sample or quote"),
      description="Request technical data sheets, samples, quotes or technical support for any Bioseutica ingredient.",
      jsonld=[ld(breadcrumb([("Library", "/"), ("Request", "/request/")]))])

# Privacy
PRIVACY = (ROOT / "content" / "privacy.html").read_text(encoding="utf-8")
write("/privacy/", "pages.html", 0.2, section="privacy", kind="privacy", heading="Privacy notice",
      body=PRIVACY, crumbs=[("Library", "/"), ("Privacy", None)],
      page_title=full_title("Privacy notice"),
      description="How the Bioseutica Ingredient Library handles the details you send through its request form.",
      jsonld=[])

# 404
write("/404", "pages.html", section="", kind="404", heading="That page isn't here",
      body='<p>The address may have changed. Try the <a href="/products/">full ingredient list</a> or <a href="/">start from the library home</a>.</p>',
      page_title="Page not found | Bioseutica Ingredient Library", description="Page not found.", jsonld=[],
      canonical=BASE + "/404")

# ---------------------------------------------------------------- crawl files
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")

urls = "\n".join(
    f"  <url><loc>{BASE}{path}</loc><lastmod>{REVIEWED_ISO}</lastmod><priority>{pri:.1f}</priority></url>"
    for path, pri in pages)
(OUT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
    encoding="utf-8")

llms = [
    "# Bioseutica Ingredient Library",
    "",
    "> Reference pages for the Bioseutica group's ingredients: egg-white lysozyme products (cheese, wine, beer, feed, pharma), "
    "egg-white proteins (ovotransferrin, ovalbumin, ovomucoid, avidin), the NA2R® nootropic, porcine trypsin grades, "
    "pancreatin, phospholipase A2 and AQUATRYP™. Published by Bioseutica BV, Zeewolde, the Netherlands. B2B only.",
    "",
    "Official product pages are on https://www.bioseutica.com. Each page below summarizes specifications, applications, regulatory status and buyer FAQs.",
    "",
    "## Products",
]
for fam in families:
    for p in fam["products"]:
        llms.append(f"- [{strip_tags(p['name'])}]({BASE}/products/{p['slug']}/): {p['tagline']}")
llms += ["", "## Applications"] + [f"- [{a['name']}]({BASE}/applications/{a['slug']}/): {a['lede']}" for a in APPLICATIONS]
llms += ["", "## Guides"] + [f"- [{g['name']}]({BASE}/guides/{g['slug']}/): {g['lede']}" for g in GUIDES]
llms += ["", "## Contact", "- [Request a spec sheet, sample or quote](" + BASE + "/request/)", "- Email: contact@bioseutica.com", ""]
(OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")

print(f"Built {len(pages)} pages into {OUT} for {BASE}")
