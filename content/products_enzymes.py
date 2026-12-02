"""Pancreatic enzymes, AQUATRYP and AMCIPATRICIN. Facts sourced from bioseutica.com (Dec 2026)."""

OFF = "https://www.bioseutica.com/products/"

NEOVA = ("Manufacturer", "Neova Technologies Inc., Abbotsford, Canada (Bioseutica group)")

TRYPSIN_TABLE = """
<table class="spec compare">
<thead><tr><th scope="col">Grade</th><th scope="col">Trypsin (USP U/mg)</th><th scope="col">Chymotrypsin (USP U/mg)</th><th scope="col">Endotoxin (EU/mg)</th><th scope="col">Built for</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="/products/trypsin-i/">TRYPSIN I</a></th><td>≥ 2,500</td><td>≤ 50</td><td>n/s</td><td>Mass spectrometry; USP/EP-compliant cell culture</td></tr>
<tr><th scope="row"><a href="/products/trypsin-ii/">TRYPSIN II</a></th><td>≥ 450</td><td>≤ 75</td><td>≤ 10</td><td>Cell culture, and food hydrolysis without bitter notes</td></tr>
<tr><th scope="row"><a href="/products/trypsin-iv/">TRYPSIN IV</a></th><td>≥ 250</td><td>≤ 75</td><td>≤ 10</td><td>Vaccine production and cell culture; can be standardized</td></tr>
<tr><th scope="row"><a href="/products/trypsin-1-250/">TRYPSIN 1:250</a></th><td>≥ 250</td><td>≥ 75</td><td>≤ 10</td><td>Cell dissociation, proteomics, vaccine development</td></tr>
<tr><th scope="row"><a href="/products/trypsin-vi/">TRYPSIN VI</a></th><td>≥ 2,500</td><td>≥ 250</td><td>n/s</td><td>Food, infant formula processing, supplements</td></tr>
<tr><th scope="row"><a href="/products/trypsin-se-pancreatin/">TRYPSIN SE</a></th><td colspan="2">Protease ≥ 250 (full pancreatin complex)</td><td>n/s</td><td>Infant formula, medical foods, enzyme replacement</td></tr>
</tbody>
</table>
<p class="note">n/s: not specified on the product page. All grades are porcine-derived. TRYPSIN 1:250 also specifies protease activity of at least 220 U/mg.</p>
"""

COMMON_TRYPSIN_FACTS = [
  ("Enzyme", "Trypsin, a serine protease"),
  ("CAS", "9002-07-7"),
  ("EC", "3.4.21.4"),
  ("Source", "Porcine pancreas"),
  NEOVA,
]

