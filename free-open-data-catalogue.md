# Free Open Data Catalogue

Pancreas Mission: Pancreatic Cancer and Diabetes
Verified December 14, 2026, from official source pages only

## How to read this catalogue

Free only. Fee routes such as UK Biobank individual level access and All of Us are parked and are not in this catalogue, except where their published summary statistics have been released openly by someone else. Those summary statistics are a different thing from the gated individual level data, and each entry says which one it is.

Every entry gives the official name, the official URL copied from a search result, the exact access terms in one line, what question the source can answer, what it cannot answer, and realistic case counts where they are knowable. Counts taken from a paper or a release page are stated as such. Counts that are reasoned estimates are labelled ESTIMATE. No source in this catalogue can, on its own, validate the ENDPAC early detection protocol in Section 1 of the early detection package. That protocol needs longitudinal weight, glucose and HbA1c trajectories on the same people, with cancer outcomes after new onset diabetes. No free download holds that. What the free sources can do now is genetics, tumour biology, population rates, mortality patterns, and methods work. The entries below are honest about that split.

No cure claims are made here, and no accuracy is promised for any model.

## Ranking: the strongest three sources for studying now

1. GWAS summary statistics, taken together through the GWAS Catalog, Pan UK Biobank and FinnGen. Reason: they are true free downloads, they are large, and they can test right now whether genetic liability to type 2 diabetes, fasting glucose, fasting insulin and body mass are causally related to pancreatic cancer, using Mendelian randomization and genetic correlation, with no individual level data needed.
2. TCGA pancreatic adenocarcinoma through the Genomic Data Commons, open tier. Reason: it is the strongest free tumour biology source, with open somatic mutation, copy number, expression, methylation and clinical data on real pancreatic cancers, usable now for subtype, biomarker and pathway work.
3. NHANES, continuous cycles plus the public use linked mortality files. Reason: it is the only free download here with measured glucose, HbA1c, weight history, smoking, medications and cancer history on the same surveyed people, so it is the closest free test bed for ENDPAC style variables, even though its pancreatic cancer case count is far too small to validate ENDPAC.

## 1. NHANES

Official name: National Health and Nutrition Examination Survey (NHANES), National Center for Health Statistics (NCHS), Centers for Disease Control and Prevention (CDC)

Official URL: https://wwwn.cdc.gov/nchs/nhanes/search/datapage.aspx?Cycle=2021-2023

Also verified: the public use linked mortality files index at https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/

Access terms in one line: Free direct download, no registration, for the survey files and for the public use linked mortality files; detailed cause of death, exact dates and geography are restricted use and are available only through the NCHS Research Data Center after proposal approval.

What it holds, verified on the official cycle page: continuous two year cycles, with files grouped as demographics, dietary, examination, laboratory and questionnaire. The August 2021 to August 2023 cycle page lists, among many others, Body Measures, Diabetes questionnaire, Glycohemoglobin (the HbA1c laboratory file, code GHB), Plasma Fasting Glucose (code GLU), Insulin, Medical Conditions (code MCQ, which carries self reported cancer history, including cancer type), Prescription Medications, and Weight History (code WHQ). Earlier cycles carry the same families under cycle specific file names. Smoking, alcohol, pancreatitis related items and diabetes age at first diagnosis appear in the questionnaire files, for example the diabetes file records age when first told of diabetes.

Public use linked mortality files, verified: NCHS has linked NHANES 1999 to 2018 and NHANES III to the National Death Index, with follow up through December 31, 2019 in the current public release. The public use version gives vital status and a limited, perturbed set of cause and timing information. NCHS states plainly that the restricted use versions were made available only through the NCHS Research Data Center, and that public use files were subjected to data perturbation to reduce reidentification risk, including perturbation of cause of death and follow up time for selected records. Detailed underlying and multiple cause of death, exact date of death, and state or county geography therefore need the Research Data Center route, which is a proposal, review and agreement process, not a download.

What it CAN answer: population level questions about diabetes in the United States using measured, not only self reported, glucose and HbA1c; how weight history, smoking and medication use sit alongside diabetes; diabetes prevalence and control by age, sex and other survey variables; and all cause and broad cause mortality after the survey examination using the linked mortality files. It can be used to test whether ENDPAC style variables can be built at all from survey data, and to check variable definitions and missing data behaviour.

