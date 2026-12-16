# Early Detection Package

Pancreas Mission: Pancreatic Cancer and Diabetes
Prepared December 14, 2026

## Purpose of this package

This package is the working plan for the early detection lane of the Pancreas Mission. It contains three things a research partner, a data access committee, or a funder needs in order to judge the work:

1. A full protocol for a model that separates cancer linked new onset diabetes from ordinary type 2 diabetes.
2. An outline of the data access applications the work requires, with the exact fields to request.
3. A study plan for how the pancreas interacts with every other organ and system in the body, and how each interaction could become an early detection feature or a research question.

It also records two standing rules for the mission. First, the natural sources first rule for any intervention or prevention research, set out in its own section below. Second, an honesty rule that runs through everything here: no cure claims, no promised accuracy, and no result reported beyond what held out data actually shows.

## Why this lane exists

Pancreatic cancer is usually found late, after it has spread, and late discovery is the main reason survival is so poor. Diabetes and pancreatic cancer are connected in both directions. Long standing type 2 diabetes modestly raises pancreatic cancer risk. Pancreatic cancer can also damage insulin producing tissue and cause diabetes, and that cancer caused diabetes often appears one to three years before the cancer itself is found. That window is the opportunity. If the people whose new diabetes is actually a cancer signal could be separated from the far larger group whose new diabetes is ordinary type 2 diabetes, the small group could be sent for pancreatic imaging or biomarker testing while the cancer is still early enough to treat.

Brody personal stake in this lane, stated in his own words on December 14, 2026: his father father was a healthy man who did not smoke and did not drink, was diabetic, and died of acute pancreatic cancer out of nowhere. Diabetes ran through nearly all of his grandparents. A model that works would be aimed squarely at cases like his grandfather case, where there were no lifestyle warning signs to act on.

## Section 1. The early detection protocol

### 1.1 Goal

Build and honestly validate a risk model that, for an adult with new onset diabetes, estimates the probability that the diabetes is linked to an underlying pancreatic cancer, well enough to decide who should receive pancreatic imaging or biomarker testing and who should receive ordinary diabetes care with routine follow up.

The model is a triage tool. It does not diagnose cancer. A high score leads to imaging, such as MRI or endoscopic ultrasound, and to biomarker testing where available. A low score leads to standard diabetes management. The clinical value is concentrating expensive and limited imaging capacity on the small group where cancer is most likely to be hiding.

### 1.2 Study population

1. Adults aged 50 or older at diabetes onset, because pancreatic cancer linked diabetes is concentrated in this age group and the original ENDPAC work was built on it. A secondary analysis may look at onset from age 40 to 49, reported separately and never pooled silently with the main group.
2. New onset diabetes, defined as a first recorded diabetes diagnosis or first qualifying glucose or HbA1c result with no diabetes diagnosis, no diabetes medication, and no qualifying abnormal glucose result in the prior 24 months of available record.
3. A follow up window of at least 36 months after onset where records allow, because the cancer signal is strongest in the first one to three years.
4. Exclusions: prior pancreatic cancer, prior total pancreatectomy, known cystic fibrosis, and diabetes clearly secondary to long term high dose steroid treatment. Each exclusion is logged with counts so the cohort can be audited.

### 1.3 Outcome definition

The primary outcome is a pancreatic cancer diagnosis recorded within 36 months of diabetes onset. The date of cancer diagnosis is the date of the first confirmatory record, preferring pathology or cancer registry records over billing codes alone. Secondary outcomes are pancreatic cancer within 12 months of onset, and pancreatic cancer at a resectable stage, because stage shift is the outcome that ultimately matters to patients. Death from any cause within the window is treated as a competing event in sensitivity analyses, not quietly dropped.

### 1.4 Feature definitions

Every feature is defined so that two independent analysts, given the same records, would compute the same value. All features are measured at or before a defined index date, which is the date of diabetes onset, except trajectory features, which use a defined look back and a defined short window after onset exactly as ENDPAC does. No feature may use information recorded after a cancer diagnosis. Leakage of future information into features is the most common way models of this kind cheat, and every feature definition below is written to prevent it.

