"""Long-form guides targeting high-intent searches."""

GUIDES = [
{
"slug": "what-is-lysozyme",
"name": "What is lysozyme?",
"title": "What is lysozyme? How the egg-white enzyme works and where it is used",
"description": "A plain-language guide to lysozyme: what it is, how it kills bacteria, why egg white is the commercial source, and how it is used in food, feed, wine, beer and medicine.",
"lede": "Lysozyme is one of the best-understood enzymes in biology. It is found in tears, saliva and milk, and most abundantly in egg white.",
"body": """
<h2>A natural defence enzyme</h2>
<p>Lysozyme is part of the innate immune system of animals and plants. It was among the first enzymes to have its three-dimensional structure solved, and it was discovered by Alexander Fleming, who later discovered penicillin. Read <a href="/science/history-of-lysozyme/">the full history</a>. In hen egg white it makes up roughly 3.5% of the protein, which is why eggs are the commercial source.</p>

<h2>How it kills bacteria</h2>
[[diagram:mechanism]]
<p>Bacteria are wrapped in peptidoglycan, a mesh of sugar chains that holds the cell together against its internal pressure. Lysozyme, also called muramidase, cuts the link between two of those sugars. In Gram-positive bacteria the mesh is on the outside, so the wall fails and the cell bursts. Gram-negative bacteria have an extra outer membrane that partly protects them.</p>
<p>That selectivity is useful in practice. Lysozyme can remove spoilage organisms such as clostridia and lactic acid bacteria while leaving yeast fermentations alone, and dairy starter cultures tolerate it at the doses used in cheese.</p>

<h2>Where lysozyme is used</h2>
<table class="spec">
<thead><tr><th scope="col">Sector</th><th scope="col">Use</th></tr></thead>
<tbody>
<tr><td>Cheese</td><td>Prevents late blowing from <i>Clostridium tyrobutyricum</i></td></tr>
<tr><td>Wine</td><td>Controls malolactic fermentation and reduces SO₂</td></tr>
<tr><td>Beer</td><td>Prevents lactic acid bacteria spoilage without pasteurization</td></tr>
<tr><td>Other foods</td><td>Extends the shelf life of produce, seafood and meat; used in active packaging</td></tr>
<tr><td>Animal feed</td><td>Supports gut health in production without antibiotics</td></tr>
<tr><td>Pharmaceuticals</td><td>Lozenges, mouthwashes, nasal and eye products, topical care</td></tr>
</tbody>
</table>

<h2>Regulatory standing</h2>
<p>Lysozyme is GRAS in the United States (affirmed in 1998), authorized in the EU as E1105, approved in Canada and classified by JECFA as a food substance. See <a href="/guides/lysozyme-regulatory-status/">Lysozyme regulatory status by market</a> for details.</p>

<h2>How commercial lysozyme is made</h2>
<p>Bioseutica extracts lysozyme from hen egg white with a patented process that uses no organic solvents. The rest of the egg white remains usable as food. Bioseutica has operated an industrial-scale lysozyme plant since 1974.</p>
""",
"faqs": [
  ("Who discovered lysozyme?", "Alexander Fleming, in the early 1920s, before his discovery of penicillin."),
  ("Is lysozyme an antibiotic?", "No. It is a naturally occurring enzyme, not an antibiotic drug, although it is antibacterial. That is why it is used in programs designed to reduce antibiotic use."),
  ("What percentage of egg white is lysozyme?", "Roughly 3.5% of egg-white protein."),
],
"products": ["lysozyme", "lysolac", "lysovin", "lysobier", "inovapure", "api-lysozyme"],
},
{
"slug": "ovotransferrin-vs-lactoferrin",
"name": "Ovotransferrin vs. lactoferrin",
"title": "Ovotransferrin vs. lactoferrin: structure, stability, cost and uses compared",
"description": "How egg-white ovotransferrin compares with bovine lactoferrin on structure, iron binding, heat and pH stability, antimicrobial activity and cost, and where it can substitute.",
"lede": "Lactoferrin is in demand and expensive. Ovotransferrin, its egg-white relative, does much of the same work at a lower cost.",
"body": """
<h2>Two members of one family</h2>
<p>Both proteins belong to the transferrin family of iron-binding glycoproteins. Lactoferrin comes from milk, ovotransferrin from egg white, where it makes up about 13% of the protein. They share more than 50% sequence homology with bovine and human lactoferrin, and both are cationic and bind ferric iron (Fe³⁺).</p>

<h2>Side by side</h2>
<table class="spec compare">
<thead><tr><th scope="col"></th><th scope="col">Ovotransferrin</th><th scope="col">Bovine lactoferrin</th></tr></thead>
<tbody>
<tr><th scope="row">Source</th><td>Hen egg white</td><td>Cow's milk and whey</td></tr>
<tr><th scope="row">Iron binding</td><td>Fe³⁺, affinity comparable to lactoferrin</td><td>Fe³⁺</td></tr>
<tr><th scope="row">Stability at pH 7.0 and 9.0</th><td>Higher secondary-structure stability; less thermal aggregation</td><td>Lower</td></tr>
<tr><th scope="row">Heat at pH 5.0</th><td>More sensitive</td><td>Less sensitive</td></tr>
<tr><th scope="row">Iron delivery</th><td>Delivered iron without accumulation or gastric irritation in a gastric barrier model</td><td>Reference</td></tr>
<tr><th scope="row">Antimicrobial</th><td>Gram-positive and Gram-negative bacteria, fungi, viruses</td><td>Broad-spectrum</td></tr>
<tr><th scope="row">Cost</th><td>Lower</td><td>Higher</td></tr>
<tr><th scope="row">Allergen</th><td>Egg</td><td>Milk</td></tr>
</tbody>
</table>
<p class="note">Stability findings as reported by Bioseutica. The two proteins also differ in isoelectric point, particle size and hydrophobicity, so test them in your own formulation.</p>

<h2>Where ovotransferrin can stand in</h2>
<ul>
<li>Dietary supplements for iron and immune support</li>
<li>Pet food</li>
<li>Oral care: mouthwash, toothpaste, chewing gum</li>
<li>Skin care: lotions and face wash</li>
</ul>

<h2>Where to be careful</h2>
<p>The two proteins differ in allergen profile (egg rather than milk) and in heat sensitivity at acidic pH. Formulas built around a lactoferrin claim may also need new regulatory review. Switching works best when the purpose is function, such as iron binding, antimicrobial activity or emulsification, rather than a named-ingredient claim.</p>
""",
"faqs": [
  ("Is ovotransferrin cheaper than lactoferrin?", "Yes. Bioseutica offers it as a lower-cost alternative with similar function."),
  ("Does ovotransferrin bind iron as well as lactoferrin?", "Its iron-binding affinity is comparable to lactoferrin's."),
  ("Is ovotransferrin more heat-stable than lactoferrin?", "At neutral and alkaline pH (7.0 and 9.0), Bioseutica reports higher structural stability and less heat aggregation than bovine and human lactoferrin. At pH 5.0 it is more heat-sensitive."),
],
"products": ["ovotransferrin", "lysoguard-acnegel"],
},
{
"slug": "trypsin-grades-compared",
"name": "Choosing a trypsin grade",
"title": "Choosing a trypsin grade: cell culture, vaccines, mass spec or food",
"description": "Which porcine trypsin grade fits your process: USP/EP TRYPSIN I, low-endotoxin II, IV and 1:250, food-grade VI, pancreatin SE, or the non-mammalian AQUATRYP™.",
"lede": "Trypsin grades differ in three ways that matter: how pure the trypsin is, how much chymotrypsin comes with it, and how much endotoxin it carries.",
"body": """
<h2>Start with the process</h2>
<table class="spec">
<thead><tr><th scope="col">If your process is</th><th scope="col">Consider</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><td>Proteomics and mass spectrometry</td><td><a href="/products/trypsin-i/">TRYPSIN I</a></td><td>Highest purity, lowest chymotrypsin, USP/EP</td></tr>
<tr><td>Regulated vaccine or cell production</td><td><a href="/products/trypsin-i/">TRYPSIN I</a> or <a href="/products/trypsin-iv/">IV</a></td><td>Compliance, or low endotoxin with standardization</td></tr>
<tr><td>Routine cell culture and harvesting</td><td><a href="/products/trypsin-1-250/">TRYPSIN 1:250</a> or <a href="/products/trypsin-ii/">II</a></td><td>Low endotoxin, standard strength</td></tr>
<tr><td>Sensitive, primary or organoid cultures</td><td><a href="/products/aquatryp/">AQUATRYP™</a></td><td>Non-mammalian; works at room temperature</td></tr>
<tr><td>Whey hydrolysates and infant formula processing</td><td><a href="/products/trypsin-vi/">TRYPSIN VI</a> or <a href="/products/trypsin-ii/">II</a></td><td>Strong activity, or less bitterness with less chymotrypsin</td></tr>
<tr><td>Whole-pancreas digestion, PERT, medical foods</td><td><a href="/products/trypsin-se-pancreatin/">TRYPSIN SE</a></td><td>Full pancreatic enzyme complex</td></tr>
</tbody>
</table>

<h2>Why chymotrypsin matters</h2>
<p>Pancreatic trypsin comes with some chymotrypsin, a related protease that cuts next to aromatic amino acids. In mass spectrometry, that produces unexpected peptides. In food hydrolysis, it can produce bitter peptides. For digestive supplements, on the other hand, chymotrypsin is wanted. Check the chymotrypsin specification, not just the trypsin activity.</p>

<h2>Why endotoxin matters</h2>
<p>Endotoxins are fragments of Gram-negative bacterial membranes that trigger strong immune responses and can disturb cell cultures and contaminate biologics. TRYPSIN II, IV and 1:250 are specified at 10 EU/mg or less. AQUATRYP™ is below 1 EU/mL as supplied.</p>

<h2>Stopping the reaction</h2>
<p>After detachment, trypsin has to be stopped. Serum works, but it brings animal components and variability. <a href="/products/ovomucoid/">Ovomucoid</a> from egg white inhibits trypsin one-to-one and does not touch chymotrypsin.</p>
""",
"faqs": [
  ("What does USP U/mg mean?", "Units of enzyme activity per milligram, measured by the United States Pharmacopeia method. It allows grades from different suppliers to be compared."),
  ("Can trypsin be irradiated?", "TRYPSIN IV and TRYPSIN 1:250 come irradiated or non-irradiated, and both are suitable for direct use in culture media."),
],
"products": ["trypsin", "trypsin-i", "trypsin-ii", "trypsin-iv", "trypsin-1-250", "trypsin-vi", "trypsin-se-pancreatin", "aquatryp", "ovomucoid"],
},
{
"slug": "lysozyme-regulatory-status",
"name": "Lysozyme regulatory status by market",
"title": "Lysozyme regulatory status: US GRAS, EU E1105, TTB, Canada and JECFA",
"description": "Where egg-white lysozyme is permitted and under what rules: US GRAS (1998) and TTB for wine and beer, EU E1105 and Regulation 471/2012 for beer, Canada, JECFA.",
"lede": "A reference for regulatory and QA teams. Always confirm current rules for your product category and market before launch.",
"body": """
<h2>Summary by market</h2>
<table class="spec">
<thead><tr><th scope="col">Market or body</th><th scope="col">Status</th><th scope="col">Notes</th></tr></thead>
<tbody>
<tr><td>United States, FDA</td><td>GRAS, affirmed 1998</td><td>Food uses such as cheese</td></tr>
<tr><td>United States, TTB</td><td>Permitted in wine; authorized for beer in 2008</td><td>Bioseutica cites 27 CFR § 24.246</td></tr>
<tr><td>European Union</td><td>Food additive E1105</td><td>Listed in Regulation (EU) 1129/2011 (cheese uses)</td></tr>
<tr><td>European Union, beer</td><td>Permitted since 2012</td><td>Regulation (EU) 471/2012, for beer that is not pasteurized or sterile-filtered</td></tr>
<tr><td>European Union, wine</td><td>Permitted</td><td>Approved for winemaking since 1995, after Italian and French testing</td></tr>
<tr><td>Canada</td><td>Approved in 2000</td><td>Food and Drug Regulations, listed as 1122 Lysozyme</td></tr>
<tr><td>JECFA (FAO/WHO)</td><td>Classified as a food substance</td><td>An international reference used by many markets</td></tr>
</tbody>
</table>

<h2>Allergen labelling</h2>
<p>Lysozyme is derived from egg. In most markets, products containing it must declare egg as an allergen. In the EU, this includes wine treated with egg-derived fining or processing aids when residues are detectable. Check the threshold and wording rules in each export market.</p>

<h2>Pharmaceutical grade</h2>
<p>For medicines, Bioseutica's <a href="/products/api-lysozyme/">API Lysozyme</a> is made under cGMP and supported by an ASMF/DMF in CTD format. Its regulatory status follows the marketing authorization of each finished product.</p>

<h2>Feed</h2>
<p>Feed additive registration varies more by country than food status. Ask Bioseutica for the status of <a href="/products/inovapure/">inovapure®</a> or <a href="/products/entegard/">Entegard®</a> in your market.</p>
""",
"faqs": [
  ("Is lysozyme GRAS?", "Yes. Lysozyme's GRAS status in the US was affirmed in 1998."),
  ("What is lysozyme's E-number?", "E1105."),
  ("Is lysozyme allowed in beer in the EU?", "Yes, since 2012, in beer that will not be pasteurized or sterile-filtered, under Regulation (EU) 471/2012."),
],
"products": ["lysozyme", "lysolac", "lysovin", "lysobier", "api-lysozyme"],
},
]