What it CANNOT answer: it cannot validate ENDPAC, and it cannot study new onset diabetes followed forward to a pancreatic cancer diagnosis. NHANES is a cross sectional survey at examination, not a longitudinal clinical record. There are no repeated clinic weights and glucose values over the 24 months before and 36 months after onset that the protocol requires. Cancer is self reported history at interview, so it captures survivors, not incident cancers, and pancreatic cancer has very poor survival, so survivors are rare.

Realistic case counts: diabetes cases are plentiful, in the thousands across pooled cycles. Pancreatic cancer cases are not. A published analysis of NHANES 2003 to 2018 in 20,316 adults with urinary measurements stated that Bayesian methods were used for pancreatic cancer because of the small number of cases. ESTIMATE: pooled across many continuous cycles, self reported pancreatic cancer in NHANES is likely in the tens of cases, plausibly under 100 in total, and in single cycles it can be in single figures. That is an estimate based on the published small case warnings and on how rare surviving pancreatic cancer is; it is not a count published by CDC. Any analysis treating NHANES pancreatic cancer counts as a powered cancer cohort would be wrong.

## 2. Pan UK Biobank GWAS summary statistics (Neale lab and Broad Institute)

Official name: Pan UK Biobank, also written Pan UKBB or Pan UKB: pan ancestry genome wide association study summary statistics from UK Biobank

Official URL: https://pan.ukbb.broadinstitute.org

Downloads page as cited in the literature and in the terms mirror: https://pan.ukbb.broadinstitute.org/downloads

Access terms in one line: Free download with no application and no fee; the results are released under Creative Commons Attribution 4.0 (CC BY 4.0), with attribution to Pan UKB and to UK Biobank requested, and with a note that UK Biobank itself may restrict some uses.

What it holds, verified: genome wide association analyses of 7,221 phenotypes across 6 continental ancestry groups in UK Biobank, spanning 16,119 genome wide association studies in the AWS open data listing, and 16,131 in the first release note. The European ancestry group is the largest, at 420,531 people with 7,200 phenotypes in the first release table. Phenotypes include ICD 10 based disease definitions, biomarkers, prescriptions and continuous measures, so type 2 diabetes, diabetes related biomarkers such as glucose and HbA1c traits where analysed, and malignant neoplasm of pancreas are all in scope of the phenotype list. The exact case count for any one phenotype is in the phenotype manifest, which is itself a free download, and must be read phenotype by phenotype rather than assumed.

Important distinction: this is summary statistics only. It does not reopen UK Biobank individual level access, which remains fee based and application based and is parked under the mission rules.

What it CAN answer: whether common genetic variants associated with type 2 diabetes, glycaemic traits and body mass also associate with pancreatic cancer; genetic correlation between diabetes traits and pancreatic cancer; and Mendelian randomization tests of diabetes related exposures on pancreatic cancer risk, especially when combined with FinnGen and PanScan or PanC4 summary statistics for more pancreatic cancer cases.

What it CANNOT answer: anything about trajectories, timing, new onset diabetes, weight change or glucose change in an individual. Summary statistics have no person level time order, so they cannot build or validate ENDPAC.

Realistic case counts: total UK Biobank participants in the analysis are about 500,000 across ancestries, with 420,531 in the European group. Pancreatic cancer cases inside UK Biobank are a small subset of that total. No exact pancreatic cancer case count is stated on the pages verified here, so none is claimed; read it from the phenotype manifest before any analysis. Type 2 diabetes cases in UK Biobank are in the tens of thousands by ICD and self report definitions in analyses of this size, but that figure is also definition dependent and should be taken from the manifest for the exact phenotype code used.

## 3. GWAS Catalog summary statistics (NHGRI and EMBL EBI)

Official name: NHGRI EBI GWAS Catalog, European Bioinformatics Institute (EMBL EBI)

Official URL: https://www.ebi.ac.uk/gwas/

Downloads: https://www.ebi.ac.uk/gwas/downloads

Summary statistics documentation: https://www.ebi.ac.uk/gwas/docs/methods/summary-statistics/

Access terms in one line: Free download, no registration for searching and downloading; summary statistics submitted after March 2021 are under CC0 unless otherwise stated on the study page, and earlier files are under the standard EMBL EBI terms of use.

