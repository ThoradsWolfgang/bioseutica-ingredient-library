"""Egg proteins and NA2R. Facts sourced from bioseutica.com product pages (Dec 2026)."""

OFF = "https://www.bioseutica.com/products/"

PRODUCTS = [
{
"slug": "na2r",
"name": "NA2R®",
"family": "specialties",
"fraction": None,
"product_line": "na2r",
"official": OFF + "na2r",
"title": "NA2R® egg-white hydrolysate nootropic: tryptophan, mood and focus",
"description": "NA2R® is a patented egg-white hydrolysate that raises the Trp:LNAA ratio. Studied for fatigue, emotional processing and decision speed. FDA NDI-notified, Halal, Kosher, NZVT-listed.",
"tagline": "A clinically studied, egg-derived nootropic that helps tryptophan reach the brain.",
"lede": "NA2R® is a patented egg-white protein hydrolysate for supplements, beverages and functional foods. Its amino acid profile raises the blood ratio of tryptophan to the amino acids it competes with to reach the brain, where tryptophan is the building block of serotonin. It has been notified to the US FDA as a New Dietary Ingredient, and the FDA had no questions.",
"facts": [
  ("Type", "Egg-white protein hydrolysate"),
  ("Mechanism", "Raises the plasma Trp:LNAA ratio"),
  ("Doses studied", "2 g or 4 g in a single dose; 0.5 g twice daily for 19 days"),
  ("United States", "NDI-notified; FDA had no questions"),
  ("Sport", "Listed as non-doping by NZVT (Netherlands); not on the WADA prohibited list"),
  ("Certificates", "Halal, Kosher"),
  ("Allergen", "Egg-derived; treat as a potential allergen"),
  ("Formats", "Supplements, RTD and RTM beverages, energy drinks, functional foods, confectionery"),
],
"body": """
<h2>The tryptophan bottleneck</h2>
<p>Tryptophan is the dietary precursor of serotonin, but it has to compete for the transporter that carries it across the blood–brain barrier. Its competitors are the other large neutral amino acids (LNAAs): leucine, isoleucine, valine, phenylalanine and tyrosine. Most dietary protein contains far more of these than tryptophan, so eating more protein does not necessarily get more tryptophan into the brain.</p>
[[diagram:trp]]
<p>The ratio of tryptophan to LNAAs in blood plasma is the standard measure of how much tryptophan is available to the brain. NA2R® is designed to raise that ratio.</p>

<h2>What the studies found</h2>
<p>Bioseutica cites seven publications from 2008 to 2015. Each study compared NA2R® with a casein hydrolysate control drink.</p>
<table class="spec">
<thead><tr><th scope="col">Measure</th><th scope="col">Design</th><th scope="col">Result vs. control</th></tr></thead>
<tbody>
<tr><td>Trp:LNAA ratio</td><td>Single dose, measured at 90 minutes</td><td>+25% at 2 g, +48% at 4 g; the casein control lowered it by 9%</td></tr>
<tr><td>Fatigue</td><td>Middle-aged and older women, intensive cognitive test battery</td><td>Less fatigue during testing</td></tr>
<tr><td>Emotional processing</td><td>Reaction times to word cues</td><td>Faster responses to positive cues, slower to negative ones</td></tr>
<tr><td>Decision-making</td><td>0.5 g twice daily for 19 days (2015, Swiss and British researchers)</td><td>Faster reaction and decision times with no loss of accuracy; movement speed was not significantly different</td></tr>
<tr><td>Sustained attention</td><td>Respond-on-cue task</td><td>Performance held up better over time (one-tailed p&lt;0.05)</td></tr>
</tbody>
</table>

<h2>Who formulates with it</h2>
<p>Bioseutica developed NA2R® with women and athletes in mind and also targets gamers, programmers and people working under stress. It fits products in mood and stress, focus and cognitive performance, and evening relaxation.</p>

<h2>Claims</h2>
<p>The study results describe what was measured. They are not approved health claims. The claims a finished product can make depend on its market and category, such as US structure/function claims or EU health claims. Bioseutica's regulatory team can advise on wording for your market.</p>
""",
"faqs": [
  ("Is NA2R® a lysozyme product?", "No. NA2R® is a hydrolysate of egg-white protein, selected for its amino acid profile. It is separate from Bioseutica's lysozyme range."),
  ("What is NA2R®'s regulatory status in the US?", "It was notified to the FDA as a New Dietary Ingredient, and the FDA responded with no questions."),
  ("Can athletes use NA2R®?", "NA2R® is listed as non-doping by the Netherlands' NZVT program and is not on the WADA prohibited list."),
  ("What dose was used in the studies?", "Single doses of 2 g or 4 g, and 0.5 g twice daily for 19 days. The dose in a finished product is set by the formulator with Bioseutica's guidance."),
  ("Is NA2R® an allergen?", "It is derived from egg and should be treated as a potential allergen on labels."),
],
"apps": ["supplements-nootropics"],
"related": ["lysoguard-immune", "ovotransferrin", "trypsin-vi"],
},

{
"slug": "avidin",
"name": "Avidin",
"family": "egg-proteins",
"fraction": "avidin",
"product_line": "egg_proteins",
"official": OFF + "avidin",
"title": "Avidin from egg white: biotin-binding protein for assays and purification",
"description": "High-purity egg-white avidin (CAS 1405-69-2): a tetramer that binds four biotins at Kd ≈ 10⁻¹⁵ M. For ELISA, IHC, ISH, affinity purification and research use.",
"tagline": "The egg-white protein that binds biotin with one of the strongest non-covalent bonds in biology.",
"lede": "Avidin is a strongly basic glycoprotein made of four identical subunits of 128 amino acids each. Each subunit binds one biotin molecule (vitamin B7) with a dissociation constant around 10⁻¹⁵ M. Bioseutica supplies high-purity avidin for research and diagnostic workflows.",
"facts": [
  ("CAS", "1405-69-2"),
  ("EC", "215-783-6"),
  ("Structure", "Tetramer, 4 × 128 amino acids, glycosylated"),
  ("Binding", "4 biotin per molecule; Kd ≈ 10⁻¹⁵ M"),
  ("Stability", "Resists proteolysis, temperature extremes and a wide pH range"),
  ("Use", "Research use only; a component of diagnostic workflows, not an in-vitro diagnostic device itself"),
  ("QC", "Analytical results available before shipment"),
],
"body": """
<h2>Why biotin binding matters</h2>
<p>Biotin is small enough to attach to antibodies, nucleic acids, proteins or surfaces without changing how they behave. Avidin then grabs those biotin tags almost irreversibly. Bioseutica cites an affinity 10,000 to 10,000,000 times stronger than typical antibody–antigen binding. In nature, avidin protects the egg by locking up biotin so microbes can't use it.</p>

<h2>Applications</h2>
<ul>
<li><b>Signal amplification:</b> ELISA, CLIA, western blotting, protein and DNA microarrays</li>
<li><b>Secondary detection:</b> flow cytometry, immunohistochemistry, immunofluorescence</li>
<li><b>Probe detection:</b> FISH, in situ hybridization, spatial transcriptomics</li>
<li><b>Neuroanatomical tracing:</b> visualizing biocytin-filled neurons</li>
<li><b>Capture:</b> affinity purification, pull-downs and co-immunoprecipitation of biotinylated targets</li>
<li><b>Immobilization:</b> on beads, columns, plates and other surfaces</li>
</ul>

<h2>Advanced research uses</h2>
<p>Functionalizing nanoparticles and liposomes, nucleic acid and protein delivery studies, biotin-depleted cell culture models (2D, 3D, spheroids and organoids), immunometabolism co-culture models and preclinical pretargeting for oncology imaging.</p>

<h2>Avidin or AFFIAVIDIN?</h2>
<p><a href="/products/affiavidin/">AFFIAVIDIN</a> is a chemically modified avidin supplied as a ready-to-use liquid with improved stability and biotin affinity. Choose native avidin when you need the reference protein or plan to modify it yourself.</p>
""",
"faqs": [
  ("What is the difference between avidin and streptavidin?", "Avidin comes from egg white. It is glycosylated and strongly basic, which can raise non-specific binding in some assays. Streptavidin comes from the bacterium Streptomyces avidinii, is not glycosylated and has a near-neutral charge. Both bind biotin extremely tightly. Avidin is valued for its stability, abundance and cost."),
  ("How many biotin molecules does avidin bind?", "Four, one per subunit."),
  ("Can avidin be used in clinical diagnostics?", "Bioseutica supplies avidin for research use. It is a component of diagnostic workflows, but the final assay must be validated and registered by its manufacturer."),
],
"apps": ["diagnostics-research"],
"related": ["affiavidin", "ovalbumin", "ovomucoid"],
},

{
"slug": "affiavidin",
"name": "AFFIAVIDIN",
"family": "egg-proteins",
"fraction": "avidin",
"product_line": "egg_proteins",
"official": OFF + "affiavidin",
"title": "AFFIAVIDIN: ready-to-use modified avidin with enhanced biotin affinity",
"description": "AFFIAVIDIN is a chemically modified avidin supplied as a stable ready-to-use liquid, for protein purification, IHC, ISH, ELISA capture and delivery research.",
"tagline": "Chemically modified avidin, supplied as a stable liquid that is ready to use.",
"lede": "AFFIAVIDIN is an avidin derivative from Neova Technologies, part of the Bioseutica group. A chemical modification improves its stability and biotin-binding affinity, and it is supplied as an ultra-high-purity liquid.",
"facts": [
  ("Base protein", "Egg-white avidin"),
  ("Form", "Ready-to-use liquid"),
  ("Sold by", "Millilitre"),
  ("Manufacturer", "Neova Technologies Inc. (Bioseutica group)"),
  ("Use", "Research and B2B"),
],
"body": """
<h2>Applications</h2>
<ul>
<li><b>Protein purification:</b> capturing proteins carrying a biotin tag</li>
<li><b>Immunohistochemistry and in situ hybridization:</b> detecting and locating biotinylated antibodies or probes</li>
<li><b>ELISA and diagnostic assays:</b> capturing biotinylated detection antibodies on coated plates for colorimetric or fluorescent readout</li>
<li><b>Gene delivery research:</b> binding biotinylated DNA or RNA to help cells take it up</li>
<li><b>Drug delivery research:</b> targeting biotinylated drugs or carriers to cells and tissues with high biotin levels</li>
</ul>

<h2>Why a liquid format</h2>
<p>A stable liquid skips the reconstitution step and the variability that comes with it. Bioseutica can provide analytical results for each lot before shipment.</p>
""",
"faqs": [
  ("How does AFFIAVIDIN differ from avidin?", "It is chemically modified for better stability and biotin affinity, and it is supplied as a ready-to-use liquid rather than as the native protein."),
],
"apps": ["diagnostics-research"],
"related": ["avidin", "ovomucoid"],
},

{
"slug": "ovotransferrin",
"name": "Ovotransferrin",
"family": "egg-proteins",
"fraction": "ovotransferrin",
"product_line": "egg_proteins",
"official": OFF + "ovotransferrin",
"title": "Ovotransferrin (conalbumin): the egg-white alternative to lactoferrin",
"description": "Ovotransferrin is an iron-binding egg-white protein with more than 50% homology to lactoferrin, used as a lower-cost lactoferrin alternative, a natural antimicrobial and an emulsifier.",
"tagline": "An iron-binding egg-white protein that does much of what lactoferrin does, at a lower cost.",
"lede": "Ovotransferrin, also called conalbumin, is an iron-binding glycoprotein of the transferrin family and makes up about 13% of egg-white protein. It shares more than 50% homology with bovine and human lactoferrin. Bioseutica says it is the world's largest ovotransferrin manufacturer, with customers using the product since the 1970s.",
"facts": [
  ("Also called", "Conalbumin"),
  ("CAS", "1391-06-6"),
  ("EC", "215-727-0"),
  ("Family", "Transferrin; more than 50% homology with bovine and human lactoferrin"),
  ("Charge", "Cationic"),
  ("Binds", "Iron (Fe³⁺)"),
  ("Forms", "Apo (not iron-saturated); fully iron-saturated holo form (OVOTRANSFERRIN 100)"),
  ("Process", "Solvent-free extraction and purification"),
],
"body": """
<h2>Functions</h2>
<ul>
<li>Bacteriostatic and bactericidal against Gram-positive and Gram-negative bacteria, plus antifungal and antiviral activity</li>
<li>Iron binding with an affinity comparable to lactoferrin</li>
<li>Antioxidant, immunomodulatory and anti-inflammatory activity</li>
<li>Natural emulsifying properties</li>
</ul>

<h2>Where it is used</h2>
<ul>
<li><b>As a lactoferrin alternative:</b> dietary supplements, pet food, lotions, face wash, mouthwash, toothpaste and chewing gum.</li>
<li><b>Functional foods:</b> antimicrobial edible films that extend fresh-meat shelf life, and as a surfactant-free emulsifier that stops fat and water separating in UHT milk, mayonnaise, ice cream, margarine and batters.</li>
<li><b>Animal production:</b> sprayed as an aerosol in turkey houses to reduce respiratory disease and mortality.</li>
<li><b>Research:</b> bone health, drug carriers, cancer-cell studies in vitro, cardiovascular health and iron-deficiency anaemia.</li>
</ul>
<p>For a full side-by-side comparison, see <a href="/guides/ovotransferrin-vs-lactoferrin/">Ovotransferrin vs. lactoferrin</a>.</p>
""",
"faqs": [
  ("Is ovotransferrin the same as conalbumin?", "Yes. They are two names for the same egg-white protein."),
  ("Can ovotransferrin replace lactoferrin?", "In many applications, yes. The two proteins are structurally and functionally similar, ovotransferrin costs less, and it behaves differently under heat and pH. See the comparison guide for details."),
  ("Does Bioseutica supply iron-saturated ovotransferrin?", "Yes. OVOTRANSFERRIN 100 is the fully iron-saturated holo form, supplied for research."),
],
"apps": ["food-preservation", "supplements-nootropics", "personal-care", "diagnostics-research", "animal-nutrition"],
"related": ["lysozyme", "lysoguard-acnegel", "ovalbumin"],
},

{
"slug": "ovalbumin",
"name": "Ovalbumin",
"family": "egg-proteins",
"fraction": "ovalbumin",
"product_line": "egg_proteins",
"official": OFF + "ovalbumin",
"title": "Ovalbumin 90: crystalline egg albumin (≥90%) for immunology and lab use",
"description": "OVALBUMIN 90 is lyophilised crystalline egg albumin at ≥90% purity (CAS 9006-59-1), the standard model antigen for allergy research and a lab reference protein.",
"tagline": "The most abundant egg-white protein, supplied crystalline at 90% purity or higher.",
"lede": "Ovalbumin is a 43 kDa glycoprotein of 385 amino acids and makes up about 54% of egg-white protein. Bioseutica supplies it as OVALBUMIN 90, a freeze-dried crystalline powder with purity of at least 90%. Bioseutica notes that crystalline ovalbumin is commonly specified at 80% or higher.",
"facts": [
  ("Grade", "OVALBUMIN 90 (≥90% purity)"),
  ("CAS", "9006-59-1"),
  ("EC", "232-692-7"),
  ("Molecular weight", "43 kDa"),
  ("Length", "385 amino acids"),
  ("Form", "Lyophilised crystalline powder"),
],
"body": """
<h2>Immunology research</h2>
<p>Ovalbumin is the default experimental antigen for IgE-mediated food allergy models. It is also used in animal asthma models of airway hyperresponsiveness and in experimental atopic dermatitis. It was one of the first antigen genes used to make transgenic mice, and its B-cell and T-cell epitopes are well mapped.</p>

<h2>Laboratory uses</h2>
<ul>
<li>Molecular weight marker for SDS-PAGE</li>
<li>Reference standard for Bradford and BCA protein assays</li>
<li>Blocking agent for western blot, IHC, ICC and ELISA</li>
<li>Stabilizer for restriction enzyme digests</li>
<li>Structural reference for SERPIN-family protease inhibitor studies</li>
<li>Alternative to bovine serum albumin and human albumin</li>
</ul>

<h2>Pharmaceutical and other uses</h2>
<p>Model antigen in experimental vaccine delivery, immunogen conjugates and drug processing. Outside the lab, it has been studied as a formaldehyde-free wood adhesive for plywood and glulam.</p>
""",
"faqs": [
  ("What purity is Bioseutica's ovalbumin?", "OVALBUMIN 90 is specified at 90% purity or higher."),
  ("Can ovalbumin replace BSA?", "In many blocking and stabilizing uses, yes. It is a common alternative to bovine serum albumin and human albumin."),
],
"apps": ["diagnostics-research", "pharmaceuticals"],
"related": ["ovomucoid", "avidin", "ovotransferrin"],
},

{
"slug": "ovomucoid",
"name": "Ovomucoid",
"family": "egg-proteins",
"fraction": "ovomucoid",
"product_line": "egg_proteins",
"official": OFF + "ovomucoid",
"title": "Ovomucoid trypsin inhibitor from egg white for cell culture and assays",
"description": "Egg-white ovomucoid (CAS 9035-81-8) inhibits trypsin 1:1 without touching chymotrypsin. A serum-free way to stop trypsin in cell harvesting, and the reference egg allergen Gal d 1.",
"tagline": "A heat- and acid-stable egg-white trypsin inhibitor, used to stop trypsin without serum.",
"lede": "Ovomucoid is a highly glycosylated protein of about 186 amino acids and makes up about 11% of egg-white protein. It binds trypsin one-to-one and blocks it completely, while leaving chymotrypsin untouched. It holds up to heat, acid and other proteases.",
"facts": [
  ("CAS", "9035-81-8"),
  ("EC", "232-906-9"),
  ("Structure", "About 186 amino acids, three domains of the Kazal (pancreatic secretory trypsin inhibitor) type, highly glycosylated"),
  ("Inhibition", "Trypsin, 1:1; no effect on chymotrypsin"),
  ("Stability", "Heat-stable, acid-stable, protease-resistant"),
  ("Documentation", "Analytical documentation and custom specifications on request"),
],
"body": """
<h2>Stopping trypsin without serum</h2>
<p>Cell-culture labs traditionally stop trypsin by adding fetal bovine or calf serum. Ovomucoid does the same job without serum, so it fits serum-free and animal-component-free workflows. Bioseutica describes it as an ethical alternative to FBS/FCS, with no harm to animals in production. It works well alongside Bioseutica's <a href="/products/trypsin/">trypsin grades</a> and <a href="/products/aquatryp/">AQUATRYP™</a>.</p>

<h2>Applications</h2>
<ul>
<li><b>Cell culture:</b> stopping trypsin after cell harvesting and tissue dissociation, and through repeated dissociation cycles in organoid and 3D culture</li>
<li><b>Antigen retrieval:</b> stopping papain or trypsin in enzymatic protocols</li>
<li><b>Protein purification:</b> protecting proteins from degradation, or as an immobilized affinity ligand for trypsin</li>
<li><b>Food processing:</b> preventing over-hydrolysis in trypsin-based processes</li>
<li><b>Allergy diagnostics:</b> ovomucoid is Gal d 1, the major egg allergen used in component-resolved diagnostics</li>
<li><b>Chiral chromatography:</b> ovomucoid-based stationary phases for separating enantiomers by HPLC</li>
<li><b>Immunoassays:</b> ELISA, western blot, SDS-PAGE</li>
</ul>

<h2>Research directions</h2>
<p>Bioseutica cites early research on inhibiting <i>Streptococcus mutans</i> biofilm at 0.25–1 mg/mL, protecting insulin from trypsin in oral delivery, and peptide fragments with antioxidant, iron-chelating and ACE-inhibitory activity.</p>
""",
"faqs": [
  ("Does ovomucoid inhibit chymotrypsin?", "No. It inhibits trypsin completely, one to one, and has no effect on chymotrypsin."),
  ("Can ovomucoid replace FBS for stopping trypsin?", "Yes. It is used as a serum-free trypsin inhibitor after cell harvesting and dissociation."),
  ("Why is ovomucoid important in allergy testing?", "It is Gal d 1, the main egg allergen. Because it is heat-stable, it is used in component-resolved diagnostics to tell apart patients who react to cooked egg from those who react only to raw egg."),
],
"apps": ["cell-culture", "diagnostics-research"],
"related": ["trypsin", "aquatryp", "ovalbumin"],
},
]