1. Age at onset. Age in completed years on the index date. Used as a continuous value and in the ENDPAC bands described in the benchmark spec below.
2. Weight trajectory. Weight change in kilograms and in percent of body weight, measured from the most reliable weight 6 to 18 months before onset to the weight nearest onset, and again to the weight 6 to 12 months after onset where the protocol window allows. Unintentional weight loss alongside rising glucose is a core cancer signal, because ordinary type 2 diabetes onset is more often accompanied by stable or rising weight. Missing weights are recorded as missing, never silently replaced with a population average in the primary analysis.
3. Glucose trajectory. Change in fasting glucose and in HbA1c across the same windows as weight. Rapid glucose worsening that is out of proportion to weight change is a signal. The rate of change matters, not only the level at onset.
4. Smoking. Status at onset (never, former, current), pack years where recorded, and time since quitting for former smokers. Smoking is a genuine pancreatic cancer risk factor and also a confounder, so it is modelled, not used as a shortcut explanation for any individual case. Brody grandfather case is a reminder that many cases occur in people who never smoked.
5. Pancreatitis history. Any recorded acute or chronic pancreatitis before onset, with dates and recurrence count. Chronic pancreatitis raises pancreatic cancer risk and can itself cause diabetes, so this feature separates a third pathway that is neither ordinary type 2 diabetes nor cancer caused diabetes.
6. Family history. Recorded family history of pancreatic cancer, of other cancers, and of diabetes, with the relationship of the relative where recorded. Family history fields in health records are often incomplete, so absence of a recorded history is coded as not recorded, not as no history.
7. Medications. Diabetes and other relevant medications with start dates, including metformin, insulin, sulfonylureas, GLP 1 receptor agonists, steroids, and medications for pancreatic enzyme replacement. Two uses: speed of escalation to insulin after onset can carry signal, and medication exposure must be controlled for before any glucose trajectory is interpreted. Medication data in this lane is used for detection modelling only. Intervention questions are governed by the natural sources first section below.
8. Genetic risk. Where a cohort holds genetic data: known pancreatic cancer risk variants, diabetes risk scores, and where available variants in genes associated with hereditary pancreatitis and familial pancreatic cancer. Genetic features are an enhancement layer, never a requirement, because the model must also work in ordinary clinical records that hold no genetic data.
9. Biomarkers where available. CA 19 9 where recorded, plus routine laboratory values that are cheap and widely available: bilirubin and liver enzymes, platelet count, white cell count, haemoglobin, and inflammatory markers where present. New blood based biomarker panels may be added as a defined secondary feature set, evaluated separately so the base model remains usable without them.
10. Demographics and record context. Sex, and measures of how complete the record is, such as number of visits and length of prior record. Record completeness is included so the model can be checked for the failure mode where it is really detecting who gets investigated rather than who has cancer.

### 1.5 The ENDPAC benchmark implementation spec

No new model in this mission means anything until it is compared against ENDPAC on the same data. ENDPAC is therefore implemented first, exactly as published, and treated as the bar.

Source: Sharma and coauthors, Gastroenterology, 2018. ENDPAC stands for Enriching New Onset Diabetes for Pancreatic Cancer. It scores new onset diabetes patients using three components:

1. Age at diabetes onset.
2. Change in body weight.
3. Change in blood glucose.

Points are assigned for older age at onset, for weight loss, and for rising glucose, and the points are summed into a score. In the original work, a score of 3 or higher defined the enriched high risk group. In the first validation, that threshold identified 7 of 9 pancreatic cancers with 85 percent specificity, and cancer prevalence in the high score group was 3.6 percent against a far lower rate in the full new onset diabetes population.

Implementation requirements for this mission:

1. Implement the published point assignments exactly, from the paper scoring table, with the implementation checked line by line against the paper by a second person or a second model pipeline before any data is run.
2. Freeze the implementation in version controlled code, with unit tests on worked examples taken from the paper where available.
3. Apply it unchanged to every cohort used in this project and report its performance first, before any new model result is shown next to it.
4. Any local adaptation, such as substituting HbA1c change where fasting glucose is unavailable, is run as a separately labelled variant, never as silent replacement.

Honest performance context, stated plainly so nobody oversells this lane: later validations of ENDPAC were weaker than the first report. A large integrated health system validation found an area under the curve of 0.75, with cancer in about 2.0 percent of the high risk group against 0.7 percent overall. Another validation found an area under the curve of 0.72. An area under the curve of 0.72 to 0.75 is a real but modest signal. It enriches risk roughly threefold. It does not diagnose, and it misses cancers. Any claim that a validated early detection model with over 80 percent accuracy already exists, or is guaranteed by this protocol, would be false. This package makes no such claim.