What it holds, verified: a curated catalogue of published genome wide association studies, with full summary statistics hosted on the EBI FTP site where authors have made them freely available. The Catalog documentation states that hosted summary statistics must be freely available, not only by request or behind a password, and that files are reachable from study and publication pages and from the summary statistics download tables. Not every published study has full summary statistics in the Catalog; availability is per study and is flagged on the study page.

Largest usable studies found for this mission:

Type 2 diabetes: Mahajan and colleagues, 2022, the DIAMANTE consortium meta analysis, distributed through the DIAGRAM consortium and indexed in the GWAS Catalog. Verified sample size: 180,834 people with type 2 diabetes and 1,159,055 controls, total 1,339,889, with 48.9 percent of participants of non European descent. This is the largest broadly usable type 2 diabetes summary statistics set named here.

Pancreatic cancer: the PanScan and PanC4 consortia studies. Verified figures from the published analyses that used them: PanScan I, II and III combined at 5,090 cases and 8,733 controls in one Mendelian randomization analysis, and PanC4 at 4,163 cases and 3,792 controls in the same analysis; other published combinations of PanScan and PanC4 report totals in the region of 7,000 to 9,925 cases with similar control numbers, depending on which phases and ancestry filters are included. Note honestly: the underlying PanScan and PanC4 individual level genotype data sit in dbGaP under controlled access. What is freely usable is the published summary statistics where deposited, for example in the GWAS Catalog, and the summary level results used in published Mendelian randomization work. If a specific PanScan or PanC4 file in the Catalog is marked as available on request only, treat that file as not open and use a deposited copy or another consortium release instead.

What it CAN answer: the same genetics questions as Pan UK Biobank, but across many cohorts and ancestries, and with the largest diabetes numbers available anywhere free. It is the natural first stop for building polygenic scores, running Mendelian randomization between diabetes traits and pancreatic cancer, and checking replication of any genetic signal across studies.

What it CANNOT answer: trajectories, new onset timing, clinical prediction in individuals, and any question needing linked clinical records. It also cannot guarantee a given study file is present; each accession must be checked.

Realistic case counts: as above, 180,834 type 2 diabetes cases for Mahajan 2022, and roughly 5,000 to 10,000 pancreatic cancer cases across the PanScan and PanC4 family depending on the combination used. Pancreatic cancer genetics is case limited everywhere; that is a property of the disease, not of this catalogue.

## 4. FinnGen public summary results

Official name: FinnGen, public summary results releases (Data Freeze releases, DF and R series)

Official URL: https://www.finngen.fi/en/access_results

Endpoint definitions browser (Risteys): https://r10.risteys.finngen.fi/endpoints/C3_PANCREAS

Access terms in one line: Summary statistics are free of charge and may be freely used by the scientific community and other interested parties, but downloading requires filling in a short online form, after which download instructions are sent by email; browsing results in the release browser needs no form.

What it holds, verified: FinnGen states that Data Freeze 13 was released in June 2026, with 2,755 disease endpoints, browsable at the release browser, and that summary statistics can be downloaded from Google Cloud storage free of charge after the form step above. The earlier full cohort release, R12, covered 500,348 individuals, 282,064 female and 218,284 male, with 2,502 health endpoints and over 21 million variants. Results are public after a one year embargo on partner releases. Individual level data are not part of this public release; FinnGen directs those requests to the Finnish Biobank Cooperative portal, which is a separate governed route and is not free open data.

Endpoints for this mission, verified: malignant neoplasm of pancreas exists as endpoint C3_PANCREAS, defined from the cancer registry, cause of death registry and hospital records using ICD 10 code C25 and the corresponding ICD 9 and ICD 8 codes, with related narrower endpoints for pancreatic adenocarcinoma and for neuroendocrine pancreatic tumours. Type 2 diabetes endpoints exist in the same endpoint system, defined from hospital, medication reimbursement and purchase registers; the exact endpoint code and definition for the release in use should be read in Risteys for that release, because definitions are revised between freezes.

Realistic case counts, verified for an older release so the scale is honest: in the R10 Risteys entry, C3_PANCREAS had 1,626 individuals in a FinnGen population of 429,209, mean age at first event 70.02 years. Later releases with about 500,000 people will have more cases, in the low thousands, but the exact DF13 count must be read from the DF13 Risteys or browser entry before use and is not claimed here. Type 2 diabetes cases in FinnGen are in the tens of thousands at this cohort size, definition dependent.