PRODUCTS = [
{
"slug": "trypsin",
"name": "Trypsin",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "trypsin",
"title": "Porcine trypsin grades compared: TRYPSIN I, II, IV, VI, 1:250 and SE",
"description": "Six porcine trypsin grades from Neova Technologies, compared by trypsin, chymotrypsin and endotoxin specs, for cell culture, vaccines, mass spec, food and infant formula.",
"tagline": "Six grades of porcine trypsin, from mass-spec purity to food-grade pancreatin.",
"lede": "Trypsin is the workhorse protease. It cuts proteins on the carboxyl side of lysine and arginine. The pancreas makes it as an inactive precursor, trypsinogen. Neova Technologies, Bioseutica's Canadian company, has extracted pancreatic enzymes for more than 25 years and offers six grades, which differ mainly in purity, chymotrypsin content and endotoxin.",
"facts": COMMON_TRYPSIN_FACTS + [("Grades", "I, II, IV, VI, 1:250, SE (pancreatin)")],
"body": """
<h2>Grades at a glance</h2>
""" + TRYPSIN_TABLE + """
<h2>How to choose</h2>
<ul>
<li><b>Mass spectrometry or pharmacopoeial compliance:</b> TRYPSIN I is the only grade stated to conform to USP and EP.</li>
<li><b>Cell culture and vaccine production:</b> low-endotoxin grades IV, II or 1:250. Grades IV and 1:250 come irradiated or non-irradiated and can be standardized to a target activity in an excipient of your choice.</li>
<li><b>Food and protein hydrolysis:</b> TRYPSIN VI when you want strong trypsin and chymotrypsin activity. TRYPSIN II when you want to limit chymotrypsin, which cuts at aromatic amino acids and can leave a bitter off-taste.</li>
<li><b>Whole-pancreas digestion:</b> TRYPSIN SE (pancreatin) for infant formula, medical foods and enzyme replacement work.</li>
</ul>
<p>For a longer walk-through, read <a href="/guides/trypsin-grades-compared/">Choosing a trypsin grade</a>. To stop trypsin without serum, pair it with egg-white <a href="/products/ovomucoid/">ovomucoid</a>.</p>
""",
"faqs": [
  ("Is Bioseutica's trypsin porcine or bovine?", "Porcine. Neova describes itself as one of the world's largest makers of porcine-derived enzymes."),
  ("Which trypsin grade is USP/EP compliant?", "TRYPSIN I."),
  ("Which grades are low in endotoxin?", "TRYPSIN II, TRYPSIN IV and TRYPSIN 1:250, all at 10 EU/mg or less."),
  ("Is there an animal-free option?", "AQUATRYP™ is a trypsin-based cell detachment reagent from a cold-water aquatic source. It is non-mammalian and non-microbial."),
],
"apps": ["cell-culture", "food-preservation", "diagnostics-research", "pharmaceuticals"],
"related": ["trypsin-i", "trypsin-iv", "trypsin-vi", "ovomucoid"],
},
{
"slug": "trypsin-i",
"name": "TRYPSIN I",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "trypsin-i",
"title": "TRYPSIN I: USP/EP high-purity porcine trypsin for mass spec and cell culture",
"description": "TRYPSIN I is Bioseutica's most concentrated porcine trypsin (≥2,500 USP U/mg, chymotrypsin ≤50), conforming to USP and EP, for mass spectrometry and regulated cell culture.",
"tagline": "The highest-purity, most concentrated trypsin in the range, conforming to USP and EP.",
"lede": "TRYPSIN I is the most concentrated trypsin Neova makes, with at least 2,500 USP units per milligram and very low chymotrypsin. It is the only grade in the range stated to meet USP and EP requirements.",
"facts": COMMON_TRYPSIN_FACTS + [
  ("Trypsin", "≥ 2,500 USP U/mg"),
  ("Chymotrypsin", "≤ 50 USP U/mg"),
  ("Compliance", "USP and EP"),
],
"body": """
<h2>Uses</h2>
<ul>
<li><b>Mass spectrometry:</b> protein digestion and use as a reference standard, where specificity, consistent activity and temperature stability matter</li>
<li><b>Regulated cell and tissue culture:</b> detaching cells where USP or EP compliance is required, as in vaccine production</li>
<li><b>Whey protein hydrolysis</b></li>
<li><b>Starting material</b> for lower-strength, standardized trypsin in custom excipients</li>
</ul>
<h2>How it compares</h2>
""" + TRYPSIN_TABLE,
"faqs": [
  ("Is TRYPSIN I suitable for proteomics?", "Yes. It is the grade Bioseutica specifies for mass spectrometry."),
  ("Is TRYPSIN I low-endotoxin?", "No endotoxin limit is specified for TRYPSIN I. For endotoxin-sensitive cell culture, look at TRYPSIN IV, II or 1:250."),
],
"apps": ["diagnostics-research", "cell-culture", "pharmaceuticals"],
"related": ["trypsin", "trypsin-iv", "ovomucoid"],
},
{
"slug": "trypsin-ii",
"name": "TRYPSIN II",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "trypsin-ii",
"title": "TRYPSIN II: low-endotoxin trypsin with reduced chymotrypsin",
"description": "TRYPSIN II (≥450 USP U/mg, chymotrypsin ≤75, endotoxin ≤10 EU/mg) for cell culture, vaccine production and food protein hydrolysis without bitter off-notes.",
"tagline": "Low endotoxin and reduced chymotrypsin, for cell culture and for food hydrolysis without off-flavours.",
"lede": "TRYPSIN II is a low-endotoxin porcine trypsin with reduced chymotrypsin activity. It can replace TRYPSIN IV in cell culture, and its low chymotrypsin content suits food protein hydrolysis where flavour matters.",
"facts": COMMON_TRYPSIN_FACTS + [
  ("Trypsin", "≥ 450 USP U/mg"),
  ("Chymotrypsin", "≤ 75 USP U/mg"),
  ("Endotoxin", "≤ 10 EU/mg"),
],
"body": """
<h2>Why low chymotrypsin matters in food</h2>
<p>Chymotrypsin cuts proteins next to aromatic amino acids, and the peptides that result can taste bitter. A trypsin with less chymotrypsin hydrolyses milk and whey proteins with less risk of off-flavour.</p>
<h2>Uses</h2>
<ul>
<li>Cell and tissue culture and vaccine production, as an alternative to TRYPSIN IV</li>
<li>Whey protein hydrolysis</li>
<li>Making standard and hypoallergenic infant formula by hydrolysing casein and whey proteins</li>
<li>Improving digestibility and reducing allergenicity of food proteins</li>
<li>Tenderizing meat and seafood</li>
<li>Improving whipping properties and taste</li>
</ul>
<h2>How it compares</h2>
""" + TRYPSIN_TABLE,
"faqs": [
  ("Can TRYPSIN II replace TRYPSIN IV?", "Yes. Bioseutica positions TRYPSIN II as an alternative to TRYPSIN IV for cell culture and vaccine production."),
],
"apps": ["cell-culture", "food-preservation"],
"related": ["trypsin", "trypsin-iv", "trypsin-vi"],
},
{
"slug": "trypsin-iv",
"name": "TRYPSIN IV",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "trypsin-iv",
"title": "TRYPSIN IV: low-endotoxin trypsin powder for vaccine production and cell culture",
"description": "TRYPSIN IV is a low-endotoxin porcine trypsin powder (≥250 USP U/mg, ≤10 EU/mg), irradiated or non-irradiated, which can be standardized to your target activity.",
"tagline": "Low-endotoxin trypsin powder for vaccine production, which can be standardized to your target activity.",
"lede": "TRYPSIN IV is a low-endotoxin porcine trypsin powder for cell and tissue culture. It comes irradiated or non-irradiated, both suitable for direct use in culture media, and Bioseutica can standardize it to your target activity in an excipient that suits your process.",
"facts": COMMON_TRYPSIN_FACTS + [
  ("Form", "Powder; irradiated or non-irradiated"),
  ("Trypsin", "≥ 250 USP U/mg"),
  ("Chymotrypsin", "≤ 75 USP U/mg"),
  ("Endotoxin", "≤ 10 EU/mg"),
  ("Customization", "Standardized to target activity in a chosen excipient"),
],
"body": """
<h2>What it does</h2>
<p>TRYPSIN IV digests cell-attachment proteins in a controlled way. That separates cells from each other, from the extracellular matrix, or from the surface they grow on, without damaging the cells. It is a standard tool in vaccine development, cell dissociation and cell harvesting.</p>
<h2>Uses</h2>
<ul>
<li>Vaccine production</li>
<li>Cell and tissue culture</li>
</ul>
<p>Lower-chymotrypsin alternatives with the same endotoxin limit are <a href="/products/trypsin-ii/">TRYPSIN II</a> and <a href="/products/trypsin-1-250/">TRYPSIN 1:250</a>.</p>
<h2>How it compares</h2>
""" + TRYPSIN_TABLE,
"faqs": [
  ("Can TRYPSIN IV go straight into culture media?", "Yes. Both the irradiated and non-irradiated forms are suitable for direct use in culture media."),
  ("Can Bioseutica standardize TRYPSIN IV to a specific activity?", "Yes. It can be standardized to your target trypsin activity in an excipient suited to your application."),
],
"apps": ["cell-culture", "pharmaceuticals"],
"related": ["trypsin", "trypsin-1-250", "ovomucoid"],
},
{
"slug": "trypsin-1-250",
"name": "TRYPSIN 1:250",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "trypsin-1250",
"title": "TRYPSIN 1:250: porcine trypsin for cell dissociation and proteomics",
"description": "TRYPSIN 1:250, standardized to 250 USP U/mg with endotoxin ≤10 EU/mg, for cell dissociation, cell harvesting, vaccine development and in-gel digestion. Irradiated or not.",
"tagline": "The classic cell-dissociation trypsin, standardized to 250 USP units per milligram.",
"lede": "TRYPSIN 1:250 is a low-endotoxin porcine trypsin powder standardized to 250 USP units per milligram. Labs use it to detach adherent cells without harming viability, and for in-gel digestion and proteomics.",
"facts": COMMON_TRYPSIN_FACTS + [
  ("Form", "Powder; irradiated or non-irradiated"),
  ("Trypsin", "≥ 250 USP U/mg"),
  ("Chymotrypsin", "≥ 75 USP U/mg"),
  ("Protease", "≥ 220 U/mg"),
  ("Endotoxin", "≤ 10 EU/mg"),
],
"body": """
<h2>About the name</h2>
<p>"1:250" is a long-standing designation in the trypsin trade for a standard-strength preparation. Bioseutica standardizes this grade to 250 USP units per milligram and can adjust it to your target protease or trypsin activity.</p>
<h2>Uses</h2>
<ul>
<li>Cell dissociation and cell harvesting</li>
<li>Removing adherent cells from culture surfaces by cleaving attachment proteins</li>
<li>Vaccine development</li>
<li>In-gel digestion, proteomics and membrane-based protein analysis</li>
</ul>
<h2>How it compares</h2>
""" + TRYPSIN_TABLE,
"faqs": [
  ("Is TRYPSIN 1:250 suitable for direct use in culture media?", "Yes, in both irradiated and non-irradiated forms."),
],
"apps": ["cell-culture", "diagnostics-research"],
"related": ["trypsin", "trypsin-iv", "aquatryp"],
},
{
"slug": "trypsin-vi",
"name": "TRYPSIN VI",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "trypsin-vi",
"title": "TRYPSIN VI: trypsin and chymotrypsin for food, whey and infant formula",
"description": "TRYPSIN VI combines high trypsin (≥2,500 USP U/mg) and chymotrypsin (≥250) for infant formula processing, whey hydrolysis, meat tenderizing and digestive supplements.",
"tagline": "High trypsin and high chymotrypsin in one preparation, for food and nutraceutical processing.",
"lede": "TRYPSIN VI is a porcine pancreatic extract that is rich in both trypsin and chymotrypsin. It is built for food, infant formula and supplement applications rather than cell culture. EFSA concluded in 2021 that porcine pancreatic food enzymes raise no safety concern under their intended conditions of use.",
"facts": COMMON_TRYPSIN_FACTS + [
  ("Also contains", "Chymotrypsin (EC 3.4.21.1)"),
  ("Trypsin", "≥ 2,500 USP U/mg"),
  ("Chymotrypsin", "≥ 250 USP U/mg"),
  ("EU", "EFSA scientific opinion, EFSA Journal vol. 19, issue 1, January 2021"),
  ("Customization", "Can be tailored to customer specifications"),
],
"body": """
<h2>Uses</h2>
<ul>
<li><b>Infant formula:</b> improving digestibility and producing hypoallergenic formula by hydrolysing milk proteins</li>
<li><b>Sports nutrition:</b> making whey protein hydrolysates</li>
<li><b>Food processing:</b> reducing oiling-out in cheesemaking, tenderizing meat and seafood, improving digestibility</li>
<li><b>Nutraceuticals:</b> digestive enzyme supplements for human and veterinary use</li>
<li><b>Topical formulations:</b> products aimed at reducing inflammation, swelling and bruising after minor bumps and sprains</li>
</ul>
<h2>How it compares</h2>
""" + TRYPSIN_TABLE,
"faqs": [
  ("Is TRYPSIN VI suitable for cell culture?", "It is not positioned for cell culture. Use TRYPSIN IV, II or 1:250 for low-endotoxin culture work."),
  ("Is porcine trypsin approved as a food enzyme in the EU?", "EFSA's 2021 scientific opinion found porcine pancreatic enzymes raise no safety concern under the intended conditions of use. Check the current status of the EU list of authorized food enzymes for your application."),
],
"apps": ["food-preservation", "supplements-nootropics", "cheesemaking"],
"related": ["trypsin", "trypsin-se-pancreatin", "trypsin-ii"],
},
{
"slug": "trypsin-se-pancreatin",
"name": "TRYPSIN SE (Pancreatin)",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "trypsin-se-pancreatin",
"title": "TRYPSIN SE pancreatin: porcine pancreatic enzyme complex for infant formula and PERT",
"description": "TRYPSIN SE is porcine pancreatin with trypsin, chymotrypsin, lipase, elastase, amylase and carboxypeptidase B (protease ≥250 U/mg), for infant formula, medical foods and PERT.",
"tagline": "The full set of pancreatic enzymes, for digestion that works like the pancreas.",
"lede": "TRYPSIN SE is pancreatin from porcine pancreas, a complex of the main digestive enzymes the pancreas produces. It mimics pancreatic digestion of proteins, fats and carbohydrates.",
"facts": [
  ("Enzymes", "Trypsin, chymotrypsin, lipase, elastase, amylase, carboxypeptidase B"),
  ("Source", "Porcine pancreas"),
  ("Protease", "≥ 250 USP U/mg"),
  NEOVA,
  ("EU", "EFSA scientific opinion, January 2021"),
],
"body": """
<h2>Uses</h2>
<ul>
<li><b>Infant formula:</b> hydrolysing milk proteins for hypoallergenic formula and better digestibility</li>
<li><b>Whey protein hydrolysis:</b> improving amino acid availability and digestibility</li>
<li><b>Medical foods and enteral feeding:</b> formulating pancreatic enzyme replacement therapy (PERT)</li>
<li><b>Research:</b> diabetes and ophthalmic research</li>
</ul>
<p>Technical sheets and food application documents are available on request.</p>
<h2>How it compares</h2>
""" + TRYPSIN_TABLE,
"faqs": [
  ("What is the difference between pancreatin and trypsin?", "Trypsin is a single protease. Pancreatin is the full mix of pancreatic enzymes, which also includes lipase for fats and amylase for starch, so it can mimic whole digestion."),
],
"apps": ["supplements-nootropics", "pharmaceuticals", "food-preservation"],
"related": ["trypsin-vi", "trypsin", "phospholipase-a2"],
},
{
"slug": "phospholipase-a2",
"name": "Phospholipase A2 (PLA2)",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "phospholipase-a2",
"title": "Phospholipase A2 (porcine PLA2) for heat-stable egg yolk, mayonnaise and degumming",
"description": "Porcine pancreatic PLA2 (≥10,000 U/ml, JECFA/FCC purity) turns egg-yolk lecithin into lysolecithin for heat-stable mayonnaise, sauces and bakery, and for oil degumming.",
"tagline": "Turns egg-yolk lecithin into a stronger, heat-stable emulsifier.",
"lede": "Phospholipase A2 removes the fatty acid at the sn-2 position of phospholipids. Applied to egg yolk, it converts about 70% of the lecithin into lysolecithin, a stronger emulsifier. The modified yolk stays stable at 70–80 °C, compared with about 60 °C for native yolk.",
"facts": [
  ("Enzyme", "Phospholipase A2, a hydrolase"),
  ("CAS", "9001-84-7"),
  ("EC", "232-637-7"),
  ("Source", "Porcine pancreas, from government-certified facilities with traceability"),
  ("Activity", "≥ 10,000 U/ml"),
  ("Purity", "Meets JECFA and Food Chemicals Codex criteria"),
  NEOVA,
],
"body": """
<h2>Food applications</h2>
<ul>
<li><b>Mayonnaise and retort products:</b> PLA2-modified yolk has withstood more than 150 °C in mayonnaise, which makes pasteurization practical.</li>
<li><b>Emulsions and texture:</b> stronger emulsifying capacity and higher viscosity in sauces, dressings, baked goods and ice cream.</li>
<li><b>Bakery and confectionery:</b> more body, creaminess and shelf life.</li>
<li><b>Dairy:</b> creamier texture in low-fat cheese, less oiling-out and higher yield.</li>
<li><b>Lecithin and egg yolk powder:</b> making lysolecithins with stronger emulsifying power.</li>
<li><b>Oil degumming:</b> removing phospholipids from vegetable oils and lowering phosphorus, with fewer chemicals than acid degumming.</li>
</ul>

<h2>Coffee and cocoa</h2>
<p>PLA2 produces lyso-phospholipids that improve crema, foam stability, body and creaminess. It improves clarity and reduces surface oil in soluble, espresso-style and ready-to-drink coffee and in cocoa drinks. It also stabilizes coffee and cocoa emulsions with milk or oil, and limits the lipid breakdown that causes off-flavours.</p>

<h2>Pharmaceutical research</h2>
<p>PLA2 serves as a trigger in PLA2-responsive liposomes and micelles. These carriers release antibiotics or anticancer drugs where PLA2 levels are high, as in infections, tumours and inflamed tissue. Related work covers dual PLA2- and pH-responsive carriers and theranostic systems.</p>
""",
"faqs": [
  ("Why use PLA2 on egg yolk?", "It converts lecithin into lysolecithin, which emulsifies better and makes the yolk heat-stable. Mayonnaise and sauces can then be pasteurized or retorted without breaking."),
  ("Is porcine PLA2 food-grade?", "Bioseutica's PLA2 meets JECFA and Food Chemicals Codex purity criteria. Check its approval status for your product and market."),
],
"apps": ["food-preservation", "cheesemaking", "pharmaceuticals"],
"related": ["trypsin-vi", "lysolac", "ovotransferrin"],
},
{
"slug": "aquatryp",
"name": "AQUATRYP™",
"family": "enzymes",
"fraction": None,
"product_line": "enzymes",
"official": OFF + "aquatryp",
"title": "AQUATRYP™ non-mammalian cell detachment reagent for sensitive cells and organoids",
"description": "AQUATRYP™ is a sterile, ready-to-use cell detachment reagent from a cold-water aquatic source (endotoxin <1 EU/mL) that works at room temperature. For primary cells and organoids.",
"tagline": "A ready-to-use, non-mammalian trypsin reagent that detaches cells at room temperature.",
"lede": "AQUATRYP™ is a sterile, ready-to-use enzyme reagent for detaching cells and dissociating tissue. Its trypsin activity comes from a cold-water aquatic source, so it is neither mammalian nor microbial, and it works across a wide range of pH and temperature, including room temperature.",
"facts": [
  ("Activity", "Mainly trypsin, from a cold-water aquatic source"),
  ("Contains", "EDTA, phenol red"),
  ("Sterility", "Sterile; endotoxin < 1 EU/mL"),
  ("pH", "7.0–8.0"),
  ("Packs", "100 ml and 500 ml"),
  ("Made in", "Switzerland"),
  ("Storage", "Ships frozen; store at −20 °C; 1 week at 5 °C once thawed"),
],
"body": """
<h2>Why a cold-water enzyme</h2>
<p>Enzymes from cold-water organisms stay active at lower temperatures. AQUATRYP™ can therefore detach cells at room temperature as well as at 37 °C, which is gentler on sensitive and primary cells. It is formulated to limit unwanted cleavage of cell-surface proteins, and because it is non-mammalian it avoids the source risks of porcine or bovine trypsin.</p>

<h2>Protocol for adherent cells</h2>
<ol>
<li>Thaw in the refrigerator or at room temperature. Do not pre-warm to 37 °C.</li>
<li>Remove the medium and rinse gently with sterile PBS.</li>
<li>Add enough reagent to cover the cells: 3 ml for a T75 flask or 100 mm dish.</li>
<li>Incubate for 3 minutes at 37 °C, or 5–10 minutes at room temperature, until the cells detach. Tap the vessel firmly for strongly attached cells.</li>
<li>Resuspend in growth medium, count and passage as usual.</li>
</ol>
<p>Optimize volume, time and temperature for your cells. Performance holds through several freeze–thaw cycles. Check the bottle for the retest date.</p>

<h2>Best suited to</h2>
<p>Sensitive cell types, primary cell preparations and organoids. Bioseutica's benchmark data show AQUATRYP™ outperforming a widely used crustacean-derived reagent.</p>
""",
"faqs": [
  ("Is AQUATRYP™ animal-free?", "It is non-mammalian and non-microbial. The enzyme comes from a cold-water aquatic source."),
  ("Can I use AQUATRYP™ at room temperature?", "Yes. 5–10 minutes at room temperature is usually enough, or 3 minutes at 37 °C."),
  ("How should I store AQUATRYP™?", "Store frozen at −20 °C. Once thawed, it is stable for one week at 5 °C."),
],
"apps": ["cell-culture"],
"related": ["ovomucoid", "trypsin-1-250", "trypsin-iv"],
},
{
"slug": "amcipatricin",
"name": "AMCIPATRICIN",
"family": "pipeline",
"fraction": None,
"product_line": "pharma",
"official": OFF + "amcipatricin",
"title": "AMCIPATRICIN (SPK-843): polyene antifungal seeking development partners",
"description": "AMCIPATRICIN (SPK-843) is a semi-synthetic, water-soluble polyene antifungal with Phase I and II data and an inhaled lead program. Bioseutica is seeking partners.",
"tagline": "A water-soluble polyene antifungal in advanced development, open to partners.",
"lede": "AMCIPATRICIN, development code SPK-843, is a semi-synthetic, water-soluble polyene antifungal developed by Bioseutica and also available as the diascorbate salt. Bioseutica is looking for development and commercial partners.",
"facts": [
  ("Class", "Polyene antifungal, semi-synthetic, water-soluble"),
  ("Code", "SPK-843"),
  ("Salt", "AMCIPATRICIN diascorbate"),
  ("Stage", "Advanced R&D; Phase I and Phase II completed"),
  ("IP", "Patent pending"),
  ("Status", "Not approved for marketing; seeking partners"),
],
"body": """
<h2>Mechanism</h2>
<p>Like other polyenes, AMCIPATRICIN binds ergosterol in the fungal cell membrane. That disrupts the membrane, cell contents leak out, and the fungal cell dies.</p>

<h2>Clinical history</h2>
<ul>
<li>Two Phase I studies in healthy volunteers</li>
<li>Two intravenous Phase II studies: one in deep mycoses, one in HIV patients with oesophageal candidiasis</li>
</ul>
<p>Bioseutica reports favourable safety, pharmacokinetics and efficacy for the injectable form and considers it ready for late-stage development. The lead program is an inhaled formulation for severe fungal infections in people with cystic fibrosis or weakened immune systems.</p>

<h2>Activity and potential indications</h2>
<p>In vitro, it is active against <i>Candida</i> species, including <i>C. auris</i>, as well as <i>Cryptococcus</i> and <i>Aspergillus</i>. In one study it inhibited 22 <i>C. auris</i> isolates at MICs of 1–2 µg/ml. Potential indications include fungal asthma, invasive candidiasis and aspergillosis, allergic bronchopulmonary aspergillosis in cystic fibrosis, HIV-related oesophageal candidiasis, and hospital- and community-acquired fungal infections.</p>
<p>For research quantities of AMCIPATRICIN or its diascorbate salt, or to discuss partnering, use the form below.</p>
""",
"faqs": [
  ("Is AMCIPATRICIN approved?", "No. It is an investigational drug candidate. Bioseutica is seeking partners for late-stage development and commercialization."),
  ("Is AMCIPATRICIN active against Candida auris?", "In vitro, yes. One study inhibited 22 C. auris isolates at MICs of 1–2 µg/ml."),
],
"apps": ["pharmaceuticals"],
"related": ["api-lysozyme", "lysoht"],
},
]
