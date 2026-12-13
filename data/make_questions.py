import json, re, random
from pathlib import Path

CATEGORIES = [
 ('pharmacology','Pharmacology & Therapeutics','Mechanisms, drug classes and clinical uses','pill', '#4f6ff0'),
 ('pharmaceutics','Pharmaceutics','Dosage forms, calculations and manufacturing','flask', '#2bb89a'),
 ('chemistry','Pharmaceutical Chemistry','Chemical analysis and medicinal agents','atom', '#ac7bea'),
 ('pharmacognosy','Pharmacognosy','Natural drugs, plants and phytochemistry','leaf', '#e7a344'),
 ('hospital','Clinical & Hospital Pharmacy','Dispensing, safety and hospital systems','hospital', '#40a7b8'),
 ('community','Community Pharmacy','Counselling, prescriptions and patient care','users', '#e87d9c'),
 ('law','Pharmaceutical Jurisprudence','Nepal pharmacy legislation and regulation','shield', '#dc8b65'),
 ('public','Social & Public Health Pharmacy','Prevention, health education and PHC','heart', '#83ac65'),
]

items=[]
def add(s, question, options, answer, explanation, level='Core'):
    assert len(options)==4
    assert 0 <= answer < 4
    items.append(dict(id=f'Q{len(items)+1:03}', subject=s, question=question, options=options, answer=answer, explanation=explanation, level=level))

# Pharmacology (20)
add('pharmacology','Which route of administration usually provides 100% bioavailability?',['Oral','Intravenous','Rectal','Subcutaneous'],1,'A drug administered intravenously enters systemic circulation directly, so its bioavailability is 100%.')
add('pharmacology','What does the term pharmacokinetics describe?',['What the drug does to the body','What the body does to the drug','The legal status of the drug','The chemical purity of the drug'],1,'Pharmacokinetics covers absorption, distribution, metabolism and excretion (ADME).')
add('pharmacology','Which drug is a proton pump inhibitor?',['Famotidine','Omeprazole','Aluminium hydroxide','Domperidone'],1,'Omeprazole inhibits the gastric H+/K+-ATPase proton pump and decreases gastric acid secretion.')
add('pharmacology','Which medicine is a beta-2 adrenergic agonist used as a bronchodilator?',['Salbutamol','Propranolol','Atropine','Atenolol'],0,'Salbutamol stimulates beta-2 receptors in bronchial smooth muscle, producing bronchodilation.')
add('pharmacology','Which medicine is commonly classified as a nonsteroidal anti-inflammatory drug (NSAID)?',['Metformin','Ibuprofen','Cetirizine','Amoxicillin'],1,'Ibuprofen inhibits cyclooxygenase and has analgesic, antipyretic and anti-inflammatory effects.')
add('pharmacology','What is the primary mechanism of action of penicillins?',['Inhibit bacterial cell wall synthesis','Inhibit viral reverse transcriptase','Block folate absorption','Inhibit fungal ergosterol synthesis'],0,'Penicillins bind penicillin-binding proteins and interfere with bacterial cell wall cross-linking.')
add('pharmacology','Which drug is a first-generation H1 antihistamine commonly associated with sedation?',['Loratadine','Fexofenadine','Chlorpheniramine','Montelukast'],2,'Chlorpheniramine is a sedating first-generation H1 antihistamine.')
add('pharmacology','Which medicine belongs to the biguanide class?',['Glibenclamide','Metformin','Insulin glargine','Acarbose'],1,'Metformin is a biguanide used in type 2 diabetes mellitus.')
add('pharmacology','What is the main purpose of oral rehydration solution (ORS)?',['Stop all intestinal movement','Replace water and electrolytes','Treat bacterial infection directly','Prevent nausea immediately'],1,'ORS replaces fluids and electrolytes lost during diarrhoea and supports intestinal fluid absorption.')
add('pharmacology','Which medicine is an angiotensin-converting enzyme (ACE) inhibitor?',['Amlodipine','Enalapril','Atenolol','Furosemide'],1,'Enalapril inhibits ACE and lowers angiotensin II production.')
add('pharmacology','Which of these is a calcium-channel blocker?',['Amlodipine','Losartan','Enalapril','Hydrochlorothiazide'],0,'Amlodipine blocks L-type calcium channels, primarily relaxing vascular smooth muscle.')
add('pharmacology','Which drug is an opioid antagonist used to reverse opioid overdose?',['Naloxone','Morphine','Codeine','Tramadol'],0,'Naloxone competitively blocks opioid receptors and can reverse opioid-induced respiratory depression.')
add('pharmacology','Which antibiotic class includes azithromycin?',['Macrolides','Aminoglycosides','Tetracyclines','Cephalosporins'],0,'Azithromycin is a macrolide antibiotic.')
add('pharmacology','Which medicine is commonly used as an antiepileptic?',['Phenytoin','Omeprazole','Cetirizine','Metoclopramide'],0,'Phenytoin is an antiseizure medicine that predominantly blocks voltage-gated sodium channels.')
add('pharmacology','A drug half-life is the time required for its plasma concentration to:',['Double','Decrease by 25%','Decrease by 50%','Reach zero'],2,'Elimination half-life is the time taken for plasma concentration to fall by half during the elimination phase.')
add('pharmacology','Which drug is an antimuscarinic agent?',['Pilocarpine','Atropine','Neostigmine','Bethanechol'],1,'Atropine is a competitive antagonist at muscarinic acetylcholine receptors.')
add('pharmacology','Which medicine is classified as a loop diuretic?',['Spironolactone','Hydrochlorothiazide','Furosemide','Mannitol'],2,'Furosemide inhibits the Na+-K+-2Cl- cotransporter in the thick ascending limb of the loop of Henle.')
add('pharmacology','Which first-line antitubercular drug can cause orange-red body fluids?',['Rifampicin','Ethambutol','Isoniazid','Pyrazinamide'],0,'Rifampicin can discolor urine, tears and other body fluids orange-red.')
add('pharmacology','Which of the following is a selective serotonin reuptake inhibitor (SSRI)?',['Fluoxetine','Amitriptyline','Diazepam','Haloperidol'],0,'Fluoxetine is an SSRI used for several depressive and anxiety disorders.')
add('pharmacology','Which antibiotic acts mainly by inhibiting bacterial protein synthesis at the 30S ribosomal subunit?',['Amoxicillin','Doxycycline','Vancomycin','Ceftriaxone'],1,'Tetracyclines, including doxycycline, bind the 30S ribosomal subunit.')