What it CAN answer: genetic association, genetic correlation and Mendelian randomization for pancreatic cancer and for type 2 diabetes in a large, register based Finnish population, with unusually clean endpoint definitions that are published in full. The FinnGen plus Pan UKBB meta analysis results for 867 phenotypes, noted on the access page, are also public and browsable.

What it CANNOT answer: clinical trajectories in individuals, new onset diabetes timing at the person level, and anything outside summary level genetics. Finland is a population isolate, which is a strength for some genetic questions and a limit on generalising effect sizes to other populations.

## 5. TCGA pancreatic adenocarcinoma via the Genomic Data Commons

Official name: The Cancer Genome Atlas, Pancreatic Adenocarcinoma project (TCGA PAAD), through the National Cancer Institute Genomic Data Commons (GDC)

Official URL: https://portal.gdc.cancer.gov/projects/TCGA-PAAD

Controlled access process, official: https://gdc.cancer.gov/access-data/obtaining-access-controlled-data

Access terms in one line: Mixed, and the split matters: open access files download freely with no login, while controlled access files require an NIH eRA Commons account and dbGaP authorisation approved by an NIH Data Access Committee.

What is open, verified from the GDC project and case pages and from GDC policy pages: most clinical data, all biospecimen data, and high level genomic data that is not individually identifiable. In practice for TCGA PAAD that means somatic mutation calls in aggregated and masked formats, gene level copy number, gene expression quantification, DNA methylation summaries, microRNA quantification, diagnostic slides, and clinical and follow up data. Individual files on the portal are labelled open or controlled, file by file, and the open label is visible before any download.

What is controlled, verified: germline variant data, raw sequencing data such as unaligned and aligned reads that could carry germline information, raw genotyping array files, and other individually identifiable genomic data. GDC states that a principal investigator must first hold an eRA Commons account and then obtain dbGaP authorisation, and may then grant access to lab members. There is no way around that gate within the rules, and this catalogue does not suggest one.

Realistic case counts, verified: the GDC project page for TCGA PAAD lists 185 cases and 12,960 files. The original TCGA pancreatic ductal adenocarcinoma paper profiled 150 tumour specimens in depth. So the honest working number is about 150 to 185 pancreatic adenocarcinoma cases, which is small, heavily selected for resectable disease, and not a population sample.

What it CAN answer: tumour biology questions that no other free source here can touch: which genes are somatically mutated and how often (KRAS, TP53, SMAD4, CDKN2A are the classic drivers), molecular subtypes, expression and methylation patterns, and how those relate to the limited clinical data held. It can support biomarker candidate work and can be combined with DepMap cell line data.

What it CANNOT answer: early detection in new onset diabetes. These are tumours sampled at surgery, mostly from people already diagnosed, with no prediagnostic diabetes trajectory. It also cannot answer germline risk questions from the open tier, because germline data are controlled.

## 6. CDC WONDER Multiple Cause of Death

Official name: CDC WONDER (Wide ranging Online Data for Epidemiologic Research), Multiple Cause of Death data, National Center for Health Statistics

Official URL: https://wonder.cdc.gov/wonder/help/mcd.html

Access terms in one line: Free online query, no account, after agreeing to the data use conditions shown on the query page; results are aggregate tables only, not downloadable individual records.

What it holds, verified: United States death certificate data, queryable by year, age group, sex, race and ethnicity, state and county, underlying cause of death and multiple causes of death, using ICD 10 codes. The 1999 to 2020 database help page states the data are county level national mortality and population data for 1999 to 2020, with later and provisional databases covering more recent years.

What it CAN answer for this mission: how many deaths had pancreatic cancer (ICD 10 C25) as underlying cause and diabetes (ICD 10 E10 to E14) mentioned anywhere on the certificate, by year, age group, sex and place; the reverse pattern as well; and how those counts and age adjusted rates have moved over time. That is a real, studyable now question about how often the two diseases are recorded together at death, nationally.

What it CANNOT answer: anything about the order of events in a life. A death certificate does not show when diabetes began, whether it was new onset, or what weight and glucose did before death, so it cannot test the early detection hypothesis. It also cannot give individual trajectories of any kind.

