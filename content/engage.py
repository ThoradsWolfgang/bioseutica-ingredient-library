"""Copy for the interactive pieces on the home page."""

# Shown in the egg chart's detail card when a protein is selected.
EGG_ROLES = {
    "ovalbumin": "The egg's amino acid store. In the lab it is the standard model antigen for allergy research, and a protein standard.",
    "ovotransferrin": "Locks away iron so bacteria can't grow. A close relative of milk's lactoferrin, at a lower cost.",
    "ovomucoid": "Blocks the digestive enzyme trypsin, and survives heat and acid. Labs use it to stop trypsin without serum.",
    "lysozyme": "Cuts open bacterial cell walls. Used in cheese, wine, beer, animal feed and medicines.",
    "avidin": "Binds biotin with one of the strongest non-covalent bonds in nature, which makes it the basis of many lab assays.",
    "other": "Ovomucin, which gives thick egg white its gel, plus ovoglobulins and dozens of minor proteins.",
}

# "What are you working on?" finder: (id, the problem in the buyer's words, product slug, why).
PROBLEMS = [
    ("beer", "My unpasteurized beer turns sour or hazy", "lysobier",
     "Lactic acid bacteria such as Pediococcus are the usual cause. Lysozyme breaks down their cell walls and leaves brewing yeast alone, so beer stays stable without pasteurization."),
    ("cheese", "Cheese wheels crack or swell during ripening", "lysolac",
     "That's late blowing, caused by Clostridium tyrobutyricum. Lysozyme added to the milk binds to casein, stays in the curd, and stops it, at 25–35 mg per litre."),
    ("wine", "I want to use less SO₂ in my wine", "lysovin",
     "Lysozyme controls the lactic acid bacteria that SO₂ is often added to stop, which lets you manage malolactic fermentation and add less sulfite, or add it later."),
    ("feed", "We're taking antibiotics out of poultry feed", "entegard",
     "Lysozyme feed additives support gut flora and the intestinal barrier in animals raised without antibiotics. They are given in feed or drinking water."),
    ("mood", "I need a nootropic with human study data", "na2r",
     "An egg-white hydrolysate that raises the blood ratio of tryptophan to its competitors. Studies found less fatigue and faster decisions compared with a control drink."),
    ("lactoferrin", "Lactoferrin is too expensive for my formula", "ovotransferrin",
     "Ovotransferrin is egg white's iron-binding protein. It shares more than 50% homology with lactoferrin and does much of the same work at a lower cost."),
    ("serum", "I need to stop trypsin without using serum", "ovomucoid",
     "Ovomucoid, from egg white, inhibits trypsin one-to-one and leaves chymotrypsin untouched. It fits serum-free and animal-component-free workflows."),
    ("cells", "My primary cells don't survive detachment", "aquatryp",
     "A cold-water trypsin that detaches cells at room temperature, with low endotoxin and a formula designed to limit damage to cell-surface proteins."),
    ("mayo", "My mayonnaise breaks when I heat it", "phospholipase-a2",
     "Phospholipase A2 turns egg-yolk lecithin into lysolecithin, a stronger emulsifier. Treated yolk stays stable at 70–80 °C, so the product can be pasteurized."),
    ("assay", "My assay needs a stronger biotin capture", "avidin",
     "Avidin binds four biotins per molecule at a dissociation constant around 10⁻¹⁵ M, for signal amplification, capture and purification."),
]