# Pharmaceutics (17)
add('pharmaceutics','Which dosage form is a suspension?',['A clear single-phase solution','A dispersion of insoluble solid particles in liquid','A gas in a sealed ampoule','A solid compressed tablet'],1,'A suspension has finely divided insoluble solid particles distributed in a liquid vehicle.')
add('pharmaceutics','An emulsion consists of:',['Two miscible liquids','Two immiscible liquids with one dispersed in the other','Solid dissolved in gas','One pure liquid only'],1,'An emulsion contains droplets of one immiscible liquid dispersed in another, usually with an emulsifying agent.')
add('pharmaceutics','Which instrument is used to measure the pH of a solution accurately?',['Pycnometer','pH meter','Viscometer','Friabilator'],1,'A calibrated pH meter measures hydrogen ion activity using an electrode system.')
add('pharmaceutics','How many milligrams are in 0.25 grams?',['25 mg','250 mg','2,500 mg','0.25 mg'],1,'1 g = 1000 mg, so 0.25 g = 250 mg.')
add('pharmaceutics','A preparation contains 2 g of drug in 100 mL of solution. Its percentage strength is:',['0.2% w/v','2% w/v','20% w/v','0.02% w/v'],1,'Percent weight/volume means grams per 100 mL; 2 g/100 mL is 2% w/v.')
add('pharmaceutics','Which dosage form is usually intended for insertion into the rectum?',['Lozenge','Suppository','Pastille','Elixir'],1,'A suppository is a solid dosage form inserted into the rectum (or other body cavity, depending on its type).')
add('pharmaceutics','What is the principal purpose of a tablet disintegrant?',['Improve colour','Help the tablet break into smaller particles','Act as the active drug','Increase tablet sweetness'],1,'Disintegrants facilitate tablet breakup after administration, aiding drug release.')
add('pharmaceutics','What does FEFO mean in medicine stock management?',['First Expired, First Out','First Entered, Final Out','Fast Entry, Fast Out','First Examined, First Ordered'],0,'FEFO prioritizes products with the earliest expiry dates to minimize wastage.')
add('pharmaceutics','Which dosage form must generally be sterile?',['Oral syrup','Topical dusting powder','Intravenous injection','Chewable tablet'],2,'Parenteral injections must be sterile to avoid introducing microorganisms into the body.')
add('pharmaceutics','Which process is commonly used to reduce particle size?',['Comminution','Lyophilization','Decantation','Sublimation'],0,'Comminution is mechanical size reduction of solid materials.')
add('pharmaceutics','An ointment is generally classified as a:',['Gaseous dosage form','Semisolid dosage form','Parenteral solution','Dry powder aerosol'],1,'Ointments are semisolid preparations intended mainly for skin or mucosal application.')
add('pharmaceutics','A syrup typically contains a relatively high concentration of:',['Sucrose or another sweetener','Sodium chloride','Alcohol only','Talc'],0,'Traditional syrups are concentrated aqueous sugar solutions; sugar-free syrups use alternative sweeteners.')
add('pharmaceutics','Which method separates insoluble solids from a liquid using a porous medium?',['Filtration','Distillation','Sublimation','Evaporation'],0,'Filtration passes liquid through a filter that retains particles above the effective pore size.')
add('pharmaceutics','Which packaging is most suitable for protecting light-sensitive medicines?',['Transparent open beaker','Amber or light-resistant container','Unsealed paper bag','Clear open tray'],1,'Light-resistant packaging helps reduce photodegradation.')
add('pharmaceutics','A prescription requires 500 mg per dose. Tablets contain 250 mg each. How many tablets are required per dose?',['1','2','3','4'],1,'500 mg ÷ 250 mg/tablet = 2 tablets.')
add('pharmaceutics','What is the principal function of a preservative in a multi-dose aqueous preparation?',['Increase tablet hardness','Reduce microbial growth during use','Improve particle size only','Remove all pyrogens'],1,'Preservatives inhibit microbial growth; they do not replace sterile manufacturing requirements.')
add('pharmaceutics','What is the primary purpose of freeze-drying (lyophilization)?',['Add water to a formulation','Remove water by sublimation under reduced pressure','Increase tablet diameter','Mix immiscible liquids'],1,'Lyophilization removes frozen solvent by sublimation under vacuum, often improving stability.')