Limits, verified: statistics representing one to nine deaths are suppressed, and totals that would reveal a suppressed cell are also suppressed. Rates based on small numbers are flagged unreliable. Fine breakdowns, for example pancreatic cancer deaths with a diabetes mention in a small county in a single year in one age group, will mostly return suppressed cells. Work at national or large state level, pooled across years.

Realistic case counts: pancreatic cancer deaths in the United States are in the tens of thousands per year nationally, so national level queries by year, sex and broad age group are well populated and not suppression limited. No single precomputed count is claimed here; the counts come from running the query.

## 7. SEER research data

Official name: Surveillance, Epidemiology, and End Results (SEER) Program, National Cancer Institute

Official URL: https://SEer.cancer.gov/data

How to request access, official: https://SEer.cancer.gov/data/access.html

Access terms in one line: Free of charge, but not a plain download: record level SEER Research Data require registration with a valid email address and acknowledgement of the SEER Research Data Use Agreement, while SEER Research Plus requires authentication with an eRA Commons or HHS account; aggregate published rates and statistics are open to read without any agreement.

The current process, verified on the official pages dated by SEER in 2025 and 2026: there are two data products for incidence data 1975 to 2023. SEER Research Data excludes geography, month of diagnosis and some demographic fields, and is open to any user with a valid email address who completes the registration form and the required agreements and then receives a SEER*Stat account. No institution is required for the Research Data product; SEER states explicitly that people who cannot obtain an eRA Commons account, or who are requesting the data for personal use, can register for Research Data instead. SEER Research Plus includes geography and month of diagnosis and requires an eRA Commons or HHS account. Specialised databases require Research Plus first plus a further reviewed application for each database. SEER states requests are processed within two business days, and that there is no charge.

SEER*Prep and SEER*Stat, verified: SEER*Stat is the free software through which the data are accessed and analysed. SEER*Prep is free software that converts user supplied text registry data into SEER*Stat database format. Neither tool makes the underlying record level data open; they are the access mechanism after the agreement step.

Aggregate rates, the open part: SEER publishes incidence and mortality rates, survival statistics and prevalence tables openly on its website, and the United States Cancer Statistics public use database, built from CDC NPCR and SEER registries, is accessed through SEER*Stat after obtaining SEER Research Plus access plus a separate request form, as the CDC access page states. So the honest split is: published aggregate rates and tables, open now; record level data, free but agreement gated; United States Cancer Statistics record level public use data, gated behind Research Plus plus its own form.

What it CAN answer: pancreatic cancer incidence, stage at diagnosis, histology and survival at population scale in the SEER registry areas, by age, sex, race and ethnicity and year, over decades. This is the best free route, after the agreement, to stage shift questions: whether pancreatic cancers are being found earlier over time, and in whom.

What it CANNOT answer: the diabetes side of the mission. SEER cancer records do not carry diabetes onset dates, weight or glucose trajectories, or diabetes medication history, so SEER alone cannot link new onset diabetes to later pancreatic cancer at the person level. SEER Medicare linked data exist as specialised databases, but those are further gated and are not free open data in the sense of this catalogue.

Realistic case counts, verified from a published SEER analysis: a study using the SEER 21 database reported 283,817 pancreatic cancer cases for 2000 to 2018. SEER registry coverage is roughly a third or more of the United States population depending on the registry set used. Case volume is not the limit here; the missing diabetes variables are.

## 8. UCI Machine Learning Repository diabetes hospital dataset

Official name: Diabetes 130 US Hospitals for Years 1999 to 2008, UCI Machine Learning Repository, dataset 296

Official URL: https://archive.ics.uci.edu/dataset/296/diabetes

Access terms in one line: Free direct download under a Creative Commons Attribution 4.0 International licence (CC BY 4.0), no registration.

What it holds, verified: ten years, 1999 to 2008, of clinical care at 130 United States hospitals and integrated delivery networks. The main file, diabetic_data.csv, holds 101,766 hospital encounters for patients with a diabetes diagnosis, with demographics, admission and discharge information, diagnoses, laboratory related fields, diabetes medications and other medications, number of procedures and visits, length of stay, and whether the patient was readmitted, with the published research focus on readmission within 30 days of discharge.

