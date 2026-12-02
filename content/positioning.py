"""Science-first positioning, so Egg White Science doesn't compete with bioseutica.com.

Each product page leads with the science (the H1, the URL and the search title), names
the Bioseutica product as a label, and sends readers to bioseutica.com for specifications,
documents and ordering. Fields:
  url   -- path segment under /products/
  h1    -- what the page is about, in plain science terms
  icon  -- illustration key (see illustrations.py)
  title -- search title, 60 characters or fewer, never starting with a brand name
"""

PRODUCT_POS = {
    "lysozyme": dict(url="lysozyme", h1="Lysozyme", icon="lysozyme",
        title="Lysozyme: the egg-white enzyme and how it is used"),
    "lysolac": dict(url="lysozyme-for-cheese", h1="Lysozyme for cheese", icon="cheese",
        title="Lysozyme in cheese: how it prevents late blowing"),
    "lysovin": dict(url="lysozyme-for-wine", h1="Lysozyme for wine", icon="wine",
        title="Lysozyme in wine: controlling MLF with less SO₂"),
    "lysobier": dict(url="lysozyme-for-beer", h1="Lysozyme for beer", icon="beer",
        title="Lysozyme in beer: stopping lactic acid bacteria"),
    "inovapure": dict(url="feed-grade-lysozyme", h1="Feed-grade lysozyme", icon="animal",
        title="Feed-grade lysozyme for livestock and pet food"),
    "entegard": dict(url="lysozyme-feed-additives", h1="Lysozyme feed additives", icon="animal",
        title="Lysozyme feed additives for antibiotic-free farming"),
    "api-lysozyme": dict(url="pharmaceutical-lysozyme", h1="Pharmaceutical-grade lysozyme", icon="pharma",
        title="Pharmaceutical-grade lysozyme as an active ingredient"),
    "lysoht": dict(url="heat-treated-lysozyme", h1="Heat-treated lysozyme", icon="lysozyme",
        title="Heat-treated lysozyme with antiviral activity in vitro"),
    "lysoguard-acnegel": dict(url="egg-protein-blemish-gel", h1="An egg-protein anti-blemish gel", icon="care",
        title="Lysozyme and ovotransferrin in anti-blemish skin care"),
    "lysoguard-immune": dict(url="lysozyme-zinc-immune", h1="Lysozyme and zinc for immune formulas", icon="capsule",
        title="Lysozyme with zinc for immune and gut-health formulas"),
    "na2r": dict(url="egg-white-hydrolysate-nootropic", h1="An egg-white hydrolysate for mood and focus", icon="brain",
        title="Egg-white hydrolysate, tryptophan and the Trp:LNAA ratio"),
    "avidin": dict(url="avidin", h1="Avidin", icon="assay",
        title="Avidin: the egg-white protein that binds biotin"),
    "affiavidin": dict(url="modified-avidin", h1="Modified avidin, ready to use", icon="assay",
        title="Modified avidin with enhanced biotin affinity"),
    "ovotransferrin": dict(url="ovotransferrin", h1="Ovotransferrin", icon="iron",
        title="Ovotransferrin (conalbumin): egg white's lactoferrin"),
    "ovalbumin": dict(url="ovalbumin", h1="Ovalbumin", icon="assay",
        title="Ovalbumin: egg white's main protein, in the lab"),
    "ovomucoid": dict(url="ovomucoid", h1="Ovomucoid", icon="cells",
        title="Ovomucoid: egg white's natural trypsin inhibitor"),
    "trypsin": dict(url="trypsin", h1="Trypsin", icon="enzyme",
        title="Trypsin grades explained: purity, chymotrypsin, endotoxin"),
    "trypsin-i": dict(url="high-purity-trypsin", h1="High-purity trypsin (USP/EP)", icon="assay",
        title="High-purity trypsin for mass spec and regulated culture"),
    "trypsin-ii": dict(url="low-chymotrypsin-trypsin", h1="Low-chymotrypsin trypsin", icon="enzyme",
        title="Low-chymotrypsin trypsin for culture and food hydrolysis"),
    "trypsin-iv": dict(url="low-endotoxin-trypsin", h1="Low-endotoxin trypsin for vaccine production", icon="cells",
        title="Low-endotoxin trypsin for vaccine production"),
    "trypsin-1-250": dict(url="trypsin-1-250", h1="Trypsin 1:250 for cell dissociation", icon="cells",
        title="Trypsin 1:250 for cell dissociation and proteomics"),
    "trypsin-vi": dict(url="trypsin-chymotrypsin-food", h1="Trypsin and chymotrypsin for food processing", icon="food",
        title="Trypsin and chymotrypsin for whey and food hydrolysis"),
    "trypsin-se-pancreatin": dict(url="pancreatin", h1="Pancreatin", icon="capsule",
        title="Pancreatin: the full set of pancreatic enzymes"),
    "phospholipase-a2": dict(url="phospholipase-a2", h1="Phospholipase A2", icon="food",
        title="Phospholipase A2: heat-stable egg yolk and emulsions"),
    "aquatryp": dict(url="cold-water-trypsin", h1="Cold-water trypsin for cell detachment", icon="cells",
        title="Cold-water trypsin: room-temperature cell detachment"),
    "amcipatricin": dict(url="amcipatricin", h1="A water-soluble polyene antifungal", icon="pharma",
        title="Amcipatricin: a water-soluble polyene antifungal"),
}

APP_POS = {
    "brewing": dict(icon="beer", short="Protecting unpasteurized and non-alcoholic beer"),
    "winemaking": dict(icon="wine", short="Malolactic control with less sulfite"),
    "cheesemaking": dict(icon="cheese", short="Stopping late blowing in hard cheese"),
    "food-preservation": dict(icon="food", short="Natural antimicrobials and processing enzymes"),
    "animal-nutrition": dict(icon="animal", short="Gut health without antibiotics"),
    "supplements-nootropics": dict(icon="brain", short="Mood, focus, immunity and digestion"),
    "cell-culture": dict(icon="cells", short="Detaching cells and stopping trypsin"),
    "diagnostics-research": dict(icon="assay", short="Biotin systems, antigens and standards"),
    "pharmaceuticals": dict(icon="pharma", short="APIs and partnering opportunities"),
    "personal-care": dict(icon="care", short="Skin care, oral care and hygiene"),
}

FAMILY_POS = {
    "lysozyme": dict(name="Lysozyme", blurb="One enzyme from egg white, formulated for cheese, wine, beer, feed and medicine."),
    "egg-proteins": dict(name="Egg-white proteins", blurb="The other proteins of egg white, each with its own job: binding iron, binding biotin, blocking trypsin."),
    "specialties": dict(name="Built on egg white", blurb="Hydrolysates, modified lysozyme and finished formulas."),
    "enzymes": dict(name="Enzymes", blurb="Trypsin grades, pancreatin and phospholipase A2 from porcine pancreas, plus a cold-water trypsin."),
    "pipeline": dict(name="In development", blurb="Drug candidates looking for partners."),
}