# Pharmaceutical chemistry (14)
add('chemistry','What is the pH of a neutral aqueous solution at 25°C?',['1','7','10','14'],1,'At 25°C, neutral pure water has pH approximately 7.')
add('chemistry','Which compound is commonly used as an antacid?',['Aluminium hydroxide','Sodium chloride','Hydrogen peroxide','Potassium permanganate'],0,'Aluminium hydroxide neutralizes stomach acid and is used in some antacid formulations.')
add('chemistry','Which substance is commonly used as an oxidizing antiseptic at appropriate concentrations?',['Hydrogen peroxide','Lactose','Starch','Magnesium stearate'],0,'Hydrogen peroxide is an oxidizing agent; antiseptic use depends on concentration and context.')
add('chemistry','What is molarity?',['Moles of solute per litre of solution','Grams of solution per gram of solvent','Moles per kilogram of solvent','Milligrams per tablet'],0,'Molarity is the number of moles of solute per litre of final solution.')
add('chemistry','Which indicator is commonly used in acid-base titrations?',['Phenolphthalein','Starch alone for all titrations','Methylene blue only','Barium sulphate'],0,'Phenolphthalein is a common acid-base indicator, changing colour over an alkaline pH range.')
add('chemistry','Sodium metabisulfite may be included in formulations primarily as an:',['Antioxidant','Analgesic','Sweetener','Abrasive'],0,'Sodium metabisulfite can act as an antioxidant/reducing agent in suitable preparations.')
add('chemistry','Which solution is typically used for replenishing electrolytes in dehydration?',['Oral rehydration solution','Pure ethanol','Concentrated hydrochloric acid','Barium sulphate suspension'],0,'ORS provides glucose and electrolytes for oral rehydration.')
add('chemistry','What does a buffer solution resist?',['Changes in pH after small additions of acid or base','All changes in temperature','Any microbial contamination','Changes in volume only'],0,'A buffer resists pH changes through a weak acid/base and conjugate pair.')
add('chemistry','The chemical formula of sodium chloride is:',['KCl','NaCl','NaHCO3','CaCl2'],1,'NaCl is sodium chloride.')
add('chemistry','Which titration method commonly uses EDTA?',['Complexometric titration','Non-aqueous oxidation alone','Gravimetric analysis','Gas chromatography'],0,'EDTA forms stable complexes with metal ions and is widely used in complexometric titrations.')
add('chemistry','Which of these is generally classified as an acid?',['Sodium hydroxide','Hydrochloric acid','Ammonia solution','Magnesium hydroxide'],1,'Hydrochloric acid dissociates in water to produce hydronium ions.')
add('chemistry','How many millilitres are in one litre?',['100','500','1000','10000'],2,'One litre equals 1000 millilitres.')
add('chemistry','Which of these is an electrolyte commonly present in extracellular fluid?',['Sodium ion','Starch','Cellulose','Lactose'],0,'Sodium is the major extracellular cation.')
add('chemistry','What does ppm stand for in concentration reporting?',['Parts per million','Pressure per metre','Particles per mole','Purity per millilitre'],0,'ppm means parts per million, a ratio-based concentration unit.')

