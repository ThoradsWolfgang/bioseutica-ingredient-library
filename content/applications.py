"""Application pages. Each lists the relevant products and answers buyer questions."""

APP = "https://www.bioseutica.com/application/"

APPLICATIONS = [
{
"slug": "brewing",
"name": "Brewing",
"title": "Lysozyme in beer: controlling lactic acid bacteria without pasteurization",
"description": "How brewers use egg-white lysozyme to stop Pediococcus and other lactic acid bacteria in unpasteurized, bottle-conditioned and non-alcoholic beer.",
"lede": "Lactic acid bacteria are the most common cause of beer spoilage. Lysozyme protects beer that isn't pasteurized or sterile-filtered, and it leaves the yeast alone.",
"official": APP + "food-safety",
"body": """
<p>Pasteurization and sterile filtration control spoilage but change the character of the beer. That trade-off is hardest on craft, bottle-conditioned and unfiltered styles, and on the growing low- and no-alcohol category, which lacks ethanol's protective effect. Lactic acid bacteria such as <i>Pediococcus damnosus</i> take advantage: they compete with yeast for sugar, sour the beer, and cause haze and ropiness.</p>
<p>Lysozyme is a natural egg-white enzyme that breaks down the cell walls of Gram-positive bacteria. Lactic acid bacteria are Gram-positive, and brewing yeast is not affected. In the US, the TTB authorized lysozyme for beer in 2008. In the EU, it has been permitted since 2012 in beer that is not pasteurized or sterile-filtered.</p>
<p>Brewers add it to repitched yeast as a gentler alternative to acid washing, during wort cooling and fermentation, or at bottling.</p>
""",
"products": ["lysobier", "lysozyme"],
"faqs": [
  ("Does lysozyme control wild yeast or acetic acid bacteria?", "No. Lysozyme targets Gram-positive bacteria such as Lactobacillus and Pediococcus. Wild yeasts and acetic acid bacteria need separate controls."),
  ("Is lysozyme suitable for non-alcoholic beer?", "Yes. Low- and no-alcohol beer is one of the main applications for LYSOBIER®."),
],
},
{
"slug": "winemaking",
"name": "Winemaking",
"title": "Lysozyme in winemaking: MLF control and sulfite reduction",
"description": "Winemakers use lysozyme to manage malolactic fermentation, prevent lactic acid bacteria faults, cut biogenic amines and reduce SO₂.",
"lede": "Lysozyme gives winemakers control over when lactic acid bacteria work and when they stop, with less reliance on sulfites.",
"official": APP + "food-safety",
"body": """
<p>Malolactic fermentation (MLF) softens acidity, but the lactic acid bacteria that carry it out can also cause volatile acidity, mousiness, bitterness, excess diacetyl and biogenic amines such as histamine. Sulfur dioxide is the traditional control, and many producers and markets want less of it.</p>
<p>Lysozyme inhibits <i>Oenococcus</i>, <i>Lactobacillus</i>, <i>Pediococcus</i> and <i>Leuconostoc</i> without affecting wine yeast. It can prevent, delay, slow or stop MLF, stabilize wine after MLF, and allow later SO₂ additions in whites aged on lees. It has been approved for winemaking since 1995, following tests by Italian and French authorities, and is permitted by the TTB in the US.</p>
""",
"products": ["lysovin", "lysozyme"],
"faqs": [
  ("Can lysozyme stop a malolactic fermentation that has already started?", "Yes. Stopping MLF, or taking it only as far as wanted, is one of LYSOVIN™'s listed uses. The result depends on dose and timing."),
  ("Does lysozyme reduce histamine in wine?", "It inhibits the lactic acid bacteria that produce histamine, cadaverine and putrescine, which reduces how much of these amines forms."),
],
},
{
"slug": "cheesemaking",
"name": "Cheesemaking and dairy",
"title": "Preventing late blowing in cheese with lysozyme, plus dairy enzymes",
"description": "Lysozyme stops Clostridium tyrobutyricum late blowing in hard cheese at 25–35 mg/L. PLA2 and trypsin improve texture and reduce oiling-out in dairy.",
"lede": "Late blowing can ruin months of ripening. Lysozyme in the milk prevents it, and pancreatic enzymes help with texture and yield.",
"official": APP + "food-safety",
"body": """
<p><i>Clostridium tyrobutyricum</i> spores survive pasteurization, then germinate during ripening and produce butyric acid and gas. The cheese cracks, splits and swells, often long after it was made. Lysozyme added to cheese milk at 25–35 mg per litre binds to casein, stays in the curd and stays active through ripening. It is permitted in the EU as E1105, is GRAS in the US and has been approved in Canada since 2000.</p>
<p>Pancreatic enzymes help elsewhere in dairy. Phospholipase A2 gives low-fat cheese a creamier texture and reduces oiling-out, which raises yield. TRYPSIN VI also reduces oiling-out and is used to hydrolyse milk and whey proteins.</p>
""",
"products": ["lysolac", "lysozyme", "phospholipase-a2", "trypsin-vi"],
"faqs": [
  ("Which cheeses need late-blowing protection?", "Mostly hard and semi-hard cheeses with long ripening times, such as Gouda, Grana Padano, Emmental, Comté, Manchego and Provolone."),
  ("How does lysozyme compare with nitrate?", "Both prevent late blowing. Lysozyme is a natural enzyme and an option where nitrate is restricted or unwanted. Like nitrate, it needs no capital equipment, unlike bactofugation."),
],
},
{
"slug": "food-preservation",
"name": "Food preservation and processing",
"title": "Natural antimicrobials and processing enzymes for food manufacturers",
"description": "Egg-white lysozyme and ovotransferrin as natural antimicrobials, plus PLA2 and trypsin for emulsification, heat-stable egg yolk, hydrolysis and tenderizing.",
"lede": "Two egg-white proteins that keep food fresher, and pancreatic enzymes that change how ingredients behave.",
"official": APP + "functional-foods",
"body": """
<p><b>Shelf life.</b> Lysozyme is used in fresh produce, seafood, fresh and processed meat, sushi and noodles, and in antimicrobial packaging films made from PVOH, whey protein, zein or chitosan. Ovotransferrin, which starves bacteria of iron, has been used in edible films that extend the shelf life of fresh meat.</p>
<p><b>Emulsions.</b> Ovotransferrin acts as a surfactant-free emulsifier in UHT milk, mayonnaise, ice cream, margarine and batters. Phospholipase A2 converts egg-yolk lecithin into lysolecithin, which makes yolk heat-stable for pasteurized or retorted mayonnaise, sauces and dressings. It also improves crema and foam in coffee and cocoa drinks, and is used in vegetable-oil degumming.</p>
<p><b>Protein hydrolysis.</b> Trypsin grades hydrolyse whey and milk proteins, tenderize meat and seafood, and improve digestibility. TRYPSIN II limits chymotrypsin activity, which reduces the risk of bitter peptides.</p>
""",
"products": ["lysozyme", "ovotransferrin", "phospholipase-a2", "trypsin-ii", "trypsin-vi", "trypsin-se-pancreatin"],
"faqs": [
  ("Is lysozyme a clean-label preservative?", "It is a natural protein from egg white, labelled as lysozyme or E1105 in the EU. Because it comes from egg, allergen labelling applies."),
  ("What does PLA2 do to egg yolk?", "It converts about 70% of the yolk's lecithin into lysolecithin. The yolk then stays stable at 70–80 °C rather than about 60 °C, and mayonnaise made with it has withstood more than 150 °C."),
],
},
{
"slug": "animal-nutrition",
"name": "Animal health and nutrition",
"title": "Lysozyme feed additives for poultry, swine and aquaculture raised without antibiotics",
"description": "Feed-grade lysozyme for antibiotic-free poultry, swine, aquaculture and pet food: gut health, gut-barrier integrity and nutrient absorption.",
"lede": "When antibiotics come out of the program, lysozyme is one of the tools nutritionists use to keep gut health on track.",
"official": APP + "animal-health-nutrition",
"body": """
<p>Producers who raise animals without antibiotics (RWA) or run antibiotic-free (ABF) programs still face the same bacterial pressure in the gut. Lysozyme is a natural enzyme that is especially effective against Gram-positive bacteria, including the clostridia behind necrotic enteritis in broilers. In feed it supports balanced gut flora, an intact intestinal wall and nutrient absorption.</p>
<p>Bioseutica offers it in two ways. <b>inovapure®</b> is purified feed-grade lysozyme for premix and pet food manufacturers, with published heat-stability data. <b>Entegard®</b> is a range of feed additives organized by species, for poultry, swine and aquaculture, given in feed or drinking water.</p>
<p>Ovotransferrin has also been sprayed as an aerosol in turkey houses to reduce respiratory disease and mortality.</p>
""",
"products": ["entegard", "inovapure", "ovotransferrin"],
"faqs": [
  ("Can lysozyme be used in pet food?", "Yes. inovapure® is positioned for both livestock and pet food."),
  ("Is lysozyme approved for feed?", "Lysozyme is GRAS in the US and classified by JECFA as a food substance. Feed registration varies by country, so ask Bioseutica about your market."),
],
},
{
"slug": "supplements-nootropics",
"name": "Supplements and nootropics",
"title": "Egg-derived nootropic and nutraceutical ingredients for supplement brands",
"description": "NA2R® for mood, fatigue and focus; LYSOGUARD Immune® lysozyme with zinc; ovotransferrin as a lactoferrin alternative; and pancreatic enzymes for digestive formulas.",
"lede": "Ingredients with clinical or long-standing use that let supplement brands stand out from formulas built on the usual stacks.",
"official": APP + "nootropics",
"body": """
<p><b>Mood and cognition.</b> NA2R® is an egg-white hydrolysate that raises the ratio of tryptophan to competing amino acids in blood, so more tryptophan can reach the brain to make serotonin. Studies compared it with a casein control and reported less fatigue during demanding cognitive work, faster decision times and a more positive bias in emotional processing. It is FDA NDI-notified and listed as non-doping by NZVT.</p>
<p><b>Immune and gut health.</b> LYSOGUARD Immune® pairs egg-white lysozyme with zinc. Ovotransferrin is a lower-cost alternative to lactoferrin for iron-binding and immune-support formulas.</p>
<p><b>Digestion.</b> TRYPSIN VI and TRYPSIN SE (pancreatin) are used in digestive enzyme supplements and whey hydrolysates for sports nutrition.</p>
""",
"products": ["na2r", "lysoguard-immune", "ovotransferrin", "trypsin-vi", "trypsin-se-pancreatin"],
"faqs": [
  ("What makes NA2R® different from taking tryptophan?", "Free tryptophan still competes with other large neutral amino acids to enter the brain. NA2R®'s amino acid profile is designed to shift that ratio in tryptophan's favour."),
  ("Can these ingredients go into beverages?", "NA2R® is formulated for RTD and RTM beverages and energy drinks, as well as supplements and functional foods."),
],
},
{
"slug": "cell-culture",
"name": "Cell culture and bioprocessing",
"title": "Trypsin, AQUATRYP™ and ovomucoid for cell culture and vaccine production",
"description": "Low-endotoxin porcine trypsin grades, a non-mammalian room-temperature detachment reagent, and a serum-free egg-white trypsin inhibitor for cell culture workflows.",
"lede": "Detach cells, stop the trypsin and move on, with documented, low-endotoxin reagents.",
"official": APP + "cell-biology",
"body": """
<p><b>Detaching cells.</b> TRYPSIN IV, TRYPSIN II and TRYPSIN 1:250 are low-endotoxin porcine trypsins (10 EU/mg or less) used in vaccine production, cell dissociation and cell harvesting. Grades IV and 1:250 come irradiated or non-irradiated and can be standardized to your target activity. TRYPSIN I conforms to USP and EP, for regulated processes that need it.</p>
<p><b>A non-mammalian option.</b> AQUATRYP™ is a sterile, ready-to-use reagent based on trypsin from a cold-water aquatic source. It detaches cells at room temperature as well as at 37 °C and is suited to sensitive cells, primary cells and organoids.</p>
<p><b>Stopping trypsin without serum.</b> Egg-white ovomucoid inhibits trypsin one-to-one, which replaces FBS for trypsin neutralization in serum-free workflows.</p>
""",
"products": ["trypsin-iv", "trypsin-ii", "trypsin-1-250", "trypsin-i", "aquatryp", "ovomucoid"],
"faqs": [
  ("Which trypsin grade is best for vaccine production?", "Low-endotoxin grades IV or II for most processes. Use TRYPSIN I where USP or EP conformance is required."),
  ("How do I neutralize trypsin without FBS?", "Add ovomucoid. It is an egg-white trypsin inhibitor that binds trypsin one-to-one."),
],
},
{
"slug": "diagnostics-research",
"name": "Diagnostics and research reagents",
"title": "Egg-white proteins and trypsin as research and diagnostic reagents",
"description": "Avidin and AFFIAVIDIN for biotin systems, ovalbumin as model antigen and standard, ovomucoid as trypsin inhibitor and allergen, and TRYPSIN I for mass spectrometry.",
"lede": "Reference proteins and binding systems that labs have relied on for decades, with documentation from the manufacturer.",
"official": APP + "diagnostics",
"body": """
<p><b>Biotin systems.</b> Avidin binds four biotin molecules with a dissociation constant around 10⁻¹⁵ M. It is used for signal amplification in ELISA and CLIA, detection in IHC, ISH and flow cytometry, and affinity purification. AFFIAVIDIN is a modified avidin supplied as a ready-to-use liquid with improved stability.</p>
<p><b>Antigens and standards.</b> OVALBUMIN 90 (≥90% purity) is the standard model antigen for food allergy and asthma research, and doubles as a molecular weight marker, protein assay standard and blocking agent.</p>
<p><b>Inhibitors and allergens.</b> Ovomucoid inhibits trypsin, serves as the major egg allergen Gal d 1 in component-resolved diagnostics, and forms chiral HPLC stationary phases.</p>
<p><b>Proteomics.</b> TRYPSIN I is the grade for mass spectrometry, and TRYPSIN 1:250 is used for in-gel digestion.</p>
""",
"products": ["avidin", "affiavidin", "ovalbumin", "ovomucoid", "ovotransferrin", "trypsin-i", "trypsin-1-250"],
"faqs": [
  ("Are these reagents for clinical use?", "They are supplied for research use and as components of diagnostic workflows. Finished diagnostic assays must be validated and registered by their manufacturer."),
  ("Can I get a certificate of analysis before ordering?", "Yes. Bioseutica can provide analytical results before shipment."),
],
},
{
"slug": "pharmaceuticals",
"name": "Pharmaceuticals and medical devices",
"title": "Pharmaceutical-grade lysozyme, antiviral lysozyme and antifungal pipeline",
"description": "cGMP API Lysozyme with ASMF/DMF, heat-treated LysOHT® for device and hygiene formulations, pancreatin for PERT, and AMCIPATRICIN antifungal seeking partners.",
"lede": "Actives and partnering opportunities for drug and device developers.",
"official": APP + "pharmaceuticals",
"body": """
<p><b>API Lysozyme</b> is made under cGMP in the Netherlands and backed by an ASMF/DMF in CTD format. It has a 60-month shelf life, meets ICH Q3D and is nitrosamine-free. Formulators use it in lozenges, mouthwashes, orodispersible films, nasal sprays, eye solutions and topical gels.</p>
<p><b>LysOHT®</b> is a patented heat-treated lysozyme that inhibited SARS-CoV-2 in cell studies while keeping its antibacterial activity. It is being developed for medical devices, such as nasal sprays, oral gels and wound care, and for hygiene products.</p>
<p><b>TRYPSIN SE (pancreatin)</b> supports pancreatic enzyme replacement and enteral nutrition. <b>PLA2</b> is a trigger enzyme in responsive drug-delivery research.</p>
<p><b>AMCIPATRICIN</b> is a water-soluble polyene antifungal with Phase I and II data and an inhaled lead program. Bioseutica is seeking development partners.</p>
""",
"products": ["api-lysozyme", "lysoht", "trypsin-se-pancreatin", "phospholipase-a2", "amcipatricin", "ovalbumin"],
"faqs": [
  ("Does Bioseutica provide a DMF for lysozyme?", "Yes. API Lysozyme is supported by an ASMF/DMF in CTD format."),
  ("Is AMCIPATRICIN available for licensing?", "Bioseutica is seeking development and commercial partners. Use the request form to start a conversation."),
],
},
{
"slug": "personal-care",
"name": "Personal care and dermocosmetics",
"title": "Egg-white proteins in skin care, oral care and hygiene products",
"description": "Lysozyme and ovotransferrin for anti-blemish skin care, oral care and hygiene: a private-label acne gel, antiviral lysozyme for hygiene products, and lactoferrin alternatives.",
"lede": "Natural antimicrobial proteins for formulators who want a short, recognizable ingredient list.",
"official": APP + "cosmetics",
"body": """
<p><b>Skin care.</b> LYSOGUARD Acnegel® is a finished, clear anti-blemish gel built on lysozyme and ovotransferrin, with no alcohol, fragrance, silicones or parabens. It is available for private label and professional skin-care lines.</p>
<p><b>Oral care.</b> Lysozyme has a long history in products for mouth ulcers and sore throats. Ovotransferrin can replace lactoferrin in mouthwash, toothpaste and chewing gum.</p>
<p><b>Hygiene.</b> LysOHT® combines antibacterial and in-vitro antiviral activity for disinfectant and hygiene formulations, subject to regulatory evaluation.</p>
""",
"products": ["lysoguard-acnegel", "ovotransferrin", "lysozyme", "lysoht"],
"faqs": [
  ("Is LYSOGUARD Acnegel® available for private label?", "Yes. It is supplied to brands, private-label partners and finished-product manufacturers."),
],
},
]
