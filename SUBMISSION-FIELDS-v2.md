# bioRxiv submission fields, version 2, pre filled

Pancreas Mission manuscript, version 2. Prepared December 17, 2026, from MANUSCRIPT-v2.md and the mission record. Nothing in this file has been submitted anywhere. A bioRxiv submission of version 1 was parked awaiting a login step; this file does not touch it. Every value below is copied or grounded as noted; anything that could not be grounded is listed under Gaps at the end and flagged in place, never invented.

**Manuscript file:** MANUSCRIPT-v2.pdf in this folder, 32 pages, US Letter.

---

## Title

Pancreatic cancer and diabetes in public data alone: a verified early detection benchmark, a bounded biomarker panel, a national timing count, and a null inclusive map of the shared biology

## Abstract (exact text from the manuscript)

Pancreatic cancer is usually found after it has spread, and new onset diabetes is one of the few measurable signals that can precede it, because pancreatic cancer can cause diabetes one to three years before the cancer itself is found. The best established score for reading that signal, ENDPAC, reached an area under the curve (AUC) of only 0.72 to 0.75 in later outside validations. This paper reports a programme of analyses run entirely on freely posted public data, with every hypothesis fixed in advance where stated, every headline number independently recomputed before reporting, and every null carried in full.

Genetic liability to type 2 diabetes showed no detectable effect on pancreatic cancer risk in a two sample Mendelian randomization analysis (odds ratio 1.03, 95 percent interval 0.95 to 1.12, p 0.50, 250 instruments); the reverse direction remains unanswered on all openly downloadable data. In open TCGA pancreatic tumour data, only 16 of 172 cases (9.3 percent) carried a mutation in any of 23 predeclared diabetes pathway genes, no gene's expression was associated with survival after correction, and the clinical records contained no diabetes status at all. A pooled analysis of 51,089 NHANES respondents found exactly 15 self reported pancreatic cancer cases, settling that survey data of that design cannot validate an early detection model. The published ENDPAC score was implemented in code, then verified element by element against the primary source supplement of Sharma and coauthors (2018): of 24 definitional elements, 11 agreed, 5 discrepancies were corrected, and 1 category the supplement leaves unscored is documented rather than filled by invention. A four marker urinary biomarker panel, honestly evaluated by nested cross validation on 590 real patients, separated pancreatic cancer from non cancer at AUC 0.866 (0.835 to 0.895), falling to 0.822 on age matched subsets and to 0.733 against benign pancreatic disease on matched subsets, with early stage sensitivity unestimable on the available counts. A complete national count from Czechia (2,547 cases diagnosed in 2022) bounds the new onset route: 319 cases (12.52 percent, broad diabetes definition) had new onset diabetes within 3 years before diagnosis, so about 875 of every 1,000 cases sit outside the reach of any strategy built on that signal. A cross disease expression atlas found six pathway genes moving in the same direction in cancerous pancreas and diabetic islets, but a dedicated falsification study showed most of that pattern is cell composition rather than regulation; one gene, SLC2A2, keeps a composition adjusted effect on both sides and a composition adjusted association with HbA1c in donor islets (partial correlation minus 0.342, p 0.0025), while its survival association is null (pooled hazard ratio 0.94, p 0.156). A single cohort gene lead, GCGR, did not replicate across ten cohorts (pooled hazard ratio 1.02, p 0.78). One additional gene, ABCC8, carries a survival association that survived correction (pooled hazard ratio 0.893, p 0.0057, corrected q 0.034) and then survived a falsification battery only in weakened form. A final single cell wave then asked whether the two surviving candidates are lower inside the cells themselves, where cell composition cannot manufacture the answer. Inside malignant and tumour ductal cells, both are: pooled across three datasets at donor level (68 tumour versus 34 normal donor level pseudobulks), SLC2A2 is lower by a median difference of minus 4.29 log2 CPM (p 1.1 times 10 to the minus 8, corrected p 2.5 times 10 to the minus 7) and ABCC8 by minus 2.95 log2 CPM (p 1.0 times 10 to the minus 6, corrected p 1.2 times 10 to the minus 5), so neither bulk cancer signal is a pure composition artifact. That gave SLC2A2 a third independent supporting line, alongside its composition adjusted atlas effects and its composition adjusted HbA1c association, while its survival association remains null. Inside beta cells the smaller datasets could not answer the question: SLC2A2 leaned lower in every islet dataset tested but did not survive correction, and the pooled primary analysis (5 diabetic versus 6 control donors) was arithmetically incapable of confirming any gene after correction across 23 genes. In a 48 donor single cell islet atlas, the within beta cell test that smaller datasets could not power confirms lower SLC2A2 in type 2 diabetes (Hedges g minus 1.35, corrected p 0.00114) and returns a powered null for ABCC8 (g plus 0.096, corrected p 0.819), so SLC2A2 now carries four independent supporting lines and ABCC8's bulk diabetes effect stands as composition. The strongest single gene signal in that atlas is HNF1A, lower in diabetic beta cells at g minus 2.18 (corrected p 0.00017). Across all islet cell types, the diabetes signal in the 23 gene set lives in beta cells only: SLC2A2 expression is confined to beta cells (10,090 counts, against 227 or fewer in every other type) and its lowering appears only there, and HNF1A, though broadly expressed, moves in no other cell type. On mechanism, copy number loss is closed for SLC2A2 in tumours, SLC2A2 falls together with the pancreatic identity programme (PDX1 rho 0.524 in TCGA), and promoter region methylation is associated with its expression with the qualification that the signal is shore led and its island only sensitivity points the other way. By tumour subtype, SLC2A2 is lower in basal like tumours (corrected significant in TCGA at p 0.0102, q 0.0305, in GSE71729 at q 0.00318, and in GSE62165 at q 1.55e-4), the identity score is lower in basal like tumours in all 8 testable cohorts and significant in 4, and the identity score's pooled survival association is null (hazard ratio 0.871 per standard deviation, p 0.118, I squared 69.7 percent, 777 patients), beside SLC2A2's own pooled survival null (hazard ratio 0.942, p 0.156). Two desk tests then closed or bounded the target hypotheses: a DepMap test returned a null that kills the SLC2A2 specific GLUT1 dependency hypothesis on its predeclared criterion, and colocalisation checks in GTEx and in islet eQTL resources are inconclusive or unanswerable because SLC2A2 is not a significant eGene in any of them; the CPTAC protein layer likewise does not confirm GLUT2, which sits below the reliable reach of the public bulk proteome. A screen of 3,921 compounds against the tumour expression signature found 211 significant signature reversals, all of them acting on only one arm of the signature; against the diabetic islet signature it found none. A modelled pathway chaining the verified benchmark, the urinary panel, and the Czech timing window is reported as modelled, not measured, with its validation study sized. No validated improvement in early detection is claimed. What this body of work establishes is a verified benchmark, a set of bounded measurements, and an evidence map in which the remaining open questions are named precisely.

