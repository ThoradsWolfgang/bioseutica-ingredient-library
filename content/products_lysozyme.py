"""Lysozyme-based products. Facts sourced from bioseutica.com product pages (Dec 2026)."""

OFF = "https://www.bioseutica.com/products/"

PRODUCTS = [
{
"slug": "lysozyme",
"name": "Lysozyme hydrochloride",
"family": "lysozyme",
"fraction": "lysozyme",
"product_line": "lysozyme_food",
"official": OFF + "lysozyme",
"title": "Lysozyme hydrochloride from egg white: uses, grades and regulatory status",
"description": "Food-grade lysozyme (E1105, GRAS) from hen egg white. How it works, where it is used, and which Bioseutica grade fits cheese, wine, beer, feed or pharma.",
"tagline": "The egg-white enzyme behind every product in Bioseutica's lysozyme range.",
"lede": "Lysozyme is a small, positively charged enzyme of 129 amino acids that breaks down the cell walls of Gram-positive bacteria. Bioseutica extracts it from hen egg white with a patented, solvent-free process and supplies the food grade as a microcrystalline, odourless powder with a faintly sweet taste.",
"facts": [
  ("Source", "Hen egg white"),
  ("Enzyme", "Muramidase (1,4-β-N-acetylmuramidase)"),
  ("CAS", "9001-63-2"),
  ("EC", "3.2.1.17"),
  ("Form", "Microcrystalline powder"),
  ("Process", "Patented, solvent-free extraction"),
  ("US status", "GRAS, affirmed 1998"),
  ("EU status", "Food additive E1105"),
  ("Certificates", "Kosher, Halal; avian-flu-virus-free certification from Institut Pasteur Texcell"),
],
"body": """
<h2>What lysozyme does</h2>
[[diagram:mechanism]]
<p>Bacterial cell walls are held together by peptidoglycan, a mesh of sugar chains cross-linked by short peptides. Lysozyme cuts the bond between two of those sugars, N-acetylmuramic acid and N-acetylglucosamine. In Gram-positive bacteria, where peptidoglycan sits on the outside of the cell, the wall weakens and the cell bursts under its own osmotic pressure.</p>
<p>Gram-negative bacteria are shielded by an outer membrane, so the enzymatic effect is weaker. Lysozyme still binds the negatively charged lipopolysaccharides on that membrane, and Bioseutica cites work showing it can cross both membranes of <i>E. coli</i>. In vitro studies have also reported activity against some viruses and against the yeast <i>Candida albicans</i>.</p>

<h2>How Bioseutica produces it</h2>
<p>Bioseutica and its predecessor companies have made egg-derived lysozyme since the 1950s. The first industrial-scale lysozyme plant opened in Nunspeet, the Netherlands, in 1974. Extraction uses a patented process with no organic solvents, and free-range egg sourcing is available on request.</p>
<p>Bioseutica reports that it is the only lysozyme producer certified by Institut Pasteur Texcell for the absence of avian influenza virus. It is also developing a technical-grade lysozyme recovered from residual feed streams, a circular-economy project co-funded by the EU's regional development fund (EFRO).</p>

<h2>Where it is used</h2>
<ul>
<li><b>Dairy:</b> preventing late blowing in hard and semi-hard cheese, and in other dairy products such as yogurt.</li>
<li><b>Wine and beer:</b> controlling lactic acid bacteria and reducing reliance on sulfites or pasteurization.</li>
<li><b>Other foods:</b> fresh fruit and vegetables, seafood, fresh and processed meat, sushi and noodles.</li>
<li><b>Active packaging:</b> antimicrobial films made from PVOH, whey protein, zein or chitosan.</li>
<li><b>Animal nutrition:</b> feed additives for poultry, swine and aquaculture raised without antibiotics.</li>
<li><b>Personal care:</b> oral-care products for mouth ulcers and sore throats, skin care and eye drops.</li>
<li><b>Pharmaceuticals:</b> as an active pharmaceutical ingredient (see <a href="/products/api-lysozyme/">API Lysozyme</a>).</li>
</ul>

<h2>Choosing the right lysozyme product</h2>
<p>The base ingredient is the same across the range. The products differ in grade, formulation and the documentation that comes with them.</p>
<table class="spec">
<thead><tr><th scope="col">If you make</th><th scope="col">Start with</th></tr></thead>
<tbody>
<tr><td>Hard or semi-hard cheese</td><td><a href="/products/lysolac/">LYSOLAC®</a></td></tr>
<tr><td>Wine, including low-sulfite and low/no-alcohol wine</td><td><a href="/products/lysovin/">LYSOVIN™</a></td></tr>
<tr><td>Unpasteurized or low/no-alcohol beer</td><td><a href="/products/lysobier/">LYSOBIER®</a></td></tr>
<tr><td>Livestock feed or pet food</td><td><a href="/products/inovapure/">inovapure®</a> or <a href="/products/entegard/">Entegard®</a></td></tr>
<tr><td>Medicines or medical devices</td><td><a href="/products/api-lysozyme/">API Lysozyme</a></td></tr>
<tr><td>Antiviral hygiene or device formulations</td><td><a href="/products/lysoht/">LysOHT®</a></td></tr>
</tbody>
</table>
""",
"faqs": [
  ("Is lysozyme the same as lysozyme hydrochloride?", "Lysozyme is usually sold as its hydrochloride salt, which is the stable, water-soluble form. Bioseutica's food-grade product is lysozyme hydrochloride."),
  ("Does lysozyme work against Gram-negative bacteria?", "Less directly. Their outer membrane protects the peptidoglycan layer that lysozyme attacks. Lysozyme still binds the membrane's lipopolysaccharides, but it is most effective against Gram-positive organisms such as Clostridium, Listeria and lactic acid bacteria."),
  ("Is egg-white lysozyme an allergen?", "It comes from egg, so it is generally treated as an egg allergen for labelling. Check the rules in each market where the finished product will be sold."),
  ("What is lysozyme's E-number?", "In the EU, lysozyme is authorized as food additive E1105."),
],
"apps": ["cheesemaking", "winemaking", "brewing", "food-preservation", "animal-nutrition", "personal-care"],
"related": ["lysolac", "lysovin", "lysobier", "api-lysozyme"],
},

{
"slug": "api-lysozyme",
"name": "API Lysozyme",
"family": "lysozyme",
"fraction": "lysozyme",
"product_line": "pharma",
"official": OFF + "api-lysozyme",
"title": "API Lysozyme: cGMP pharmaceutical-grade lysozyme with ASMF/DMF",
"description": "Pharmaceutical-grade lysozyme hydrochloride made under cGMP in the Netherlands, with an ASMF/DMF in CTD format, a 60-month shelf life and a nitrosamine-free profile.",
"tagline": "Bioseutica's highest-purity lysozyme, made under cGMP for use as an active pharmaceutical ingredient.",
"lede": "API Lysozyme is lysozyme hydrochloride from hen egg white, manufactured under cGMP at a site Bioseutica describes as approved by the Dutch health authority. It is documented in an Active Substance Master File / Drug Master File in CTD format.",
"facts": [
  ("Grade", "Pharmaceutical, active pharmaceutical ingredient"),
  ("Source", "Hen egg white"),
  ("Manufacture", "cGMP, the Netherlands"),
  ("Dossier", "ASMF / DMF in CTD format"),
  ("Shelf life", "Up to 60 months; no special storage conditions"),
  ("Impurities", "Meets ICH Q3D; nitrosamine-free"),
  ("Viral safety", "Viral clearance studies completed"),
  ("Sold by", "Kilogram"),
],
"body": """
<h2>Quality profile</h2>
<p>The process uses only water, with no organic solvents. The material is non-GMO and of non-microbial origin. Bioseutica states it is free of nitrosamines and meets ICH Q3D for elemental impurities without extra specifications. Viral clearance studies support the absence of adventitious agents.</p>
<p>Bioseutica says it was the first company to hold a Drug Master File for lysozyme as a pharmaceutical active.</p>

<h2>How lysozyme acts in medicines</h2>
<p>The antibacterial action comes from breaking down bacterial cell walls. Bioseutica also describes antiviral effects, such as binding viral nucleic acids and interfering with syncytia formation, along with anti-inflammatory and immune-modulating effects. It notes that the full mode of action is not yet fully understood. Taken orally, lysozyme acts in the mouth and gut. Applied topically, it acts at the site of damaged tissue.</p>

<h2>Dosage forms</h2>
<p>Formulators use API Lysozyme in tablets, capsules, lozenges, orodispersible films, mouthwashes and gargles, topical gels and creams, nasal sprays and eye solutions.</p>

<h2>Therapeutic areas</h2>
<p>Bioseutica lists oral and throat conditions, dental and periodontal care, nasal and sinus conditions, eye and ear infections, gut-related conditions, urogenital infections and wound care. It also lists supportive care for oral mucositis and radiation dermatitis during cancer treatment, and cites older studies in herpes infections. Approved indications depend on the marketing authorization in each country.</p>
""",
"faqs": [
  ("Is there a Drug Master File for API Lysozyme?", "Yes. Bioseutica maintains an ASMF/DMF in CTD format. Contact Bioseutica to arrange access for your regulatory submission."),
  ("What is the shelf life?", "Up to 60 months, with no special storage conditions required."),
  ("Does API Lysozyme carry a nitrosamine risk?", "Bioseutica states the API is nitrosamine-free. The process uses only water and no solvents."),
],
"apps": ["pharmaceuticals"],
"related": ["lysozyme", "lysoht", "amcipatricin"],
},

{
"slug": "inovapure",
"name": "inovapure®",
"family": "lysozyme",
"fraction": "lysozyme",
"product_line": "pet_lysozyme",
"official": OFF + "inovapure",
"title": "inovapure® feed-grade lysozyme for poultry, livestock and pet food",
"description": "inovapure® 213 and 235: purified feed-grade lysozyme for antibiotic-free animal production and pet food, with heat-stability data and GRAS, JECFA and Canadian status.",
"tagline": "Purified feed-grade lysozyme for antibiotic-free livestock production and pet food.",
"lede": "inovapure® is Bioseutica's feed-grade brand of purified egg-white lysozyme, sold in two formulations, inovapure® 213 and inovapure® 235. Its main use is supporting gut health in poultry and other animals raised without antibiotics.",
"facts": [
  ("Grade", "Feed"),
  ("Formulations", "inovapure® 213, inovapure® 235"),
  ("Source", "Hen egg white"),
  ("Structure", "Four disulfide bridges, which make it very stable"),
  ("US status", "GRAS (FDA, 1998)"),
  ("International", "JECFA-classified as a food substance"),
  ("Canada", "Food and Drug Regulations, listed as 1122 Lysozyme"),
  ("Certificates", "Kosher and Halal on request"),
],
"body": """
<h2>Why lysozyme in feed</h2>
<p>Producers who stop using antibiotic growth promoters need other ways to keep harmful gut bacteria in check. Lysozyme is a natural antimicrobial enzyme. It works best against Gram-positive bacteria such as <i>Clostridium perfringens</i>, which drives necrotic enteritis in broilers, and its chitinase-like activity also helps against some fungi. Bioseutica says inovapure® supports gut health and immunity, feed efficiency and nutrient absorption.</p>
<p>A Bioseutica technical bulletin summarizes case reports of inovapure® given in drinking water at the first signs of necrotic enteritis in broiler flocks.</p>

<h2>Stability data</h2>
<p>Heat is unavoidable in pelleted feed and extruded pet food, so stability matters. These are Bioseutica's published figures:</p>
<table class="spec">
<thead><tr><th scope="col">Condition</th><th scope="col">Activity loss</th></tr></thead>
<tbody>
<tr><td>Solid, room temperature, 5 years</td><td>About 5%</td></tr>
<tr><td>Solid, 45 °C, 12 months</td><td>9%</td></tr>
<tr><td>Solid, 56 °C, 6 months</td><td>17%</td></tr>
<tr><td>Crystalline, 160 °C, 1 hour</td><td>None; full activity retained</td></tr>
<tr><td>22% aqueous solution, 4 °C, 18 months</td><td>5%</td></tr>
<tr><td>22% aqueous solution, room temperature</td><td>About 6-month shelf life</td></tr>
</tbody>
</table>

<h2>Organisms Bioseutica lists</h2>
<p><b>Spoilage:</b> <i>Clostridium thermosaccharolyticum</i>, <i>Bacillus stearothermophilus</i>, <i>Clostridium tyrobutyricum</i>.<br>
<b>Pathogens:</b> <i>Listeria monocytogenes</i>, <i>Clostridium botulinum</i>, <i>Campylobacter jejuni</i>, <i>Pseudomonas</i> spp., <i>Salmonella</i> Enteritidis.</p>

<h2>inovapure® or Entegard®?</h2>
<p>Both are lysozyme-based. inovapure® is purified feed-grade lysozyme, suited to manufacturers who formulate their own premixes or pet food recipes. <a href="/products/entegard/">Entegard®</a> is Bioseutica's range of feed additives organized by species: poultry, swine and aquaculture.</p>
""",
"faqs": [
  ("Can inovapure® be used in pet food?", "Yes. Bioseutica positions inovapure® for feed for both livestock and pets."),
  ("Does lysozyme survive feed pelleting?", "Bioseutica's data show the crystalline form keeps full activity after one hour at 160 °C. Dry powder loses about 9% over 12 months at 45 °C. Confirm performance under your own processing conditions."),
  ("What is the difference between inovapure® 213 and 235?", "They are two formulations of the same purified lysozyme. Ask Bioseutica for the technical data sheet that fits your process."),
],
"apps": ["animal-nutrition"],
"related": ["entegard", "lysozyme", "ovotransferrin"],
},

{
"slug": "entegard",
"name": "Entegard®",
"family": "lysozyme",
"fraction": "lysozyme",
"product_line": "animal_nutrition",
"official": OFF + "entegard",
"title": "Entegard® lysozyme feed additive for poultry, swine and aquaculture",
"description": "Entegard® Poultry, Swine and Aqua: lysozyme-based feed additives for producers raising animals without antibiotics, given in feed or drinking water.",
"tagline": "Lysozyme feed additives for poultry, swine and fish raised without antibiotics.",
"lede": "Entegard® is a range of lysozyme-based feed additives for producers raising animals without antibiotics (RWA) or running antibiotic-free (ABF) programs. It comes in versions for poultry, swine and aquaculture and can be given in feed or drinking water.",
"facts": [
  ("Active", "Lysozyme from hen egg white"),
  ("Range", "Entegard® Poultry, Entegard® Swine, Entegard® Aqua"),
  ("Administration", "Feed or drinking water"),
  ("Programs", "RWA and ABF production; antibiotic withdrawal periods for layers and broilers"),
],
"body": """
<h2>What it is designed to do</h2>
<p>Entegard® is designed to keep the gut flora balanced and the intestinal barrier intact. A healthy intestinal wall absorbs nutrients better and gives pathogens fewer places to take hold. Bioseutica positions the range for antibiotic withdrawal periods in layers and broilers, and for producers who have taken antibiotics out of their programs altogether.</p>

<h2>Species range</h2>
<table class="spec">
<thead><tr><th scope="col">Product</th><th scope="col">For</th></tr></thead>
<tbody>
<tr><td>Entegard® Poultry</td><td>Broilers and layers</td></tr>
<tr><td>Entegard® Swine</td><td>Pigs</td></tr>
<tr><td>Entegard® Aqua</td><td>Aquaculture</td></tr>
</tbody>
</table>

<h2>What to ask for when evaluating it</h2>
<p>Bioseutica's product page does not publish inclusion rates or trial results. For a nutritionist's evaluation, ask for:</p>
<ul>
<li>Recommended inclusion rates by species and production phase</li>
<li>Trial data relevant to your production system</li>
<li>Registration status in your country</li>
<li>Compatibility with your premix and water-line equipment</li>
</ul>
<p>Use the request form below, and the request will go to the right technical contact.</p>
""",
"faqs": [
  ("Can Entegard® be given in drinking water?", "Yes. Bioseutica lists both feed and drinking water as routes of administration."),
  ("Is Entegard® an antibiotic?", "No. Its active ingredient is lysozyme, a natural enzyme from egg white. It is designed for programs that do not use antibiotics."),
],
"apps": ["animal-nutrition"],
"related": ["inovapure", "lysozyme"],
},

{
"slug": "lysobier",
"name": "LYSOBIER®",
"family": "lysozyme",
"fraction": "lysozyme",
"product_line": "lysobier",
"official": OFF + "lysobier",
"title": "LYSOBIER® lysozyme for beer: stop lactic acid bacteria without pasteurizing",
"description": "LYSOBIER® controls Pediococcus and other lactic acid bacteria in unpasteurized, unfiltered and low/no-alcohol beer. TTB-authorized in the US since 2008; permitted in EU beer since 2012.",
"tagline": "Lysozyme for brewers who don't pasteurize or sterile-filter.",
"lede": "LYSOBIER® is egg-white lysozyme for beer. It kills lactic acid bacteria such as <i>Pediococcus damnosus</i> that sour beer, cause haze and make it ropy. It is aimed at beer that is not pasteurized or sterile-filtered, including craft, bottle-conditioned and low- and no-alcohol beer.",
"facts": [
  ("Active", "Lysozyme from hen egg white"),
  ("Targets", "Lactic acid bacteria, including Pediococcus damnosus"),
  ("Added at", "Pitched yeast, wort cooling and fermentation, or bottling"),
  ("United States", "Authorized by TTB in 2008 (27 CFR § 24.246)"),
  ("European Union", "Permitted since 2012 in beer that is not pasteurized or sterile-filtered (Reg. (EU) 471/2012)"),
  ("Certificates", "FSSC 22000, Kosher"),
  ("Sold by", "Kilogram"),
],
"body": """
<h2>The problem it solves</h2>
<p>Lactic acid bacteria compete with yeast for sugar, which slows fermentation. They also produce off-flavours, haze and the stringy texture brewers call ropiness. Pasteurization and sterile filtration remove the risk but change the beer. Low- and no-alcohol beer is especially exposed, because it has little or no ethanol to slow spoilage organisms.</p>

<h2>How it works in beer</h2>
<p>Lactic acid bacteria are Gram-positive, which leaves their cell walls exposed to lysozyme. LYSOBIER® breaks those walls down and leaves brewing yeast intact. Bioseutica also notes that lysozyme has natural emulsifying properties that help stabilize foam.</p>

<h2>Where brewers add it</h2>
<ul>
<li><b>Pitched yeast:</b> cleaning up repitched yeast. Bioseutica describes it as a gentler alternative to acid washing.</li>
<li><b>Wort cooling and fermentation:</b> protecting fermentation from contamination.</li>
<li><b>Bottling:</b> protecting bottle-conditioned and unfiltered beer through distribution.</li>
</ul>

<h2>Reported benefits</h2>
<ul>
<li>Prevents lactic acid bacteria spoilage</li>
<li>Fewer off-flavours, less ropiness and less haze, including chill haze</li>
<li>Better foam stability and quality</li>
<li>Longer shelf life without pasteurization or filtration</li>
<li>A slight improvement in taste in independent blind tests, according to Bioseutica</li>
</ul>

<h2>Dosage</h2>
<p>Bioseutica does not publish a standard dose because it depends on the beer, the contamination risk and the stage of addition. Request the technical sheet or a sample below to set up a trial.</p>
""",
"faqs": [
  ("Is lysozyme legal in beer in the US?", "Yes. The Alcohol and Tobacco Tax and Trade Bureau (TTB) authorized lysozyme for beer in 2008."),
  ("Can I use LYSOBIER® in pasteurized beer in the EU?", "The EU authorization under Regulation (EU) 471/2012 covers beer that will not be pasteurized or sterile-filtered. Those are the beers that need it most."),
  ("Does LYSOBIER® affect brewing yeast?", "No. Lysozyme targets bacterial cell walls, and yeast cell walls have a different structure. Bioseutica positions LYSOBIER® for cleaning repitched yeast."),
  ("Does beer treated with LYSOBIER® need an allergen label?", "Lysozyme is egg-derived, so egg allergen labelling rules generally apply. Check the requirements in each market where the beer is sold."),
  ("Is LYSOBIER® suitable for non-alcoholic beer?", "Yes. Bioseutica lists low- and no-alcohol beer as a core application."),
],
"apps": ["brewing"],
"related": ["lysozyme", "lysovin", "lysolac"],
},

{
"slug": "lysolac",
"name": "LYSOLAC®",
"family": "lysozyme",
"fraction": "lysozyme",
"product_line": "lysozyme_food",
"official": OFF + "lysolac",
"title": "LYSOLAC® lysozyme for cheese: prevent late blowing from Clostridium tyrobutyricum",
"description": "LYSOLAC® stops late blowing in Gouda, Grana Padano, Manchego and other hard cheeses at 25–35 mg per litre of milk. E1105, GRAS, FSSC 22000.",
"tagline": "Lysozyme that stops late blowing in hard and semi-hard cheese, used by cheesemakers for more than 30 years.",
"lede": "LYSOLAC® is egg-white lysozyme added to cheese milk. It controls <i>Clostridium tyrobutyricum</i>, the bacterium that causes late blowing, cracks and slits during ripening. A dose of 25–35 mg per litre of milk is enough to prevent late blowing.",
"facts": [
  ("Active", "Lysozyme from hen egg white"),
  ("Target", "Clostridium tyrobutyricum"),
  ("Dose", "25–35 mg per litre of milk"),
  ("Forms", "Granular, or ready-mixed liquid"),
  ("Pack sizes", "Granular: 50 g and 100 g pouches, 500 g canister, 10–20 kg and larger. Liquid: 20–1,000 L"),
  ("Shelf life", "Granular: about 3 years, kept dry at 15–25 °C"),
  ("Regulatory", "EU E1105 (Reg. 1129/2011); US GRAS (1998); Canada (2000); JECFA"),
  ("Certificates", "FSSC 22000; Halal and Kosher on request"),
],
"body": """
<h2>Late blowing, briefly</h2>
<p>Spores of <i>Clostridium tyrobutyricum</i> get into milk, often from silage, and survive pasteurization. Weeks into ripening they germinate and ferment lactate into butyric acid and gas. The result is cracks, slits, swollen wheels and off-flavours, sometimes long after the cheese has left the vat.</p>

<h2>How LYSOLAC® works</h2>
[[diagram:lateblowing]]
<p>At the pH of milk, lysozyme carries a positive charge and binds to negatively charged casein. That means it stays in the curd instead of draining away with the whey, and it stays active throughout ripening. Gram-positive bacteria such as <i>C. tyrobutyricum</i> are killed as their cell walls break down, including cells that emerge as spores germinate during ripening.</p>

<h2>Cheeses it is used in</h2>
<p>Hard, semi-hard and soft cheeses, including Grana Padano DOP, Gouda, Manchego, Cheddar, Danbo, Edam, Havarti, Saint-Paulin, Samsø, Tilsiter, Comté, Montasio, Emmental, Mimolette and Provolone.</p>

<h2>Dosing and cost</h2>
<p>At around 30 mg per litre, a 500 g canister treats about 16,500 litres of milk. Bioseutica puts the cost at about €0.04 per kilogram of finished cheese. The granules dissolve directly in milk, so no special equipment is needed.</p>

<h2>What it doesn't change</h2>
<p>Bioseutica states that LYSOLAC® leaves starter cultures unharmed and does not alter the cheese's flavour, texture or aroma.</p>
""",
"faqs": [
  ("How much LYSOLAC® do I need?", "25–35 mg per litre of milk prevents late blowing. 500 g treats about 16,500 litres at a typical dose."),
  ("Will lysozyme harm my starter cultures?", "Bioseutica states that LYSOLAC® preserves starter cultures at the recommended dose. If you use an unusual culture, run a small trial batch first."),
  ("What else is used to prevent late blowing?", "The common alternatives are nitrate (E251/E252) and mechanical removal of spores by bactofugation or microfiltration. Lysozyme is often chosen where nitrate is restricted or unwanted, and it needs no capital equipment."),
  ("Does cheese made with LYSOLAC® need an egg allergen label?", "In most markets, yes. Lysozyme is egg-derived. Check local labelling rules for each export market."),
],
"apps": ["cheesemaking", "food-preservation"],
"related": ["lysozyme", "phospholipase-a2", "trypsin-vi"],
},

{
"slug": "lysovin",
"name": "LYSOVIN™",
"family": "lysozyme",
"fraction": "lysozyme",
"product_line": "lysozyme_food",
"official": OFF + "lysovin",
"title": "LYSOVIN™ lysozyme for winemaking: control malolactic fermentation, cut SO₂",
"description": "LYSOVIN™ controls Oenococcus, Pediococcus and Lactobacillus in wine, manages malolactic fermentation and reduces sulfite use. Approved for winemaking since 1995; TTB-permitted.",
"tagline": "Lysozyme that gives winemakers control over lactic acid bacteria and malolactic fermentation with less SO₂.",
"lede": "LYSOVIN™ is a patented lysozyme preparation for wine. It inhibits the lactic acid bacteria that drive malolactic fermentation and many wine faults, leaves wine yeast unaffected, and lets winemakers cut back on or delay sulfite additions.",
"facts": [
  ("Active", "Lysozyme from hen egg white"),
  ("Targets", "Oenococcus oeni, Lactobacillus spp., Pediococcus spp. (incl. P. damnosus, P. parvulus), Leuconostoc mesenteroides"),
  ("Added", "To the must, before settling, or later depending on the goal"),
  ("Approvals", "Winemaking use since 1995, after testing by Italian and French authorities; TTB-permitted in the US; JECFA"),
  ("Certificates", "Kosher"),
  ("Sold by", "Kilogram"),
],
"body": """
<h2>What it controls</h2>
<p>Lactic acid bacteria can be wanted, as in malolactic fermentation (MLF), or a source of faults. LYSOVIN™ lets the winemaker decide when they work. Bioseutica lists control of these faults and compounds:</p>
<ul>
<li>Volatile acidity and excess acetic acid</li>
<li>Mousy taint, geranium tone and acrolein-related bitterness</li>
<li>Mannitol and excess diacetyl</li>
<li>Biogenic amines: histamine, cadaverine and putrescine</li>
</ul>

<h2>Winemaking uses</h2>
<ul>
<li><b>Managing MLF:</b> preventing, delaying, slowing or stopping it, or taking it only as far as wanted.</li>
<li><b>Stabilizing after MLF:</b> holding back <i>O. oeni</i> once malolactic fermentation is complete.</li>
<li><b>Blending:</b> keeping MLF from starting when wines with and without MLF are combined.</li>
<li><b>White wines:</b> lees ageing without MLF, or delaying the first SO₂ addition to avoid reductive aromas.</li>
<li><b>Reds and sparkling wines</b> made without MLF.</li>
<li><b>Micro-oxygenation:</b> delaying MLF to widen the window for micro-oxygenation.</li>
<li><b>Lower-sulfite and low/no-alcohol wines</b>, and wine-based waters.</li>
</ul>

<h2>Dose and timing</h2>
<p>The effect depends on both the dose and when it is added, so Bioseutica sets them with each winery rather than publishing a single figure. Ask for the technical sheet and the six studies Bioseutica cites on lysozyme in wine. They cover MLF inhibition, sulfite replacement, histamine control and ice wine ageing.</p>
""",
"faqs": [
  ("Can lysozyme replace SO₂ in wine?", "It can reduce or delay SO₂ use by taking over control of lactic acid bacteria. SO₂ also protects against oxidation and acts on other organisms, so most winemakers use lysozyme alongside a lower SO₂ dose rather than as a complete replacement."),
  ("Does LYSOVIN™ affect wine yeast?", "No. Bioseutica states it leaves wine yeast unaffected, because yeast cell walls are not a target for lysozyme."),
  ("Is lysozyme permitted in US wine?", "Yes. The TTB permits lysozyme in winemaking."),
  ("Does wine treated with lysozyme need an allergen label?", "In the EU, wines treated with egg-derived products such as lysozyme carry egg allergen labelling when residues are present. Check the rules for each market."),
],
"apps": ["winemaking"],
"related": ["lysozyme", "lysobier"],
},

{
"slug": "lysoht",
"name": "LysOHT®",
"family": "specialties",
"fraction": "lysozyme",
"product_line": "specialties",
"official": OFF + "lysoht",
"title": "LysOHT® heat-treated lysozyme with in-vitro antiviral activity",
"description": "LysOHT® is a patented heat-treated lysozyme hydrochloride with antibacterial and in-vitro antiviral activity, for hygiene products, medical devices and topical formulations.",
"tagline": "A heat-treated lysozyme that adds antiviral activity in cell studies to lysozyme's antibacterial action.",
"lede": "LysOHT® is hen egg-white lysozyme modified with a patented heat-treatment process. In cell studies run with the University of Milan, it inhibited SARS-CoV-2, which conventional lysozyme did not, while keeping its antibacterial enzyme activity.",
"facts": [
  ("Source", "Hen egg white"),
  ("Process", "Proprietary, patented heat treatment"),
  ("Solubility", "High in water"),
  ("Effective concentration in vitro", "1.0–1.5 mg/mL (0.1–0.15% w/v), dose-dependent"),
  ("Patents", "International family from WO2021229430"),
  ("Profile", "Natural origin, vegetarian, clean label"),
],
"body": """
<h2>What makes it different</h2>
<p>In standard Vero cell assays, conventional lysozyme showed no significant antiviral activity. LysOHT® showed two effects against SARS-CoV-2 (lineage B.1 with the D614G spike mutation):</p>
<ul>
<li><b>In already infected cells:</b> it inhibited viral replication.</li>
<li><b>In uninfected cells exposed to the virus:</b> it reduced infection.</li>
</ul>
<p>The enzyme's antibacterial activity is retained, which gives formulators one ingredient with both antibacterial and antiviral activity.</p>

<h2>Intended applications</h2>
<ul>
<li><b>Hygiene and biocidal products</b> for healthcare facilities, schools, workplaces and homes</li>
<li><b>Medical devices</b> such as nasal sprays, oral gels, wound care and ophthalmic devices</li>
<li><b>Topical oral and nasal formulations</b> that support mucosal barriers</li>
</ul>

<h2>Regulatory position</h2>
<p>The antiviral data are from cell studies. LysOHT® is not an approved antiviral medicine. Any pharmaceutical or medical-device use requires further safety and efficacy evaluation and approval in each jurisdiction. The patent family covers antiviral use against SARS-CoV-2, on its own or combined with <a href="/products/ovotransferrin/">ovotransferrin</a>.</p>
""",
"faqs": [
  ("How is LysOHT® different from regular lysozyme?", "A patented heat treatment gives it antiviral activity in cell assays that conventional lysozyme did not show, while it keeps its antibacterial enzyme activity."),
  ("Is LysOHT® approved as an antiviral?", "No. The antiviral data are from cell studies. Its use in medicines or medical devices depends on regulatory evaluation in each market."),
],
"apps": ["pharmaceuticals", "personal-care"],
"related": ["lysozyme", "api-lysozyme", "ovotransferrin"],
},

{
"slug": "lysoguard-acnegel",
"name": "LYSOGUARD Acnegel®",
"family": "specialties",
"fraction": None,
"product_line": "specialties",
"official": OFF + "lysoguard-acnegel",
"title": "LYSOGUARD Acnegel®: egg-white protein anti-blemish gel for private label",
"description": "Transparent anti-blemish gel with lysozyme and ovotransferrin. Alcohol-, fragrance-, silicone- and paraben-free, with 2-year stability. Available for B2B and private label.",
"tagline": "A finished anti-blemish gel built on two egg-white proteins, available to brands and private-label partners.",
"lede": "LYSOGUARD Acnegel® is a clear topical gel for oily, combination and blemish-prone skin. Its actives are two egg-white proteins, lysozyme and ovotransferrin. Bioseutica supplies it to dermocosmetic brands, pharmacy lines and private-label programs, not to retail consumers.",
"facts": [
  ("Format", "Transparent topical gel"),
  ("INCI", "Aqua, glycerol, propylene glycol, disteareth-100 IPDI, lysozyme, ovotransferrin, sodium benzoate"),
  ("Free from", "Alcohol, fragrance, silicones, parabens, microplastics"),
  ("Stability", "2 years"),
  ("IP", "Patent pending (2024398908; EP4470525)"),
  ("Allergen", "Contains egg-derived ingredients"),
],
"body": """
<h2>The formula</h2>
<p>Lysozyme provides antibacterial activity, and Bioseutica also describes anti-inflammatory and antioxidant effects. Ovotransferrin binds iron, which bacteria need to grow, and adds antibacterial, antifungal and antioxidant activity. The base is short and simple, which makes it easy to position for sensitive skin and microbiome-conscious skin care.</p>

<h2>Testing</h2>
<ul>
<li><b>In vitro:</b> tested against acne-associated microorganisms <i>Cutibacterium acnes</i>, <i>Corynebacterium minutissimum</i>, <i>Corynebacterium diphtheriae</i> and <i>Staphylococcus aureus</i>.</li>
<li><b>In vivo:</b> efficacy study in 20 volunteers over 28 days.</li>
</ul>
<p>Results are shared with qualified business partners. Request them with the form below.</p>

<h2>Who it is for</h2>
<p>Formulators, dermocosmetic and pharmacy brands, private-label partners, finished-product manufacturers and professional skin-care lines that want an anti-blemish gel, a daily balancing gel or a soothing product for visibly stressed skin.</p>
""",
"faqs": [
  ("Can I buy LYSOGUARD Acnegel® for personal use?", "No. It is supplied only to businesses for professional evaluation, private label or finished-product manufacturing."),
  ("Is the formula free of alcohol and fragrance?", "Yes. It is alcohol-free and fragrance-free, and contains no silicones, parabens or microplastics."),
],
"apps": ["personal-care"],
"related": ["ovotransferrin", "lysozyme", "lysoguard-immune"],
},

{
"slug": "lysoguard-immune",
"name": "LYSOGUARD Immune®",
"family": "specialties",
"fraction": None,
"product_line": "specialties",
"official": OFF + "lysoguard-immune",
"title": "LYSOGUARD Immune®: lysozyme and zinc nutraceutical for immune formulations",
"description": "LYSOGUARD Immune® pairs egg-white lysozyme with zinc for immune and gut-health supplements. Ovo-vegetarian, gluten- and lactose-free. Available as a finished formula or an ingredient.",
"tagline": "Egg-white lysozyme with zinc, offered as a finished formula and as an ingredient.",
"lede": "LYSOGUARD Immune® combines egg-white lysozyme with zinc for supplements aimed at immune function and gut health. Bioseutica offers it both as a finished nutraceutical formula and as an ingredient for brands to build on.",
"facts": [
  ("Actives", "Egg-white lysozyme, zinc"),
  ("Diet", "Ovo-vegetarian, gluten-free, lactose-free"),
  ("Free from", "Added sugars, flavours, colours, preservatives"),
  ("Absorption", "Best taken on an empty stomach; serum peak 30–60 minutes after intake, per Bioseutica"),
  ("Allergen", "Contains egg"),
],
"body": """
<h2>How Bioseutica describes the mechanism</h2>
<p>Orally taken lysozyme reaches the gut lining, where it interacts with Peyer's patches and intraepithelial lymphocytes. Bioseutica describes macrophages processing it and presenting it with MHC class II molecules, which recruits and activates T lymphocytes. Food intake significantly lowers serum levels, so it is best taken on an empty stomach.</p>

<h2>Formulation uses</h2>
<ul>
<li>Immune support supplements</li>
<li>Gut-health formulations</li>
<li>Recovery-focused nutraceuticals</li>
</ul>

<h2>Claims and compliance</h2>
<p>Zinc has an authorized EU health claim for contributing to the normal function of the immune system. Claims for lysozyme itself depend on the market and need case-by-case review. Bioseutica can share its literature summary with formulators preparing a dossier.</p>
""",
"faqs": [
  ("Is LYSOGUARD Immune® suitable for vegetarians?", "It is ovo-vegetarian. It contains egg-derived lysozyme but no meat or dairy."),
  ("Can I use it as an ingredient in my own supplement?", "Yes. Bioseutica offers it as an ingredient as well as a finished formula."),
],
"apps": ["supplements-nootropics"],
"related": ["na2r", "lysozyme", "lysoguard-acnegel"],
},
]