# Pharmacognosy (12)
add('pharmacognosy','Pharmacognosy primarily studies drugs obtained from:',['Natural sources','Only synthetic polymers','Only radioisotopes','Only medical devices'],0,'Pharmacognosy studies natural drugs and their biological, chemical and physical characteristics.')
add('pharmacognosy','Which plant is a well-known source of the cardiac glycoside digoxin?',['Digitalis','Ginger','Fennel','Clove'],0,'Digitalis species contain cardiac glycosides including digoxin.')
add('pharmacognosy','Senna is traditionally used mainly as a:',['Stimulant laxative','Antibiotic','Local anaesthetic','Anticoagulant'],0,'Senna contains sennosides, stimulant laxatives that increase bowel movement.')
add('pharmacognosy','Which spice is known for its eugenol-containing essential oil?',['Clove','Rice','Potato','Wheat'],0,'Clove buds contain volatile oil rich in eugenol.')
add('pharmacognosy','What are alkaloids generally characterized by?',['Nitrogen-containing basic organic compounds','Pure inorganic salts only','Long-chain carbohydrates only','Mineral oxides only'],0,'Many alkaloids are naturally occurring, nitrogen-containing organic compounds with basic properties.')
add('pharmacognosy','Which crude drug is obtained from the rhizome of Zingiber officinale?',['Ginger','Fennel','Senna','Clove'],0,'Ginger is obtained from the rhizome of Zingiber officinale.')
add('pharmacognosy','Which of these is a natural gum used as a pharmaceutical excipient?',['Acacia','Sodium chloride','Titanium metal','Copper sulphate'],0,'Gum acacia is a natural polysaccharide used as a stabilizer and emulsifier.')
add('pharmacognosy','Volatile oils are commonly isolated from aromatic plants using:',['Steam distillation','Dry sieving only','Tablet compression','Centrifugation alone'],0,'Steam distillation is commonly used for recovering volatile oils from plant material.')
add('pharmacognosy','Which plant part is commonly used as the medicinal crude drug in fennel?',['Fruit','Root bark','Latex','Wood'],0,'Fennel crude drug usually consists of the dried ripe fruits of Foeniculum vulgare.')
add('pharmacognosy','Why is drying of harvested crude drugs important?',['Reduce moisture and limit spoilage','Increase microbial growth','Add preservatives automatically','Change every active constituent to salt'],0,'Proper drying lowers moisture, limiting microbial spoilage and unwanted degradation.')
add('pharmacognosy','What is a glycoside?',['A compound with a sugar component linked to a non-sugar component','A pure metal salt','A type of inorganic acid','A protein-only preparation'],0,'Glycosides comprise a sugar (glycone) linked to a non-sugar moiety (aglycone).')
add('pharmacognosy','Which plant commonly supplies menthol-rich essential oil?',['Mentha','Digitalis','Senna','Cinchona'],0,'Mentha species, especially peppermint, yield mint oils containing menthol.')