### 1.6 Model development rules

1. The benchmark comes first, as above. Candidate models are developed only after ENDPAC performance on the local data is known.
2. Candidate approaches, in order of preference: a transparent points based score in the ENDPAC style, a regularised logistic regression, and only then a gradient boosted or similar flexible model. A complex model that beats a simple one by a trivial margin does not advance, because the simple model is the one clinics can actually use and audit.
3. Features enter in tiers. Tier one is the ENDPAC three. Tier two adds smoking, pancreatitis, family history, medications, and routine laboratories. Tier three adds genetic risk and biomarkers. Each tier must justify itself on held out data before the next tier is credited with anything.
4. All preprocessing decisions, including how missing values are handled, are written down before outcomes are examined.

### 1.7 Proof standard

The model counts as validated only if all of the following are met:

1. Evaluation on held out data the model never trained on, ideally a fully external cohort from a different health system or country. A random split of the same data set is acceptable for development reporting and must be labelled as internal validation only.
2. It beats the ENDPAC benchmark on the same held out data on the primary comparison, agreed in advance as area under the curve plus sensitivity at the specificity ENDPAC achieves at its published threshold.
3. Sensitivity, specificity, positive predictive value, and negative predictive value are all reported at the chosen operating threshold, with confidence intervals. Positive predictive value must be reported against the real cancer prevalence in the cohort, because that is the number that decides how many scans each found cancer costs.
4. Calibration is reported plainly: predicted risk against observed cancer rates across risk bands, with a calibration plot and a simple statement of where the model overstates or understates risk.
5. Performance is reported separately by sex, by age band, and by smoking status, so a model that only works in one subgroup cannot hide inside a good average.
6. The full result is reported even if the new model loses to ENDPAC. A clean negative result, published honestly, is a contribution and is also the public proof that this mission reports what the data says.

### 1.8 What success would and would not mean

Success at the proof standard above means a triage tool that finds more cancers earlier per scan performed than current practice or ENDPAC alone. It does not mean cancer can be diagnosed from diabetes records, it does not mean screening everyone with diabetes is wise, and it does not by itself prove that earlier detection in this pathway saves lives. That last question needs prospective study, which is the step after validation, not a claim this package makes now.

## Section 2. Data access application package outline

### 2.1 The honest position on data

The records this lane needs, meaning longitudinal weight, glucose, diabetes onset, medications, and cancer outcomes on the same people over years, are not open downloads. They sit inside governed research resources and health systems, behind application processes that exist to protect patients. There is no shortcut around this and this mission will not look for one. The free work, set out in Section 5, is everything that can be prepared so that an application, when filed by Brody with a research partner, is complete and credible on the first submission.

### 2.2 Resources, what each holds, and what each application needs

1. UK Biobank. Roughly half a million UK participants with baseline measures, linked hospital and cancer registry records, genetic data, and a growing body of repeat measures and blood biomarkers. Access is by a formal application describing the research question, the fields requested, and the public benefit, with approval by its access process, a data use agreement, fees for access, and analysis inside its research analysis platform or under its download rules depending on data type. The application needs: a named principal investigator with an institutional affiliation in most cases, a lay summary, a detailed research protocol, the exact field list, a data management and security plan, and ethics context. This is the strongest single resource for the genetic and biomarker tiers of the protocol.
2. All of Us, the United States National Institutes of Health research programme. A large and deliberately diverse United States cohort with electronic health record data, surveys, physical measures, and genomic data for many participants. Access is through its Researcher Workbench, with researcher registration, identity verification, data use certification training, and a registered tier and a controlled tier, the controlled tier being required for genomic and more sensitive data. Analysis happens inside the Workbench. The application needs: a workspace purpose statement describing the project in plain language that participants themselves can read, completion of the required training, and agreement to its data use code of conduct, including its rules against attempting to identify participants. Its diversity makes it valuable for checking that a model does not only work in one population.
3. Large integrated health system cohorts, for example systems of the kind used in the published ENDPAC validations, and research networks that pool records across systems. These hold the richest longitudinal clinical data, including the repeated weights and glucose values ENDPAC trajectories need, which biobanks often measure only at intervals. Access is normally by collaboration rather than open application: a clinician or researcher inside the system acts as partner and sponsor, the project goes through that institution ethics review, and data usually stays inside the institution environment with only aggregate results leaving. The application needs: an internal sponsor, a protocol approved by the institution review board, a data specification, and a publication and authorship agreement settled in advance.
4. Supporting open resources for methods development while applications are pending. Published ENDPAC cohort summaries for benchmark checking, open synthetic health record data sets for pipeline testing, and public genetic association summary statistics for the genetic tier. These can prove the code works. They cannot validate the model, and nothing built on them will be described as validation.