## Subject category

**Cancer Biology**

Why: bioRxiv uses Cancer Biology as its category for this subject; the paper's subject is pancreatic cancer, its detection window, its tumour data, and its outcomes, with diabetes as the signal and the shared biology under study. (Version 1's medRxiv fields used Oncology from the medRxiv list; the bioRxiv list differs.)

## Authors

**Brody H** (name exactly as it appears on the paper)

Affiliation as printed on the paper: BAAL STUDIOS (Pancreas Mission)

Affiliation city: TO CONFIRM FROM ACCOUNT (absent from the manuscript and from every mission file checked)
Affiliation country: TO CONFIRM FROM ACCOUNT (absent from the manuscript and from every mission file checked)

## Corresponding author

Name: Brody H
Email: brodyhanabarger@gmail.com

## Funding statement

No funding was received for this work. The work is self directed, carried out under the Pancreas Mission, a public interest research programme of BAAL STUDIOS, and no one was paid. (Grounded in the manuscript, Section 5: "No funding was received for this work, no one was paid, and no dataset custodian was contacted at any point.")

## Competing interests statement

The author declares no competing interests. None are declared anywhere in the manuscript or the mission record, and the work received no funding. Note: the manuscript carries no dedicated competing interests heading; this line is the standard form rendering of that recorded position.

## Ethics and IRB statement

This work analysed only freely posted public data: published summary statistics, open tier repository data, public survey files, public expression cohorts, a published biomarker dataset, and national aggregate counts. All human data were de identified and previously collected by the named consortia, institutes, and research groups. No human subjects were recruited, no new data were collected, no patient or dataset custodian was contacted, and no dataset was accessed by application, agreement, payment, or registration. Human subjects research approval was therefore not required for this work. (Grounded in the manuscript Data statement and Methods Section 2.1.)

## Data availability statement