# Clinical and hospital (16)
add('hospital','What does ADR stand for in pharmacovigilance?',['Adverse Drug Reaction','Average Dose Ratio','Approved Drug Register','Acute Dosage Reduction'],0,'An ADR is a harmful and unintended response to a medicine used at normal doses.')
add('hospital','What is the main goal of medication reconciliation?',['Compare medication lists to prevent discrepancies','Set medicine retail prices','Count empty packages','Replace prescriptions automatically'],0,'Medication reconciliation aims to identify and resolve discrepancies at transitions of care.')
add('hospital','Which is a central benefit of a unit-dose medication distribution system?',['Dispensing patient-specific doses','Eliminating all administration errors','Avoiding labelling','No need for pharmacist checks'],0,'Unit-dose systems provide individually packaged, labelled doses and support safer distribution.')
add('hospital','What is the purpose of a hospital formulary?',['List medicines approved for use in the institution','Record only furniture','Replace clinical guidelines entirely','Determine building height'],0,'A formulary identifies medicines selected for institutional use, usually with related guidance.')
add('hospital','What does FEFO prioritize when issuing medicines?',['Earliest expiration date','Most expensive product','Newest receipt regardless of expiry','Largest pack size'],0,'FEFO uses stock with the earliest expiry dates first where appropriate.')
add('hospital','Which of the following is an example of a medication error?',['Giving a medicine to the wrong patient','Recording an observed adverse reaction','Counselling on correct storage','Checking a prescription for interactions'],0,'Wrong-patient administration is a preventable medication-use error.')
add('hospital','Which medication-related information should be collected when taking a clinical medication history?',['Prescription and non-prescription medicines, allergies and supplements','Only the patient name','Only blood group','Only weight and height'],0,'A complete medication history covers prescribed medicines, OTC products, supplements, allergies and use patterns.')
add('hospital','What is pharmacovigilance mainly concerned with?',['Detection and prevention of adverse medicine effects','Designing medicine advertisements only','Measuring drug particle size','Writing company profit reports'],0,'Pharmacovigilance monitors medicine safety, including identifying and preventing adverse effects.')
add('hospital','Which is generally the safest action for an unclear handwritten medication order?',['Clarify with the prescriber before dispensing','Guess the drug using colour','Dispense any similar medicine','Ignore the dose'],0,'An ambiguous order should be clarified with the prescriber to avoid harm.')
add('hospital','Which is a common objective of ABC inventory analysis?',['Classify stock by annual consumption value','Group stock only by expiry month','Classify patients by blood type','Measure medicine pH'],0,'ABC analysis groups inventory according to annual consumption value to support stock control.')
add('hospital','What does VED analysis classify medicines by?',['Vital, Essential and Desirable criticality','Volume, Energy and Density','Verified, Expired and Damaged','Value, Expense and Demand'],0,'VED classification reflects the clinical criticality of inventory items.')
add('hospital','What is an important safety consideration for look-alike/sound-alike (LASA) medicines?',['Use distinct storage and clear labelling','Store them together without labels','Remove their generic names','Ignore checking at dispensing'],0,'Separating LASA medicines and using clear labelling can help reduce selection errors.')
add('hospital','Which of these is a drug-drug interaction concern?',['Warfarin with an NSAID may increase bleeding risk','ORS with clean drinking water always causes toxicity','Acetaminophen and food are always incompatible','Saline and oxygen always interact'],0,'NSAIDs can add to bleeding risk in patients receiving warfarin.')
add('hospital','Why should medicine allergies be documented clearly?',['To help prevent re-exposure to the offending medicine','To improve product colour','To replace vital signs','To avoid recording dose'],0,'Accurate allergy records help clinicians avoid drugs that previously caused serious reactions.')
add('hospital','Which route requires particular attention to aseptic technique during preparation?',['Intravenous','Oral tablet','Topical powder','Oral lozenge'],0,'Sterile IV medicines require aseptic handling to limit microbial contamination.')
add('hospital','In a hospital, a Medicines and Therapeutics Committee commonly helps with:',['Medicine selection and rational-use policies','Only cafeteria menus','Building electrical maintenance','Patient billing alone'],0,'Such committees commonly oversee formulary decisions and medication-use policy.')