### 2.3 Data fields to request, common core

The field list below is written once, in a form that can be adapted into each application above. Requesting a defined minimum set, rather than everything available, strengthens every application.

1. Demographics: age, sex, and where governed and justified, ethnicity, because model fairness checks require it.
2. Diabetes onset: first diagnosis codes, first qualifying glucose and HbA1c results with dates and values, and first diabetes medication dates, sufficient to apply the new onset definition in Section 1.2.
3. Trajectories: all weight and body mass index records, and all glucose and HbA1c results, for 24 months before onset through 36 months after.
4. Cancer outcomes: cancer registry or confirmed diagnosis records with cancer type, date, and stage at diagnosis, for at least 36 months after onset.
5. Risk features: smoking status and history, pancreatitis diagnoses with dates, gallstone and biliary disease, chronic liver disease, and family history fields where held.
6. Medications: prescribed medications with dates, at minimum diabetes medications, steroids, and pancreatic enzyme replacement.
7. Routine laboratories: liver enzymes and bilirubin, full blood count components, and inflammatory markers where available, with dates.
8. Genetic tier, where the resource holds it: genotype data or derived risk scores, and biomarker tier measurements including CA 19 9 where present.
9. Mortality: fact and date of death, and cause where available, for competing risk analysis.
10. Utilisation context: visit counts and record start and end dates, for the record completeness checks in Section 1.4.

### 2.4 What a research partner pitch looks like

The partner being sought is a clinician researcher or a research group with approved access to one of the resources above, ideally with a pancreatic cancer or diabetes research record. The pitch is short, specific, and honest about what Brody brings and what he cannot bring. In outline:

1. The problem in two sentences: pancreatic cancer is found too late, and new onset diabetes is a real but underused early signal, with current best scoring at an area under the curve of only 0.72 to 0.75.
2. The personal stake in one sentence, Brody own family history as he states it, offered plainly and not used as pressure.
3. What already exists: this protocol, a frozen ENDPAC benchmark implementation, frozen feature definitions, and a prewritten proof standard, so the partner is joining a prepared project, not an idea.
4. The exact ask: sponsorship of, or collaboration on, a data access application, and analysis inside the partner environment under their governance.
5. What the partner gets: coauthorship under the usual conventions, a benchmarked and honestly reported result either way, and full credit for the data and clinical role.
6. What is not being asked: no patient identifiable data to leave their environment, no money, no endorsement of any product, and no promised result.
7. The mission framing in one line: the work is published openly, methods included, because the public point of the project is showing AI used carefully on a problem that matters.


## Section 3. Pancreas interaction study plan

### 3.1 Principle

Everything is connected is a starting intuition, not a result. This study plan turns that intuition into a disciplined map. For every other organ and system, the plan asks four questions in a fixed order:

1. What is the known connection to the pancreas, in either direction?
2. What signal would that connection produce that could be measured cheaply and early?
3. Could that signal help separate cancer linked diabetes from ordinary diabetes, or raise a research question worth its own study?
4. What is the evidence grade today: established, supported, speculative, or unknown?

Only the first two grades may be proposed as model features. Speculative connections become research questions, clearly labelled. Unknown means the honest entry is that we do not know, and the map says so rather than filling the gap with a plausible story. The map is a living document, updated as evidence is checked, and every entry carries its sources.

### 3.2 System by system map

