CBC_RANGES = [
    {"Parameter": "Hemoglobin (male)", "Illustrative adult reference interval": "13.5–17.5 g/dL"},
    {"Parameter": "Hemoglobin (female)", "Illustrative adult reference interval": "12.0–15.5 g/dL"},
    {"Parameter": "RBC count (male)", "Illustrative adult reference interval": "4.5–5.9 ×10⁶/µL"},
    {"Parameter": "RBC count (female)", "Illustrative adult reference interval": "4.1–5.1 ×10⁶/µL"},
    {"Parameter": "WBC count", "Illustrative adult reference interval": "4.0–11.0 ×10⁹/L"},
    {"Parameter": "Platelet count", "Illustrative adult reference interval": "150–400 ×10⁹/L"},
    {"Parameter": "Hematocrit (male)", "Illustrative adult reference interval": "41–53 %"},
    {"Parameter": "Hematocrit (female)", "Illustrative adult reference interval": "36–46 %"},
    {"Parameter": "MCV", "Illustrative adult reference interval": "80–100 fL"},
    {"Parameter": "MCH", "Illustrative adult reference interval": "27–33 pg"},
    {"Parameter": "MCHC", "Illustrative adult reference interval": "32–36 g/dL"},
]

SMEAR_FINDINGS = [
    {"category": "Red blood cells", "finding": "Microcytes",
     "description": "Red cells smaller than the expected size; often reflected by a low MCV.",
     "associations": "Iron deficiency and some thalassemia syndromes, among other causes."},
    {"category": "Red blood cells", "finding": "Macrocytes",
     "description": "Red cells larger than the expected size; often reflected by a high MCV.",
     "associations": "Vitamin B12 or folate deficiency, liver disease, alcohol use and other causes."},
    {"category": "Red blood cells", "finding": "Target cells",
     "description": "Cells with a central area of hemoglobin surrounded by a ring of pallor.",
     "associations": "Thalassemia, liver disease and hemoglobin disorders."},
    {"category": "Red blood cells", "finding": "Spherocytes",
     "description": "Round, dense red cells with reduced or absent central pallor.",
     "associations": "Hereditary spherocytosis and immune-mediated hemolysis."},
    {"category": "Red blood cells", "finding": "Schistocytes",
     "description": "Fragmented red cells with irregular shapes.",
     "associations": "Microangiopathic processes and mechanical red cell injury; urgent clinical correlation may be needed."},
    {"category": "White blood cells", "finding": "Neutrophilia",
     "description": "Increased absolute neutrophil count.",
     "associations": "Commonly infection, inflammation, stress or medication effects."},
    {"category": "White blood cells", "finding": "Eosinophilia",
     "description": "Increased absolute eosinophil count.",
     "associations": "Allergic conditions, parasitic infection and selected drug or inflammatory reactions."},
    {"category": "White blood cells", "finding": "Hypersegmented neutrophils",
     "description": "Neutrophils with an increased number of nuclear lobes.",
     "associations": "Megaloblastic hematopoiesis, including vitamin B12 or folate deficiency."},
    {"category": "Platelets", "finding": "Thrombocytopenia",
     "description": "Reduced platelet count; assess smear for clumping and platelet size.",
     "associations": "Many possible causes including reduced production, increased destruction or sequestration."},
    {"category": "Platelets", "finding": "Giant platelets",
     "description": "Platelets substantially larger than typical platelets.",
     "associations": "Can occur in increased platelet turnover and inherited platelet disorders."},
]