# Community pharmacy (13)
add('community','What is the best first step when receiving a prescription for dispensing?',['Assess prescription completeness and validity','Hand over any medicine','Remove the label','Assume missing information'],0,'Review patient, prescriber, medicine, dose, route and other essential details before dispensing.')
add('community','Which information is essential on a dispensed medicine label?',['Directions for use','Customer favourite colour','Shop opening music','Medicine advertising slogan'],0,'Directions for use are key labelling information to support safe use.')
add('community','When counselling a patient about a new medicine, which is most appropriate?',['Explain dose, timing, duration and important precautions','Only state the price','Avoid checking understanding','Use technical terms without explanation'],0,'Patient counselling should cover use, key precautions and checking understanding.')
add('community','What does OTC mean?',['Over the Counter','Only Therapeutic Capsule','Official Trial Certificate','Oral Temperature Control'],0,'OTC refers to medicines available without a prescription where permitted by law.')
add('community','Which strategy best checks whether a patient understands medicine instructions?',['Ask them to explain the instructions in their own words','Ask only "Do you understand?"','Assume understanding from silence','Give no verbal information'],0,'Teach-back asks patients to restate instructions and helps identify misunderstandings.')
add('community','What is a contraindication?',['A situation in which a treatment should not be used','A preferred brand colour','A type of packaging','A routine price reduction'],0,'Contraindications are conditions or circumstances where a treatment may cause unacceptable harm.')
add('community','What is medication adherence?',['Taking medicines as agreed with the healthcare provider','Changing doses daily without advice','Stopping all medicines early','Purchasing medicine without checking'],0,'Adherence means following the mutually agreed treatment regimen.')
add('community','What should a pharmacy staff member do if a prescription dose appears unusually high?',['Verify and clarify with the prescriber','Dispense without checking','Change the medicine at random','Erase the prescribed dose'],0,'An unusual dose requires clinical verification and clarification before dispensing.')
add('community','Which is the safest way to store medicine stock?',['According to labelled temperature and humidity requirements','Always in direct sunlight','Next to a heat source','Without checking packaging instructions'],0,'Follow manufacturer storage instructions and monitor relevant conditions.')
add('community','A prescription says "bid". What does it conventionally mean?',['Twice daily','Once monthly','At bedtime only','Every four hours'],0,'The traditional abbreviation bid means twice a day. Clear written directions are preferable in patient counselling.')
add('community','A prescription says "prn". What does it conventionally mean?',['As needed','Before every meal','Immediately before sleep','Use intravenously'],0,'prn comes from pro re nata, meaning as required/needed.')
add('community','Which patient complaint is a red flag requiring urgent referral?',['Severe difficulty breathing','Mild transient dry lips','Occasional sneezing with no distress','A routine refill request'],0,'Severe respiratory distress requires urgent medical assessment rather than self-treatment.')
add('community','What is an important element of professional pharmacy communication?',['Respecting patient confidentiality','Discussing patient details publicly','Ignoring patient questions','Sharing prescription photos without consent'],0,'Confidentiality and respectful communication are core pharmacy practice principles.')

# Jurisprudence (8), based on official syllabus; avoid contentious changes
add('law','Which Nepali law is specifically listed in the NPC diploma syllabus for drug regulation?',['Drugs Act, 2035 B.S.','Traffic Management Act, 2049 B.S.','Forest Act, 2076 B.S.','Copyright Act, 2059 B.S.'],0,'The official Nepal Pharmacy Council Diploma syllabus includes the Drugs Act, 2035 B.S.')
add('law','Which legislation is associated with establishing the Nepal Pharmacy Council?',['Nepal Pharmacy Council Act, 2057 B.S.','Companies Act only','Customs Act only','Labour Act only'],0,'The Nepal Pharmacy Council Act, 2057 B.S. is the Council’s enabling legislation.')
add('law','What does NPC stand for in Nepal pharmacy registration context?',['Nepal Pharmacy Council','National Pharmacy Corporation','Nepal Prescriber Committee','National Patient Commission'],0,'NPC refers to the Nepal Pharmacy Council, the professional regulatory council for pharmacists and pharmacy assistants.')
add('law','What does DDA stand for in Nepal’s medicine regulation?',['Department of Drug Administration','Drug Distribution Association','District Diagnostic Agency','Diploma Development Authority'],0,'The Department of Drug Administration is Nepal’s medicines regulatory authority.')
add('law','Which regulation is named in the NPC Diploma syllabus?',['Drug Registration Regulation, 2038 B.S.','International Aviation Regulation only','Broadcasting Regulation only','Public Roads Regulation only'],0,'Drug Registration Regulation, 2038 B.S. appears among the pharmaceutical laws in the NPC syllabus.')
add('law','Why is professional registration important in pharmacy practice?',['It establishes formal professional recognition under applicable law','It guarantees that errors can never occur','It replaces medicine quality assurance','It removes patient confidentiality duties'],0,'Professional registration helps establish legally recognized qualifications and accountability.')
add('law','Which of the following is an objective of Good Manufacturing Practice (GMP)?',['Consistent production and quality control of medicines','Changing medicine labels without records','Maximizing sales through advertising only','Removing all batch records'],0,'GMP addresses consistent manufacturing and quality control through documented processes.')
add('law','Which Nepal-focused topic is explicitly covered in the NPC diploma syllabus?',['National Drug Policy','International space treaty','Maritime shipping charter','Broadcast licensing law'],0,'The official diploma syllabus includes Nepal’s National Drug Policy and pharmaceutical legislation.')

