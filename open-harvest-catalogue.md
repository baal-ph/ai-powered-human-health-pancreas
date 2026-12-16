# Open Harvest Catalogue

Pancreas Mission, December 15, 2026

Everything in this catalogue was downloaded from what is freely posted online. No emails were sent, no applications were filed, no permission was requested from anyone, and no account was created. Every row and column count below was verified from the downloaded files themselves, not copied from a web page.

Total harvested: about 333 million bytes of data in 66 files, in three trees under the mission harvest folder, each with its own provenance document, plus a master provenance file tying them together.

## Tree 1. GEO and ArrayExpress: expression cohorts

About 259 million bytes. Full detail in PROVENANCE_A.md in the harvest folder.

Pancreatic cancer cohorts WITH usable survival data, 9 series:

1. GSE71729, Moffitt cohort: 357 samples, 19,749 features, survival for 125 patients (84 deaths). This is the cohort the signature study in this wave ran on.
2. GSE62452: 130 samples, survival for the 69 tumours.
3. GSE57495: 63 samples, complete survival for all 63.
4. GSE21501: 132 arrays, survival for 102 patients.
5. GSE28735: 90 samples in 45 matched pairs, patient level survival.
6. GSE78229: 50 tumours, survival for 49. Overlaps the GSE62452 programme, so not fully independent.
7. GSE85916: 80 samples, survival included.
8. GSE79668: 51 tumours, complete survival, and uniquely in this entire harvest it also records diabetes status (22 yes, 29 no). It is the one free cohort holding tumour expression, survival, and diabetes on the same patients.
9. GSE183795: 244 samples, survival with some missing values to filter.

Pancreatic expression series without survival, kept as tumour versus normal references only: GSE62165 (131 samples), GSE15471 (78), GSE16515 (52).

Human pancreatic islet studies in type 2 diabetes, 6 sets: GSE25724 (13 islets), GSE38642 (63), GSE41762 (77, likely donor overlap with GSE38642, flagged), GSE76894 (103, with the published differential expression supplement), GSE50398 array half (89 donors, HbA1c but no categorical diabetes label), and E-MTAB-5060 from ArrayExpress (islet RNA sequencing, 7 donors).

Not freely reachable in this tree: GSE50398 sequencing half exists only inside a 378 MB raw archive; E-MTAB-6830 expression exists only as raw ENA reads, with only metadata on BioStudies.

## Tree 2. Deposits and portals: Zenodo, OSF, figshare, PhysioNet, CDC

About 53 million bytes, 32 files kept. Full detail in PROVENANCE_B.md.

Best single find of the whole harvest: a Zenodo deposit from the Czech national health statistics institute, "Occurrence of Diabetes Mellitus Among Pancreatic Cancer Cases," population counts of pancreatic cancer cases by year, age group, and diabetes timing, including new onset diabetes, for cases diagnosed in 2022. Named authors, methodology documents, direct download.

Other Zenodo keeps: spatial imaging data on 56,904 pancreatic cancer cells; a 126 patient cohort of pancreatic cancer with cavitating lung metastases; AsPC-1 spheroid RNA sequencing tables; extracellular matrix raw data tied to a published paper; a thin Grenada pancreatic cancer mortality file, flagged as thin.

figshare keeps, from two papers: the supplementary material for "Pancreatic Cancer Risk Stratification across Diabetes Stages," including a blank 100 row patient calculator sheet with 74 laboratory feature columns and no entered values or outcome label (corrected Dec 16, 2026 audit; earlier wording wrongly called it patient data) and screening performance tables computed on a test set of 482,033 patients; and all six data sheets of a 2026 meta analysis of new onset diabetes risk models, which tabulates the published models including ENDPAC.

OSF: no datasets. Three projects sit exactly on this mission's question, including one on diabetes associated pancreatic cancer signatures, and their file storage is empty. One variables document was kept; it defines diabetes status including new onset within 3 years.

PhysioNet open tier: one genuinely open diabetes related set, CGMacros, exists; its data dictionaries were kept and its main archive (657 MB) was not downloaded on size alone. For pancreatic cancer, nothing is openly downloadable there. The well known hospital sets are credentialed and out of scope.

CDC and NCHS through data.cdc.gov: two plain CSV files, the Diabetes State Burden mortality file (10,920 rows) and provisional diabetes death counts (226 rows). CDC WONDER and the Diabetes Surveillance Atlas are query interfaces, not downloads, so nothing was taken from them.

PMC supplementary files: the ENDPAC paper has exactly one supplement (its glycemic definition table and score algorithm figures), the New Onset Diabetes cohort design paper has none at all, and two later Chari group papers have one each. All three existing files are identified by name and size in the provenance document but could NOT be downloaded by script: PMC serves them behind a proof of work challenge page. They remain the one known gap in this harvest, and closing it needs a live browser session, not an application or an email.

## Tree 3. GitHub and Kaggle: provenance audit

24 candidates audited, 3 passed, 21 rejected by name in PROVENANCE_C.md. All Kaggle items were audited on paper only because Kaggle downloads require a login.

Passed and downloaded, all from GitHub:

1. The Debernardi 2020 urinary biomarker dataset (PLoS Medicine): 590 rows by 14 columns, diagnosis counts matching the paper exactly (183 control, 208 benign, 199 pancreatic cancer). This is a genuine, citable early detection dataset, usable now.
2. The UCI diabetes hospital dataset via a GitHub mirror that documents itself as byte identical to the UCI release: 101,766 rows. Diabetes encounters only, no pancreatic outcome; methods material.
3. A TCGA pancreatic cancer expression and clinical table via the pdacR lineage: measured 130 rows by 3,032 columns in the shipped file. Its own package listing claims 178 rows; the file itself says 130, and 130 is what this catalogue records.

Rejected highlights, because the rejections are the point of an audit: a 50,000 row "pancreatic cancer" file sold on Kaggle as real world data with no source named (no such cohort exists; the largest real one here is a few hundred patients); a 100,000 row diabetes prediction file that a 2026 journal investigation found failed every provenance test; a TCGA RNA sequencing file whose pancreatic class contains zero pancreatic samples; and multiple unlicensed mirrors of datasets that passed cleanly through properly licensed routes.

## What this harvest can now answer

Expression and survival questions across 9 independent-ish pancreatic cohorts instead of one. Diabetes status joined to tumour expression and survival in GSE79668. Islet biology in type 2 diabetes across 6 sets. Population level diabetes timing among pancreatic cancer cases from the Czech deposit. Early detection modelling practice on the Debernardi urinary biomarker data and the figshare diabetes stage material. None of it cost anything, and none of it needed anyone's permission.

## Honest limits

The three PMC supplement files are identified but not downloaded (browser only route). OSF projects on this exact topic hold no files. PhysioNet holds nothing open for pancreatic cancer. Two GEO cohorts overlap each other and two islet sets likely share donors, all flagged where they sit. And the standing truth from the earlier catalogue still holds: no free source, harvested or not, contains the long prediagnostic weight and glucose trajectories with later cancer outcomes that a true ENDPAC validation requires.