NOTES = {
    "Hematopoiesis": """
### Hematopoiesis
Hematopoiesis is the process of formation, development and maturation of blood cells.
In adults, it occurs mainly in the bone marrow of the axial skeleton.

**Major cell lineages**
- Erythropoiesis: production of red blood cells; regulated mainly by erythropoietin.
- Granulopoiesis: production of neutrophils, eosinophils and basophils.
- Monopoiesis: production of monocytes.
- Lymphopoiesis: production of B cells, T cells and natural killer cells.
- Thrombopoiesis: production of platelets from megakaryocytes; regulated by thrombopoietin.
""",
    "Complete Blood Count (CBC)": """
### Complete Blood Count (CBC)
CBC measures major cellular components of blood.

**Main parameters**
- Hemoglobin (Hb): concentration of the oxygen-carrying protein.
- RBC count: number of red blood cells per unit volume.
- Hematocrit (Hct/PCV): proportion of blood volume occupied by red cells.
- MCV: average red cell volume.
- MCH: average amount of hemoglobin per red cell.
- MCHC: average hemoglobin concentration in packed red cells.
- Total WBC count and differential: white cell quantity and distribution.
- Platelet count: number of circulating platelets.

CBC findings should be assessed together with the blood film, patient context and laboratory reference intervals.
""",
    "Hemoglobin": """
### Hemoglobin
Hemoglobin is an iron-containing protein in red blood cells that transports oxygen and contributes to carbon dioxide transport and acid-base buffering.

**Structure:** adult hemoglobin A (HbA) consists of two alpha and two beta globin chains (α₂β₂), each associated with a heme group.

**Clinical relevance:** reduced hemoglobin is called anemia. Increased hemoglobin may occur with reduced plasma volume or increased red cell mass. Results require clinical correlation.
""",
    "ESR": """
### Erythrocyte Sedimentation Rate (ESR)
ESR measures the distance red cells settle in a vertical tube over one hour, usually reported in mm/hour.

**Principle:** increased plasma proteins such as fibrinogen promote rouleaux formation, which generally increases sedimentation.

**Uses and limitations:** ESR is a nonspecific marker that may support assessment of inflammation. It is affected by age, pregnancy, anemia, red cell shape and technical factors; it cannot identify a specific disease.
""",
    "Blood smear preparation": """
### Peripheral Blood Smear Preparation
1. Mix the anticoagulated EDTA blood sample gently.
2. Place a small drop near one end of a clean, grease-free slide.
3. Hold a spreader slide at approximately 30–45°.
4. Draw the spreader back to contact the drop, allow blood to spread along the edge, then push smoothly forward.
5. Air-dry the smear.
6. Stain using a validated Romanowsky stain procedure, such as Wright or Leishman stain.
7. Examine the monolayer area under oil immersion.

**Good smear features:** tongue-shaped film, gradual feathered edge, and a monolayer where red cells are just touching or slightly separated.
"""
}

QUESTIONS = [
    {"question": "Which parameter represents the average volume of a red blood cell?",
     "options": ["MCH", "MCV", "MCHC", "RDW"], "answer": "MCV",
     "explanation": "MCV is the mean corpuscular volume."},
    {"question": "Which cell gives rise to circulating platelets?",
     "options": ["Myeloblast", "Lymphoblast", "Megakaryocyte", "Monocyte"], "answer": "Megakaryocyte",
     "explanation": "Platelets are cytoplasmic fragments released from megakaryocytes."},
    {"question": "Which stain is commonly used for routine peripheral blood films?",
     "options": ["Ziehl–Neelsen", "Leishman", "Gram", "Albert"], "answer": "Leishman",
     "explanation": "Leishman is a Romanowsky-type stain used for blood films."},
    {"question": "A low MCV indicates which red cell size pattern?",
     "options": ["Microcytosis", "Macrocytosis", "Normocytosis", "Polychromasia"], "answer": "Microcytosis",
     "explanation": "A low MCV indicates smaller-than-average red cells."},
    {"question": "Which hormone mainly stimulates red blood cell production?",
     "options": ["Thrombopoietin", "Erythropoietin", "Insulin", "Thyroxine"], "answer": "Erythropoietin",
     "explanation": "Erythropoietin, produced mainly by the kidneys, stimulates erythropoiesis."},
    {"question": "Which white cell is commonly associated with parasitic infections and allergic responses?",
     "options": ["Neutrophil", "Eosinophil", "Basophil", "Monocyte"], "answer": "Eosinophil",
     "explanation": "Eosinophils are associated with many allergic and parasitic conditions."},
    {"question": "What is the usual anticoagulant for a routine CBC sample?",
     "options": ["Sodium citrate", "EDTA", "Heparin", "Sodium fluoride"], "answer": "EDTA",
     "explanation": "EDTA is the standard anticoagulant for routine CBC testing."},
    {"question": "Which instrument principle is commonly used by automated hematology analyzers to count cells?",
     "options": ["Electrical impedance", "Flame photometry", "ELISA", "Electrophoresis"], "answer": "Electrical impedance",
     "explanation": "Electrical impedance is a common cell-counting method; optical methods are also used."},
    {"question": "What does MCHC describe?",
     "options": ["Average red cell volume", "Average Hb amount per cell", "Average Hb concentration in red cells", "Platelet size"],
     "answer": "Average Hb concentration in red cells",
     "explanation": "MCHC is the mean corpuscular hemoglobin concentration."},
    {"question": "Which finding describes red cell fragments?",
     "options": ["Target cells", "Schistocytes", "Spherocytes", "Stomatocytes"], "answer": "Schistocytes",
     "explanation": "Schistocytes are fragmented red blood cells."},
]