What it CAN answer: diabetes methods work only. It is a good free test bed for building and checking data cleaning, missing data handling, encoding of diagnosis and medication fields, and readmission prediction pipelines. Pipeline code proven here can be reused when real early detection data arrive.

What it CANNOT answer: any pancreatic cancer question. There are no cancer outcomes in this dataset, no pancreatic cancer diagnosis outcome, no cancer follow up, and no longitudinal glucose and weight trajectory designed around diabetes onset. Diagnosis fields are hospital encounter codes from 1999 to 2008 and were not collected to identify pancreatic cancer as an outcome. Using it to claim anything about pancreatic cancer detection would be a category error, and this catalogue flags it as methods only for that reason.

Realistic case counts: 101,766 encounters, not 101,766 distinct patients, and zero usable pancreatic cancer outcome cases.

## 9. DepMap and PRISM (Broad Institute)

Official name: Cancer Dependency Map (DepMap) Portal, Broad Institute, including the PRISM drug repurposing screens

Official URL: https://depmap.org/portal/

Access terms in one line: Free open access download from the portal data pages, with DepMap Public releases described as CC BY 4.0 in the release documentation; some integrated third party datasets hosted in the portal keep their own terms, which are stated on the download page for each dataset.

What it holds, verified from the portal and its dataset documentation: cancer cell line data at scale, released on a regular cycle, including genome wide CRISPR knockout gene effect scores, RNA interference screens (DEMETER2, from Project Achilles and other screens), gene expression, mutation and copy number data, and drug sensitivity screens. The PRISM Repurposing Primary Screen covers 6,790 compounds screened across roughly 446 to 898 cell lines depending on the screen wave, and the Secondary Screen covers 1,482 compounds across roughly 448 to 724 cell lines with eight point dose response. Other hosted drug screens include Sanger GDSC and CTRP data, each under its own release notes.

Realistic pancreatic cancer counts: pancreatic lineage cell lines in DepMap number roughly one hundred. A secondary summary built on the DepMap Public 26Q3 release reports 98 pancreatic ductal adenocarcinoma models with RNA data and CRISPR knockout screens in 71 pancreatic ductal adenocarcinoma lines; a separate DepMap based count reports 101 pancreatic cancer lines sequenced, 49 of them carrying a counted KRAS mutation. These counts move with each release, so treat them as release specific, in the region of 70 to 100 pancreatic lines depending on the data type, and confirm the exact list with the portal Cell Line Selector filtered to the pancreas lineage before any analysis.

What it CAN answer: which genes pancreatic cancer cell lines depend on to survive, which compounds kill which pancreatic lines in PRISM and the other screens, and what molecular features predict that response. Combined with TCGA, it can nominate drug and target hypotheses for laboratory testing, which fits the mission order of AI first, testing second. Note the mission natural sources first rule governs intervention work; DepMap and PRISM results are hypothesis generation, not treatment advice.

What it CANNOT answer: anything about patients, early detection, diabetes onset, or population risk. Cell lines are not people, they carry no diabetes history, and drug response in a dish does not establish benefit in a person.

## 10. OpenGWAS (IEU, University of Bristol): added, with a registration warning

Official name: IEU OpenGWAS, MRC Integrative Epidemiology Unit, University of Bristol

Official URL: https://api.opengwas.io/api/

Access terms in one line: Free of charge with a free allowance, but NOT signup free: most API endpoints require a JSON Web Token obtained by signing in and generating a token, valid for 14 days, so this source fails a strict no signup test even though it costs nothing.

What it holds, verified: over 50,000 curated, quality controlled and harmonised complete GWAS summary datasets, queryable through the API and through the TwoSampleMR and related R packages, built for Mendelian randomization. It includes diabetes, glycaemic trait and pancreatic cancer datasets drawn from the same consortia described above.

What it CAN answer: the fastest route to two sample Mendelian randomization between diabetes related exposures and pancreatic cancer, because the harmonisation and instrument selection tooling is built in.

What it CANNOT answer: anything beyond summary level genetics, and nothing at all without first creating an account and a token. It is included because it is genuinely free and stronger for Mendelian randomization workflow than manual file handling, and it is flagged plainly for its signup gate so nobody mistakes it for an anonymous download.

## 11. IHME Global Burden of Disease results and the Global Health Data Exchange: added, with a registration warning