1. Liver. The liver receives insulin rich blood directly from the pancreas through the portal vein and is central to glucose control. Pancreatic cancer and pancreatic surgery both disturb liver function, and new changes in liver enzymes or bilirubin, including from bile duct obstruction by a pancreatic head tumour, can be among the earliest laboratory signs. Candidate features: bilirubin and liver enzyme trajectories around diabetes onset, fatty liver diagnoses, and new unexplained liver test changes. Research question: how much early detection value sits in routine liver tests that are already collected and rarely combined with diabetes onset data?
2. Gallbladder and bile ducts. The bile duct passes through the head of the pancreas, so pancreatic disease presents as biliary disease: gallstones, bile duct blockage, jaundice, and gallbladder changes. Candidate features: gallstone diagnoses, gallbladder removal, and biliary procedures in the years around onset. Research question: does a pattern of biliary events plus new diabetes enrich cancer risk beyond ENDPAC?
3. Stomach and intestines, the gut. The pancreas supplies the enzymes that digest food, and the gut and pancreas signal to each other constantly through hormones such as incretins. Pancreatic failure produces malabsorption, fatty stools, bloating, and weight loss that can be mistaken for ordinary gut complaints. Gut microbes also influence both diabetes and pancreatic cancer risk in active research. Candidate features: new digestive symptom codes, pancreatic enzyme prescriptions, unexplained diarrhoea or malabsorption records, and weight loss already covered in the core protocol. Research questions: can gut symptom patterns in the two years before onset add signal, and does the gut microbiome hold a measurable early marker worth a dedicated study?
4. Fat tissue, adipose. Fat is an endocrine organ, not a passive store. It drives insulin resistance in ordinary type 2 diabetes, while pancreatic cancer often causes rapid loss of fat and muscle, sometimes before diagnosis. That contrast is exactly why weight trajectory is a core feature. Candidate features: rate and pattern of weight change, and where imaging exists, changes in fat and muscle mass. Research question: does loss of muscle out of proportion to fat loss separate cancer linked cases better than weight alone?
5. Muscle. Muscle is the main site of glucose uptake and is lost early in pancreatic cancer, a process called cachexia that can begin before a tumour is found. Candidate features: grip strength or frailty measures where cohorts hold them, and weight change adjusted for age. Research question: can simple strength measures in older adults with new diabetes add detection value?
6. Kidneys. Diabetes damages kidneys over years, and kidney function changes how medications and biomarkers behave. Kidney disease is more a marker of diabetes duration and severity than of cancer, which makes it useful as a contrast feature: long standing kidney damage points away from brand new cancer caused diabetes. Candidate features: kidney function trajectory and albumin in urine where available. Research question: can kidney markers help rule out, as well as rule in?
7. Heart and blood vessels. Diabetes and cardiovascular disease travel together, and new cardiovascular events cluster around the metabolic disturbance of new diabetes of any cause. Blood clots deserve special attention: pancreatic cancer strongly raises clotting risk, and an unprovoked clot is a recognised cancer warning sign. Candidate features: new venous thromboembolism, which is a blood clot in a vein, in the window around onset, plus new cardiovascular diagnoses. Research question: does adding clotting events to the model find a distinct high risk subgroup that imaging should reach first?
8. Brain and nervous system. Depression and cognitive change are reported before pancreatic cancer diagnosis in some studies, and diabetes itself affects the brain over time. Pancreatic hormones and glucose swings affect mood and cognition directly. Candidate features: new depression or anxiety diagnoses or medication starts in the window before and after onset, recorded carefully and without stigma in any reporting. Research questions: is pre diagnosis depression a biological early signal, a reaction to unexplained illness, or an artefact of more medical contact? Each explanation implies a different use in a model.
9. Immune system and inflammation. Chronic inflammation links pancreatitis, diabetes, and pancreatic cancer, and tumours manipulate immune responses early. Candidate features: white cell counts, platelet counts, and inflammatory markers from routine blood tests, as trends rather than single values. Research question: does a combined inflammation trend add anything beyond glucose and weight, or is it noise dressed as signal? The proof standard in Section 1.7 decides.
10. Bones. Diabetes affects bone quality, pancreatic disease affects absorption of fat soluble vitamins including vitamin D, and bone pain can be a late cancer symptom. Candidate features: vitamin D results where held, fracture history, and bone density measures in cohorts that hold them. Research question: do vitamin D and bone markers reflect pancreatic exocrine failure early enough to matter?
11. Eyes. Diabetic eye disease develops with duration of diabetes, so its presence or absence helps date the true onset of diabetes, which is often earlier than the recorded onset. That dating correction could sharpen every trajectory feature in the protocol. Candidate features: retinal screening results and diabetic eye disease diagnoses. Research question: can eye findings correct onset dating enough to improve the model?
12. Skin. This entry is included at Brody direct instruction, and it earns its place on evidence. The skin shows diabetes and pancreatic disease in several ways: darkened velvety skin in body folds, called acanthosis nigricans, marks insulin resistance; slow wound healing and skin infections track poor glucose control; itching and jaundice can signal bile duct blockage from a pancreatic tumour; and a rare rash called necrolytic migratory erythema is associated with a specific pancreatic tumour type. Candidate features: recorded skin diagnoses and symptom codes in the window around onset, including unexplained itching and new jaundice records. Research questions: are skin presentations in primary care records an underused early signal, and can a structured review of skin codes around onset find a pattern no single clinician would see?
13. Teeth and mouth. Also included at Brody direct instruction. Gum disease and type 2 diabetes worsen each other in both directions, a relationship supported by a large body of evidence. Oral bacteria, in particular species linked to gum disease, have been associated with pancreatic cancer risk in cohort studies, and poor oral health is associated with both diseases. Candidate features: dental diagnoses and treatment records where a data set links them, gum disease history, and tooth loss as a summary marker of long term oral health. Research questions: does gum disease history add independent detection signal, and is the oral microbiome a plausible early biomarker source that a future study could sample cheaply and without invasive testing?
14. Hair. The honest entry. Hair is affected by the same metabolic and nutritional state the pancreas helps govern: rapid weight loss, malabsorption, and serious illness commonly produce increased hair shedding a few months later, and uncontrolled diabetes is associated with hair thinning in some reports. There is no established direct pancreatic cancer hair signal, and this plan will not invent one. Hair is recorded as a research question only: could hair measures, including hair cortisol as a record of longer term stress and metabolic state, which some laboratories can measure from a single sample covering months, ever contribute to trajectory reconstruction? Evidence grade today: speculative to unknown. It stays on the map because the instruction is to map everything, and it stays out of the model until evidence says otherwise.
15. Reproductive and hormonal systems beyond the pancreas itself. Sex hormones influence diabetes risk and presentation, pancreatic tumours occasionally secrete hormones that produce dramatic syndromes, and conditions such as polycystic ovary syndrome are bound up with insulin resistance. Candidate features: relevant hormonal diagnoses and, in the biomarker tier, hormone related laboratory results. Research question: do hormone secreting tumour syndromes, though rare, teach anything about the signals common tumours produce quietly?
16. Blood as a system in its own right. Anaemia, platelet changes, and clotting tendency can all move before diagnosis, and blood is the medium every future biomarker test will use. Candidate features are the routine blood count trends already listed in the core protocol. Research question: what is the best achievable model using only a routine blood panel plus diabetes onset data, since that is the version that could run anywhere in the world at near zero cost?

