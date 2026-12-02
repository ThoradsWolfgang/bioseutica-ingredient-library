"""Science pages added in the Egg White Science redesign. [[diagram:NAME]] tokens are
replaced with SVG illustrations at build time."""

SCIENCE_EXTRA = [
{
"slug": "history-of-lysozyme",
"name": "A short history of lysozyme",
"icon": "history",
"title": "The history of lysozyme, from Fleming's cold to E1105",
"description": "How lysozyme went from a drop of Alexander Fleming's nasal mucus in 1921 to the first enzyme structure ever solved, and then into cheese, wine, beer and medicine.",
"lede": "Lysozyme was found six years before penicillin, by the same man, after he had a cold. It went on to become one of the most studied proteins in biology.",
"body": """
<h2>A runny nose and a dissolving culture</h2>
<p>In late 1921, Alexander Fleming had a cold. Working at St Mary's Hospital in London, he added a drop of his own nasal mucus to a plate of bacteria and later saw that the colonies around it had dissolved. He found the same activity in tears, saliva and, most strongly, in egg white. He called the substance <i>lysozyme</i>, from <i>lysis</i> (dissolving) and <i>enzyme</i>, and published the finding in 1922. Six years later he discovered penicillin.</p>
<p>Fleming wasn't the first to notice that egg white could kill bacteria. P. Laschtschenko reported it in 1909. But Fleming identified it as an enzyme, named it, and showed how widespread it was in the body.</p>

<h2>The first enzyme we could see</h2>
<p>Lysozyme was small, stable and easy to purify from egg white, so it became a favourite subject for chemists. Edward Abraham and Robert Robinson crystallized it in 1937, and its full sequence of 129 amino acids was worked out in the early 1960s.</p>
<p>In 1965, David Phillips's group at the Royal Institution in London solved its three-dimensional structure by X-ray crystallography. It was the second protein structure ever determined, and the first enzyme. The model was finished in time to be the centrepiece of Sir Lawrence Bragg's 75th birthday party that March. Two years later the team explained how the enzyme actually works: it holds a bacterial sugar chain in a groove and strains it until the bond breaks. This was the first time a mechanism had been explained from an enzyme's structure. Later experiments in 2001 refined the details, showing the reaction passes through a short-lived bond between the enzyme and the sugar.</p>

<h2>From the lab to the cheese vat</h2>
<p>Bioseutica's history begins in 1947 with the founding companies behind it, including SPA (Società Prodotti Antibiotici), which worked with Fleming on large-scale penicillin and lysozyme production. In 1974, SPA opened the first industrial-scale lysozyme plant, at Nunspeet in the Netherlands. Cheesemakers had found that lysozyme stopped late blowing in hard cheese, and food and pharmaceutical uses followed.</p>

<h2>Timeline</h2>
<ol class="timeline">
<li><b>1909</b>Laschtschenko reports that hen egg white kills bacteria.</li>
<li><b>1921–22</b>Fleming discovers lysozyme in nasal mucus, tears and egg white, and names it.</li>
<li><b>1928</b>Fleming discovers penicillin.</li>
<li><b>1937</b>Abraham and Robinson crystallize lysozyme.</li>
<li><b>1947</b>The companies that will become Bioseutica are founded.</li>
<li><b>1963</b>Lysozyme's amino acid sequence is published.</li>
<li><b>1965</b>Phillips's group solves the structure: the first enzyme seen in 3D.</li>
<li><b>1967</b>The catalytic mechanism is explained from the structure.</li>
<li><b>1974</b>The first industrial-scale lysozyme plant opens in Nunspeet.</li>
<li><b>1995</b>Lysozyme is approved for winemaking after testing by Italian and French authorities.</li>
<li><b>1998</b>Lysozyme's GRAS status is affirmed in the United States.</li>
<li><b>2008</b>The US TTB authorizes lysozyme in beer.</li>
<li><b>2012</b>The EU permits lysozyme in beer that is not pasteurized or sterile-filtered.</li>
</ol>

<h2>Why it still matters</h2>
<p>Lysozyme remains a standard model protein for crystallography and protein folding. In industry, it lets food and drink makers control spoilage bacteria with a natural enzyme instead of heat or chemical preservatives. See <a href="/science/what-is-lysozyme/">how lysozyme works</a> for the chemistry.</p>
""",
"faqs": [
  ("Who discovered lysozyme?", "Alexander Fleming, in 1921–22. The antibacterial effect of egg white had been reported earlier, in 1909, by P. Laschtschenko."),
  ("Why is lysozyme famous in structural biology?", "In 1965 it became the first enzyme whose three-dimensional structure was solved by X-ray crystallography, and the structure was then used to explain how an enzyme works."),
  ("When did lysozyme start being made industrially?", "The first industrial-scale lysozyme plant opened at Nunspeet, the Netherlands, in 1974."),
],
"products": ["lysozyme", "lysolac", "lysovin", "lysobier"],
},
{
"slug": "egg-white-proteins",
"name": "What's in an egg white",
"icon": "egg",
"title": "Egg white proteins: ovalbumin, ovotransferrin, lysozyme and more",
"description": "Egg white is about 10% protein, made up of a few dozen proteins with distinct jobs. Here is what each major one does, and how industry uses it.",
"lede": "An egg white is mostly water. The tenth that is protein is a toolkit: food for the embryo, plus proteins that lock away iron and biotin, block enzymes and break open bacteria.",
"body": """
<p>Hen egg white is roughly 88% water and 10% protein. That protein is mainly a handful of molecules, each doing a different job in protecting and feeding the developing chick. Separated and purified, each one becomes a useful ingredient.</p>
[[diagram:composition]]
<h2>Ovalbumin, about 54%</h2>
<p>The main egg-white protein is a 43 kDa glycoprotein that mostly serves as an amino acid store. It belongs to the serpin family of proteins but doesn't inhibit proteases. Its abundance and well-mapped immunology make it the standard model antigen in allergy research, and labs use it as a protein standard and blocking agent. <a href="/products/ovalbumin/">More on ovalbumin</a>.</p>
<h2>Ovotransferrin, about 13%</h2>
<p>Ovotransferrin binds iron tightly, starving bacteria of a nutrient they need to grow. It is a close relative of milk's lactoferrin, with more than 50% sequence homology, and is used as a lower-cost alternative to it. <a href="/products/ovotransferrin/">More on ovotransferrin</a>.</p>
<h2>Ovomucoid, about 11%</h2>
<p>Ovomucoid blocks trypsin, a digestive enzyme. It survives heat and acid, which is why it is the egg allergen most likely to cause reactions to cooked egg. In the lab it stops trypsin in serum-free cell culture. <a href="/products/ovomucoid/">More on ovomucoid</a>.</p>
<h2>Lysozyme, about 3.5%</h2>
<p>Lysozyme breaks down bacterial cell walls. It is the most valuable egg-white protein commercially, used in cheese, wine, beer, animal feed and medicines. <a href="/products/lysozyme/">More on lysozyme</a>.</p>
<h2>Avidin, about 0.05%</h2>
<p>Present only in traces, avidin binds biotin (vitamin B7) with one of the strongest non-covalent bonds in nature. That bond is the basis of countless lab assays. <a href="/products/avidin/">More on avidin</a>.</p>
<h2>The rest</h2>
<p>Ovomucin gives thick egg white its gel-like texture. Ovoglobulins and dozens of minor proteins make up the remainder.</p>
<h2>Egg white as a whole</h2>
<p>Egg-white protein can also be broken down into peptides with new properties. <a href="/products/egg-white-hydrolysate-nootropic/">NA2R®</a> is one: a hydrolysate whose amino acid profile helps tryptophan reach the brain.</p>
""",
"faqs": [
  ("What is the main protein in egg white?", "Ovalbumin, at about 54% of egg-white protein."),
  ("Which egg-white protein is antibacterial?", "Several are. Lysozyme breaks down bacterial cell walls, ovotransferrin withholds iron, and avidin withholds biotin."),
  ("How much protein is in egg white?", "Roughly 10%. Most of the rest is water."),
],
"products": ["ovalbumin", "ovotransferrin", "ovomucoid", "lysozyme", "avidin", "na2r"],
},
]