All datasets used in this work are freely posted in public and are named by accession and source in the companion reproducibility document (REPRODUCIBILITY.md in the publication folder). In summary: type 2 diabetes summary statistics from the DIAMANTE consortium (Mahajan and coauthors, 2022) via the DIAGRAM consortium; pancreatic cancer summary statistics from FinnGen Releases 11 and 12, endpoint C3_PANCREAS_EXALLC; TCGA Pancreatic Adenocarcinoma (TCGA PAAD) open tier data, NCI Genomic Data Commons Data Release 46.0, including its copy number segment files and Illumina Human Methylation 450 beta values; NHANES cycles 2011 to 2012 through August 2021 to August 2023 and public use linked mortality files, from the CDC; Gene Expression Omnibus series GSE71729, GSE62452, GSE57495, GSE21501, GSE28735, GSE78229, GSE85916, GSE79668, GSE183795, GSE62165, GSE15471, GSE16515, GSE25724, GSE38642, GSE41762, GSE76894, and GSE50398, plus ArrayExpress E MTAB 5060; the Debernardi 2020 urinary biomarker dataset (590 patients) as posted publicly; national counts from the Institute of Health Information and Statistics of the Czech Republic (ÚZIS), Zenodo record 21802739; DepMap Public 24Q4 and PRISM Repurposing Public 24Q2 from the DepMap figshare deposits (DepMap 24Q4 CRISPR gene effect and CCLE expression via the figshare mirror, article 27993248); LINCS L1000 chemical perturbation libraries via Enrichr; the Sharma 2018 supplementary file via PubMed Central article PMC6120785; the single cell and single nucleus series GSE81608, GSE86469, GSE84133, GSE202051, GSE263733, and GSE278688 from the Gene Expression Omnibus, plus ArrayExpress E MTAB 5061 (GSE83139 was downloaded and rejected for carrying no donor identifier, and was not used in any analysis); the CELLxGENE pancreatic islet atlas, collection 58e85c2f-d52e-4c19-8393-b854b84d516e (beta cells only file and integrated all cell types file, downloaded in full); GTEx v8 eQTLs via the eQTL Catalogue, including the islet studies van de Bunt 2015 and PISA and the Atla and coauthors islet resource checked through its posted significant pairs; and processed CPTAC pancreatic cancer proteomics via LinkedOmics. Named exceptions, stated in the manuscript: the PanScan and PanC4 summary statistics are not openly downloadable (they sit in dbGaP) and were not used; the Human Pancreas Analysis Program portal sits behind a data use agreement and Peng and coauthors CRA001160 sits under controlled access, and neither was accessed; and TISCH2 download routes return 404.

## AI assistance transparency statement (exact text from the manuscript, Section 5)

Transparency about how the work was done is part of the mission's founding purpose, and it is stated plainly. The analyses in this paper were designed, executed, and cross checked with the extensive assistance of artificial intelligence systems, working under the author's direction and standing rules: free public data only, hypotheses fixed in advance, every headline number independently recomputed before reporting, and null results published with the same prominence as positive ones. No AI system is an author of this paper, and no AI system takes responsibility for it. The human author takes full responsibility for every claim, every number, and every error in it. The datasets are the work of the consortia, institutes, and research groups named in the Methods, and this programme thanks them for posting their data openly; without that posting, none of this work exists. No funding was received for this work, no one was paid, and no dataset custodian was contacted at any point.

## Licence

CC BY 4.0, entered as the recorded recommendation in RELEASE-CHECKLIST.md step 5 of the publication package. Flagged: the checklist leaves the final licence choice with the author, so this value is to be confirmed at the moment of submission.

## Other declarations bioRxiv asks for

Clinical trial: No. This work reports no trial.
Previously published or posted: Version 1 of this manuscript was submitted to medRxiv and declined at screening on December 17, 2026 as out of scope for that venue; it was never posted. This version has not been submitted or posted anywhere.
Animal subjects: None. Every input is a public human dataset or a public cell line screen dataset; this programme conducted no animal work.
Patient involvement: None. No patients were involved in the design or conduct of this work, and no patient data beyond the public de identified datasets above were used.

---

## Gaps flagged, not invented

1. Affiliation city and country: absent from the manuscript and from the mission files checked (MANUSCRIPT-v2.md, REPRODUCIBILITY.md, RELEASE-CHECKLIST.md, GOAL.md). Marked TO CONFIRM FROM ACCOUNT above.
2. Author name fields: bioRxiv splits author names into given name and family name fields, and its rules require the submitting account to belong to an author. The paper byline is "Brody H" and is reproduced exactly above; how the split fields are filled must match the author account record and is not grounded in the manuscript.
3. Licence: CC BY 4.0 is the recorded recommendation, not a recorded final decision. See the Licence section above.
4. Competing interests: the position (none) is grounded in the record; the manuscript itself has no dedicated competing interests heading, as noted in that section.