### 3.3 How the map feeds the mission

Each map entry ends in one of three places. Established and supported signals become candidate features and face the proof standard in Section 1.7. Speculative signals become written research questions, parked in this plan where a partner or a future study can pick them up. Unknown entries stay on the map as unknowns, which is itself useful, because a map that shows the edges of knowledge honestly is the kind of document serious researchers trust. The map also serves the wider mission Brody described, of studying each organ better and in connection rather than in isolation, with individual variation treated as real biology rather than as noise. That wider study programme is future work beyond this package. This package covers the early detection use of the map only, and says so plainly.

## Section 4. Natural sources first

### 4.1 The rule as Brody stated it

Brody standing rule for this mission, stated December 14, 2026: he is against pharmaceutical industry pill pushing driven by profit, and in this mission all natural sources must be exhausted first. If that means isolating a single molecule from a natural source out of billions of molecules, that work comes first, before any reliance on a pharmaceutical product.

### 4.2 What the rule governs, and what it does not

The rule governs the intervention and prevention side of the mission: any research into substances, diets, or compounds intended to prevent pancreatic cancer, slow it, support people living with it or with diabetes, or reduce risk in a high risk group identified by the detection work. For any such question, the order of work is fixed:

1. Survey the natural source evidence first: foods, plants, fungi, and other natural materials with a documented history of use or a plausible active chemistry, assessed on evidence rather than on tradition alone.
2. Where a natural source shows a real signal in the data, pursue it properly: identify the active constituent, isolate it down to the single molecule where that is what the evidence requires, and characterise it to the same standard any compound would face.
3. Test honestly, in the same staged way as anything else in this mission: laboratory evidence first, claims only at the level the evidence has reached, and safety assessed with the same rigour, because natural origin is not a guarantee of safety.
4. Only where natural sources have genuinely been exhausted for that question, meaning the survey and the follow on work above are documented as done, does the mission turn to pharmaceutical products for that intervention question, and that decision is recorded with its reasoning.