Official name: Global Burden of Disease (GBD) 2023 results, Institute for Health Metrics and Evaluation (IHME), through the GBD Results tool and the Global Health Data Exchange (GHDx)

Official URL: https://www.healthdata.org/data-tools-practices/interactive-visuals/gbd-results

Tool: https://vizhub.healthdata.org/gbd-results/

Access terms in one line: Freely available for non commercial use, but IHME requires all users to create an account in order to search and download GBD data, so this source is free of charge and registration gated.

What it holds, verified: modelled estimates of incidence, prevalence, deaths and disability for hundreds of diseases, including pancreatic cancer and diabetes, by country, year, age and sex, from 1990 to 2023 in GBD 2023, downloadable as CSV files from the results tool, with some prepackaged files in GHDx.

What it CAN answer: global and country level burden comparisons and trends, and a sanity check on United States focused sources. It is useful background for framing the size of the problem in each country.

What it CANNOT answer: anything at the person level, and nothing about new onset diabetes as a cancer signal. GBD numbers are modelled estimates, not observed patient records, and must be described as estimates wherever they are used.

## 12. Gene Expression Omnibus (GEO) pancreatic cancer expression datasets: added

Official name: Gene Expression Omnibus (GEO), National Center for Biotechnology Information (NCBI)

Example verified series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE21163

Access terms in one line: Free download of processed data and series files for public series, no registration; note that some newer human series place raw patient sequence data in dbGaP under controlled access and release only processed files openly in GEO.

What it holds, verified from series records: thousands of deposited expression studies, including many pancreatic cancer series. The example verified here, GSE21163, public since April 2, 2010, holds expression data from 6 pancreatic cancer cell lines compared with the non neoplastic pancreatic cell line HPDE, 22 samples, with downloadable series matrix and raw files. A 2025 example, GSE293661, holds long read RNA sequencing of 10 pancreatic cancer cell lines, 20 samples, with processed quantification files downloadable from the series record. Sample counts per series are small; the value is in combining many series carefully, with batch effects handled honestly.

What it CAN answer: expression differences between pancreatic tumour or cell line samples and comparison pancreas tissue, candidate biomarker and pathway work, and independent checking of expression signals first seen in TCGA.

What it CANNOT answer: population risk, diabetes trajectories, and early detection performance. Most series are small, use different platforms, and were collected for their own study questions, so pooled results need careful harmonisation and should be reported as exploratory.

## What is NOT free and open, stated plainly

UK Biobank individual level data: fee based, application based. Parked.
All of Us individual level and Workbench data: registration, training and tiered access. Parked.
PanScan and PanC4 individual level genotypes in dbGaP: controlled access. Only their published summary statistics are open.
TCGA germline and raw sequencing data in the GDC: controlled access through dbGaP, as detailed in entry 5.
NHANES restricted use linked mortality files and restricted geography or date variables: Research Data Center proposal route only, as detailed in entry 1.
SEER Research Plus, specialised SEER databases, and the United States Cancer Statistics public use record level database: free of charge but authentication and agreement gated beyond the basic SEER Research Data agreement, as detailed in entry 7.
FinnGen individual level data: not in the public release at all.

## Suggested order of work with this catalogue

1. Genetics first, because it is fully downloadable today: Mendelian randomization and genetic correlation between type 2 diabetes, fasting glucose, fasting insulin, body mass and pancreatic cancer, using GWAS Catalog and DIAGRAM summary statistics for diabetes, PanScan and PanC4 family summary statistics plus FinnGen and Pan UK Biobank for pancreatic cancer, with OpenGWAS tooling if a free account is acceptable.
2. Population patterns in parallel: CDC WONDER for pancreatic cancer deaths with diabetes mentioned, and SEER published rates for incidence and stage, moving to SEER Research Data under its agreement if record level stage work is wanted.
3. Tumour biology in parallel: TCGA PAAD open tier plus DepMap and PRISM for subtype, dependency and compound hypotheses, with GEO series as expression checks.
4. Methods readiness: build and test the ENDPAC variable pipeline on NHANES variables and on the UCI hospital dataset, labelled as methods work only, so the pipeline is proven before any governed longitudinal data arrive.

Verified December 14, 2026. All URLs above were taken from search results for the official source pages during this verification pass. Counts labelled ESTIMATE are estimates and are not published figures.
