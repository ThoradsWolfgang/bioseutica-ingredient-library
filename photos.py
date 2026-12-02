"""Photography for Egg White Science.

All photos are from Unsplash, under the Unsplash License (free for commercial use, no
permission needed). They are served from Unsplash's servers with responsive sizes.
The photos show the application context only. None of them depicts Bioseutica's
facilities or products, and the alt text says what is actually in each frame.
"""

PHOTOS = {
    "cheese_shelves": ("1635714293982-65445548ac42", "Rows of cheese wheels ripening on wooden shelves"),
    "cheese_close": ("1729671971046-428d29acfa1f", "Close-up of the rind of a hard cheese wheel"),
    "beer_glass": ("1623937228271-992646fb0fba", "A hand holding a freshly poured glass of golden beer"),
    "beer_tanks": ("1758978911880-5e50cf2c9988", "Stainless steel fermentation tanks lining a brewery corridor"),
    "wine_cellar": ("1701622669938-fa4e09a1f1fe", "Oak wine barrels in a vaulted cellar"),
    "wine_barrels": ("1643087448435-72f70bd4ce88", "Wine barrels stacked along a cellar aisle"),
    "hen": ("1548550023-2bdb3c5beed7", "A brown hen in close-up"),
    "hens_fence": ("1556316918-880f9e893822", "Brown hens standing together beside a fence"),
    "capsules": ("1664956618021-73c47736845e", "Beige supplement capsules spilling from a white bottle"),
    "gelcaps": ("1565071783280-719b01b29912", "Amber softgel capsules in close-up"),
    "pipette_green": ("1582560475093-ba66accbc424", "A gloved hand using a pipette to fill a small vial"),
    "pipette_blue": ("1579165466949-3180a3d056d5", "A scientist in a blue gown pipetting in a laboratory"),
    "vial_dark": ("1579165466741-7f35e4755660", "Liquid dripping from a glass pipette into a vial"),
    "tubes": ("1639772823849-6efbd173043c", "Test tubes of samples in a laboratory rack"),
    "microscope": ("1639772823907-a716be4bdecc", "A gloved hand adjusting a laboratory microscope"),
    "lab_machine": ("1732690233982-1d4567384ea1", "A scientist in a lab coat operating laboratory equipment"),
    "flask": ("1766297248076-2848d8d0d464", "A scientist holding a flask of orange liquid"),
    "colonies": ("1760861715390-d85bd4eb617e", "Colourful bacterial colonies growing on a culture plate"),
    "petri": ("1535127022272-dbe7ee35cf33", "Bacterial colonies in a petri dish"),
    "dropper": ("1573461160327-b450ce3d8e7f", "A dropper releasing a drop of serum onto skin"),
    "egg_cracked": ("1607690424395-6660d838d818", "A cracked egg with its yolk on a dark surface"),
    "eggshell": ("1769509071005-c4e43777dce5", "Two halves of a white eggshell on a white surface"),
    "seafood": ("1615141982883-c7ad0e69fd62", "Fresh fish, shrimp, crab and shellfish on ice"),
    "antique_scope": ("1763066472871-a49d025f9f64", "An antique brass microscope beside a wooden box"),
    "scope_dark": ("1642981174402-2dbcce6dc052", "A vintage microscope against a black background"),
}

APP_PHOTOS = {
    "brewing": "beer_glass", "winemaking": "wine_cellar", "cheesemaking": "cheese_shelves",
    "food-preservation": "seafood", "animal-nutrition": "hen", "supplements-nootropics": "capsules",
    "cell-culture": "pipette_green", "diagnostics-research": "tubes", "pharmaceuticals": "lab_machine",
    "personal-care": "dropper",
}
PRODUCT_PHOTOS = {
    "lysozyme": "petri", "lysolac": "cheese_close", "lysovin": "wine_barrels", "lysobier": "beer_tanks",
    "inovapure": "hens_fence", "entegard": "hens_fence", "api-lysozyme": "flask", "lysoht": "petri",
    "lysoguard-acnegel": "dropper", "lysoguard-immune": "capsules", "na2r": "gelcaps",
    "avidin": "tubes", "affiavidin": "vial_dark", "ovotransferrin": "eggshell", "ovalbumin": "eggshell",
    "ovomucoid": "pipette_blue", "trypsin": "pipette_blue", "trypsin-i": "tubes", "trypsin-ii": "pipette_blue",
    "trypsin-iv": "pipette_green", "trypsin-1-250": "pipette_green", "trypsin-vi": "seafood",
    "trypsin-se-pancreatin": "capsules", "phospholipase-a2": "egg_cracked", "aquatryp": "vial_dark",
    "amcipatricin": "flask",
}
SCIENCE_PHOTOS = {
    "history-of-lysozyme": "antique_scope", "what-is-lysozyme": "colonies", "egg-white-proteins": "egg_cracked",
    "ovotransferrin-vs-lactoferrin": "eggshell", "trypsin-grades-compared": "pipette_blue",
    "lysozyme-regulatory-status": "microscope",
}
FAMILY_PHOTOS = {"lysozyme": "cheese_shelves", "egg-proteins": "eggshell", "specialties": "gelcaps",
                 "enzymes": "pipette_blue", "pipeline": "flask"}

_WIDTHS = (480, 800, 1200, 1800)


def url(key, w, h=None, q=70):
    pid = PHOTOS[key][0]
    size = f"&w={w}" + (f"&h={h}" if h else "")
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&crop=entropy&q={q}{size}"


def img(key, ratio=(4, 3), sizes="100vw", cls="", eager=False, alt=None, widths=_WIDTHS):
    """Responsive <img> for a photo key. ratio is width:height."""
    rw, rh = ratio
    srcset = ", ".join(f"{url(key, w, round(w * rh / rw))} {w}w" for w in widths)
    w0 = widths[1]
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    alt = PHOTOS[key][1] if alt is None else alt
    return (f'<img class="{cls}" src="{url(key, w0, round(w0 * rh / rw))}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w0}" height="{round(w0 * rh / rw)}" alt="{alt}" {load}>')
