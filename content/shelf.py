"""Familiar products whose public ingredient lists include these ingredients.

IMPORTANT: these are examples of how each ingredient category is used. They are not
claims that the brands buy from Bioseutica. Every entry links to a public source for
its ingredient list. Brand names only, no logos. Trademarks belong to their owners.
Re-check sources before major revisions, because formulations change.
"""

SHELF = [
    dict(brand="Grana Padano PDO", product="Italian hard cheese", category="Cheese", icon="cheese",
         ingredient="lysolac", ingredient_label="Lysozyme",
         text="Lysozyme from hen egg white goes into the milk to stop Clostridium tyrobutyricum from spoiling the wheels. Parmigiano Reggiano's rules prohibit it.",
         source="https://www.granapadano.it/en-en/the-art-of-craftsmanship/the-iconic-product/ingredients/", source_label="Grana Padano Consortium"),
    dict(brand="Lysopaïne", product="Throat lozenges (France)", category="Pharmacy", icon="pharma",
         ingredient="api-lysozyme", ingredient_label="Lysozyme hydrochloride",
         text="Lozenges for mild sore throat that pair lysozyme hydrochloride with the antiseptic cetylpyridinium chloride.",
         source="https://www.vidal.fr/medicaments/gammes/lysopaine-cetylpyridinium-lysozyme-61324.html", source_label="VIDAL"),
    dict(brand="Biotène", product="Dry mouth toothpaste, original formula", category="Oral care", icon="care",
         ingredient="lysozyme", ingredient_label="Lysozyme",
         text="The original enzyme formula listed lysozyme from egg white with lactoferrin, lactoperoxidase and glucose oxidase, enzymes also found in saliva. Newer formulas differ by market.",
         source="https://well.ca/products/biotene-dry-mouth-anti-cavity_12164.html", source_label="Canadian label listing"),
    dict(brand="Zymox", product="Pet ear and skin care", category="Pet care", icon="animal",
         ingredient="lysozyme", ingredient_label="Lysozyme",
         text="Built on an enzyme system of lactoperoxidase, lysozyme and lactoferrin. The lysozyme comes from egg whites.",
         source="https://vcahospitals.com/know-your-pet/zymox-lp3-enzyme-system", source_label="VCA Animal Hospitals"),
    dict(brand="Wobenzym N", product="Enzyme supplement", category="Supplements", icon="capsule",
         ingredient="trypsin", ingredient_label="Trypsin",
         text="Pairs porcine trypsin and chymotrypsin with bromelain from pineapple stem, in enteric-coated tablets.",
         source="https://www.gnc.com/on/demandware.static/-/Sites-GNC-Library/default/v1537650176092/pdf/443433_lbl.pdf", source_label="Product label"),
    dict(brand="Creon", product="Prescription enzyme replacement", category="Medicine", icon="pharma",
         ingredient="trypsin-se-pancreatin", ingredient_label="Pancreatin",
         text="Porcine pancreatin, a mix of lipase, protease and amylase, for people whose pancreas doesn't make enough enzymes.",
         source="https://medicines.abbott.com/product/creon/", source_label="Abbott"),
    dict(brand="VECTASTAIN® ABC", product="Lab staining kits", category="Lab", icon="assay",
         ingredient="avidin", ingredient_label="Avidin",
         text="Reagent A is avidin, which builds avidin–biotin–enzyme complexes for sensitive staining in tissue sections.",
         source="https://vectorlabs.com/browse/abc-avidin-biotin-complex-kits", source_label="Vector Laboratories"),
]

SHELF_NOTE = ("These brands appear because their public ingredient lists name the ingredient. Their inclusion doesn't mean "
              "they buy from Bioseutica or endorse this site. Trademarks belong to their owners, and formulations can change.")