# Public / social (12)
add('public','What is the primary goal of immunization programmes?',['Prevent vaccine-preventable diseases','Replace clean drinking water','Treat all chronic diseases','Eliminate the need for nutrition'],0,'Vaccines help prevent specific infectious diseases and reduce their burden.')
add('public','Which is a component of primary health care?',['Health education','Only tertiary surgery','Only intensive care','Only cosmetic procedures'],0,'Health education is an essential primary health care activity.')
add('public','What does WHO stand for?',['World Health Organization','World Hospital Office','Worldwide Hygiene Ordinance','Western Health Order'],0,'WHO is the World Health Organization.')
add('public','Which measure helps prevent diarrhoeal illness?',['Handwashing with soap and safe drinking water','Sharing unwashed utensils','Using unsafe drinking water','Avoiding sanitation'],0,'Safe water, sanitation and hand hygiene reduce infectious diarrhoeal disease.')
add('public','The Alma-Ata Declaration (1978) is strongly associated with:',['Primary health care','Commercial drug branding','Capsule filling technology','Analytical chromatography'],0,'The 1978 Alma-Ata Declaration emphasized health for all through primary health care.')
add('public','What is an example of a preventive health measure?',['Vaccination','Treatment of advanced disease only','Surgery after severe trauma','Rehabilitation after stroke only'],0,'Vaccination aims to prevent disease before it occurs.')
add('public','Which is an example of a vector-borne disease?',['Malaria','Scurvy','Diabetes mellitus','Hypertension'],0,'Malaria is transmitted by infected Anopheles mosquitoes.')
add('public','Which nutrient deficiency is a major cause of preventable night blindness?',['Vitamin A','Vitamin C','Vitamin B12','Iron only'],0,'Vitamin A deficiency can impair low-light vision and cause xerophthalmia.')
add('public','Which is the most suitable communication technique during a one-to-one medicine counselling session?',['Use simple language and invite questions','Talk rapidly without checking understanding','Use abbreviations only','Avoid discussing adverse effects'],0,'Simple language and two-way discussion improve comprehension.')
add('public','In public health, incidence refers to:',['New cases occurring in a population during a specified period','All historical cases ever recorded','Only deaths at a hospital','All people without disease'],0,'Incidence measures new disease occurrence in an at-risk population over a period.')
add('public','Which strategy is most appropriate for safe disposal of expired medicines?',['Follow authorized pharmaceutical waste procedures','Flush all medicines into a river','Mix into ordinary food','Give expired stock to patients'],0,'Expired medicines should be segregated and disposed of through approved pharmaceutical waste procedures.')
add('public','What is a key aim of health promotion?',['Enable people to improve control over their health','Only treat disease in hospital','Exclude community participation','Replace evidence with rumours'],0,'Health promotion empowers people and communities to improve health determinants.')

# Shuffle the four choices deterministically so the correct answer is not
# consistently placed in A or B. Keep the existing correct option text.
for q in items:
    correct_text = q['options'][q['answer']]
    random.Random(int(q['id'][1:]) * 9871).shuffle(q['options'])
    q['answer'] = q['options'].index(correct_text)

# Automated quality checks
assert len(set(x['id'] for x in items)) == len(items)
assert len(set(x['question'].lower() for x in items)) == len(items)
assert all(x['subject'] in {c[0] for c in CATEGORIES} for x in items)
for q in items:
    assert q['options'][q['answer']]
    assert len(set(q['options']))==4, q['id']
    assert len(q['explanation']) > 20
out=Path(__file__).resolve().parent
payload={'version':'1.0.0','disclaimer':'Original educational practice questions, not official NPC exam questions or a guarantee of exam content.','subjects':[dict(zip(['id','name','description','icon','color'],c)) for c in CATEGORIES],'questions':items}
(out/'questions.js').write_text('// Original practice questions aligned to published NPC Diploma syllabus. Not official exam items.\nwindow.PHARMAPREP_DATA = '+json.dumps(payload,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
(out/'questions.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(items),'questions')
for s in payload['subjects']:
    print(s['name'],sum(q['subject']==s['id'] for q in items))