The rule does not govern the detection model itself. Early detection is measurement and statistics: records, imaging, and biomarker tests. No substance is being given to anyone, so there is nothing for the rule to apply to, and applying it there would only weaken detection. The rule also does not govern the drug combination lane use of existing medication data as a detection feature under Section 1.4, which is analysis of records, not a recommendation that anyone take anything. Finally, nothing in this section is medical advice to any person. Anyone facing these diseases needs their own clinician, and this mission publishes research, not treatment instructions.

### 4.3 Why the rule is written into the package

Recording the rule here, at protocol level, means every future intervention proposal in this mission is judged against it by default, including proposals written by future collaborators. It also makes the mission position clear to partners from the start: detection work is neutral and shared, intervention work follows natural sources first, and that is a condition of the project, not a preference to be negotiated away quietly later.

## Section 5. Costs and order of work

### 5.1 What can be done free now

All of the following can be done with no money, no data access, and no travel, and this package is the first item on the list:

1. This protocol, written and frozen, with feature definitions and the proof standard fixed in advance.
2. The ENDPAC benchmark implementation spec, and the benchmark code itself, written and unit tested against the published scoring, ready to run the day data arrives. Pipeline code can also be tested end to end on synthetic health records so that every step except real validation is proven in advance.
3. Data access application drafts for UK Biobank and for All of Us, including the lay summary, the field list from Section 2.3, and the data management plan, held ready for a partner name and institution to complete them.
4. The research partner pitch, in the outline form given in Section 2.4, ready to send.
5. The pancreas interaction map in Section 3, maintained as a sourced living document.
6. Literature monitoring: a standing watch for new ENDPAC validations, new biomarker results, and new cohort papers, so the protocol is revised when the field moves rather than after it has passed.

### 5.2 What is gated, and by what

1. Real validation data. Gated by the application processes in Section 2. UK Biobank charges access fees and expects institutional backing. All of Us requires registration, training, and work inside its platform. Health system cohorts require an internal sponsor and ethics approval. Time is also a gate: these processes take months, which is why the applications are drafted now rather than when everything else is ready.
2. Biomarker and genetic tiers. Gated by which cohorts hold those measures and by their controlled access tiers.
3. Imaging follow up of high scoring patients. This belongs to prospective clinical study, gated by ethics approval, funding, and clinical partnership. It is not part of the retrospective validation this package specifies, and it is not promised here.

### 5.3 What testing comes second

Testing in this mission always comes after the desk work, in this order:

1. Internal validation on a development data set, labelled as internal only.
2. External validation on a held out cohort from a different source, judged against the proof standard in Section 1.7. This is the result that counts.
3. If, and only if, external validation succeeds: design of a prospective study with clinical partners, in which high scoring patients are actually offered imaging, and stage at diagnosis is measured. That study needs its own protocol, its own ethics approval, and its own funding, and it is a separate decision for Brody and any partner at that time.
4. In parallel and separately, any intervention ideas arising under the natural sources first rule go through their own staged laboratory testing, never directly to people.

### 5.4 Recommended order of work from today

1. Freeze this package as version one of the early detection protocol.
2. Build and unit test the ENDPAC benchmark code and the full feature pipeline on synthetic data.
3. Finish the UK Biobank and All of Us application drafts to submission ready state, missing only partner and institution details.
4. Send the partner pitch to a shortlist of research groups with relevant access and publication records.
5. Maintain the interaction map and the literature watch while applications are in process.
6. On first data access, run the benchmark, then tier one, and report exactly what the proof standard requires, whatever the result.

## Closing statement

This package asks for no belief and makes no promise. It defines a real signal, an honest benchmark that currently reaches an area under the curve of 0.72 to 0.75, a standard a new model must beat on data it has never seen, a map of how the pancreas touches every other system including skin, teeth, and hair, a natural sources first rule for intervention work, and an order of work that starts free and spends nothing until the desk work has earned it. That is the strongest honest foundation this lane can be given, and it is ready for a partner to judge.
