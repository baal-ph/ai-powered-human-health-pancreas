# GEO expression signature study: GSE71729 (Moffitt pancreatic cancer cohort)

Pancreas Mission study. Free public data only. No emails, no signups, no contact with anyone. All numbers below were checked against the result tables saved with the code (see the end of this document).

## What was run

The predeclared 23 gene diabetes set from the mission TCGA study was tested against overall survival in the GSE71729 pancreatic ductal adenocarcinoma cohort (platform GPL20769). The gene set, exactly as predeclared, with no genes added or removed: INS, INSR, IRS1, IRS2, PIK3CA, AKT2, MTOR, GCK, HNF1A, HNF4A, PDX1, NKX6-1, MAFA, KCNJ11, ABCC8, SLC2A2, TCF7L2, GLP1R, GCGR, AMY1A, AMY2A, CTRB1, CTRB2.

The series matrix holds 357 samples and 19,749 expression features. On this platform the expression row IDs are already gene symbols (the platform is the gene symbol version of the Agilent array, and the file data processing note says probe data were collapsed by gene symbol). Row IDs are unique, so every gene had at most one row and the predeclared rule for genes with multiple probes (use the probe with the highest mean expression) never had to be applied. Sample characteristics were read from both channels; the survival fields live only in channel 2, and a channel 1 only parse would have missed them.

## Genes found and genes not found

20 of the 23 genes were found under their exact symbols: INS, INSR, IRS1, IRS2, PIK3CA, AKT2, GCK, HNF1A, HNF4A, PDX1, NKX6-1, MAFA, KCNJ11, ABCC8, SLC2A2, TCF7L2, GLP1R, GCGR, CTRB1, CTRB2.

3 genes were not found under their exact symbols, stated plainly:

* MTOR: not present as MTOR. A row named FRAP1 is present, and the platform annotation gives its gene name as "FK506 binding protein 12-rapamycin associated protein 1", which is the former name of the MTOR gene. FRAP1 was not used in the primary analysis. It was used only in a labelled sensitivity analysis (below).
* AMY1A: not present. AMY1C is present, but that is a different gene and was not substituted.
* AMY2A: not present. AMY2B is present, but that is a different gene and was not substituted.

## Analysis samples

Restricting to samples with both expression and survival data gave an analysis set of 125 samples, all primary tumours, with 84 deaths and 41 censored. This matches the harvest verification exactly.

## Headline result: the signature does not track survival

The signature score was the mean of per gene z scored expression across the 20 genes found, computed within the 125 analysis samples.

* Continuous Cox model: hazard ratio 1.45 per 1.0 increase in the signature score, 95 percent confidence interval 0.78 to 2.71, p = 0.240. Not significant.
* Median split: 62 samples in the high group (44 deaths) and 63 in the low group (40 deaths). Log rank test p = 0.384. Not significant. The matching Cox hazard ratio for high versus low was 1.21, 95 percent confidence interval 0.79 to 1.85, Cox p = 0.390.

Both predeclared tests agree: there is no evidence in this cohort that the combined diabetes gene signature tracks overall survival.

## Per gene results

One Cox model per gene, using continuous z scored expression, so each hazard ratio is per one standard deviation of that gene expression. Benjamini Hochberg correction was applied across the 20 genes tested. Full table, ordered by raw p value:

| Gene | HR per SD | 95 percent CI | Raw p | BH adjusted p |
|---|---|---|---|---|
| GCGR | 1.43 | 1.14 to 1.79 | 0.0018 | 0.035 |
| IRS1 | 0.73 | 0.59 to 0.92 | 0.0078 | 0.078 |
| GCK | 1.26 | 1.05 to 1.52 | 0.0134 | 0.089 |
| AKT2 | 1.31 | 1.05 to 1.64 | 0.0183 | 0.091 |
| HNF4A | 1.26 | 1.01 to 1.59 | 0.0439 | 0.176 |
| PDX1 | 1.17 | 0.96 to 1.43 | 0.113 | 0.328 |
| INSR | 0.84 | 0.67 to 1.04 | 0.115 | 0.328 |
| NKX6-1 | 1.11 | 0.93 to 1.31 | 0.244 | 0.608 |
| PIK3CA | 0.87 | 0.68 to 1.11 | 0.274 | 0.608 |
| IRS2 | 0.89 | 0.70 to 1.13 | 0.339 | 0.621 |
| TCF7L2 | 1.11 | 0.89 to 1.38 | 0.342 | 0.621 |
| CTRB2 | 1.05 | 0.85 to 1.30 | 0.647 | 0.937 |
| HNF1A | 1.06 | 0.82 to 1.37 | 0.650 | 0.937 |
| MAFA | 0.95 | 0.76 to 1.19 | 0.656 | 0.937 |
| ABCC8 | 1.03 | 0.83 to 1.28 | 0.793 | 0.945 |
| KCNJ11 | 1.03 | 0.83 to 1.27 | 0.801 | 0.945 |
| SLC2A2 | 1.03 | 0.82 to 1.30 | 0.803 | 0.945 |
| CTRB1 | 0.99 | 0.80 to 1.23 | 0.916 | 0.975 |
| GLP1R | 0.99 | 0.77 to 1.26 | 0.926 | 0.975 |
| INS | 1.00 | 0.81 to 1.23 | 0.982 | 0.982 |

Summary of the table: 5 genes were nominally significant before correction (GCGR, IRS1, GCK, AKT2, HNF4A), and exactly 1 gene survives correction: GCGR, hazard ratio 1.43 per standard deviation, raw p = 0.0018, adjusted p = 0.035. Higher GCGR expression tracked shorter survival in this cohort. Every other gene is a corrected null, and nominal results other than GCGR are reported as nominal only.

## Sensitivity analyses

Subtype adjustment: tumour subtype and stroma subtype fields exist for all 125 analysis samples (tumour: 89 classical, 36 basal; stroma: 17 low, 30 normal, 78 activated; no grade field exists in this file). In a Cox model adjusted for tumour subtype and stroma subtype, the signature hazard ratio was 1.63, 95 percent confidence interval 0.86 to 3.10, p = 0.136, on the same 125 samples and 84 events. The signature result does not change: it was not significant before adjustment and it is not significant after adjustment. For context, basal tumour subtype itself tracked shorter survival in that model (hazard ratio 1.97, p = 0.006), which shows the model could detect a real subtype signal.

MTOR alias sensitivity: adding FRAP1 as MTOR (21 genes) gave a continuous Cox hazard ratio of 1.53, 95 percent confidence interval 0.80 to 2.92, p = 0.197, and a median split log rank p = 0.183. Still not significant. FRAP1 on its own gave a hazard ratio of 1.10 per standard deviation, p = 0.379.

## Comparison with the TCGA study

The TCGA open tier study found no diabetes set gene associated with survival after correction (every adjusted p was 0.354 or higher) and made no signature claim.

* On the signature, this GEO result agrees with the TCGA null. Both cohorts show no combined signature association with survival, by both the continuous and the median split tests, and after subtype adjustment here.
* On individual genes, this GEO result partly disagrees. GCGR survives Benjamini Hochberg correction here (adjusted p = 0.035), where TCGA had no gene survive correction at all.
* How strong is that disagreement? Weak to moderate, and exploratory. It rests on one gene, in one cohort, on a different platform, with no independent replication in this study. It is a lead worth testing in another cohort, not a finding that overturns the TCGA null, and the combined signature, which was the predeclared main test, is null in both cohorts.

## Limitations

* Single cohort. GSE71729 is one study from one centre programme; nothing here is replicated.
* Platform and probe mapping. Expression rows are gene symbols as annotated in July 2014 on GPL20769, not modern probe level annotation. Three predeclared genes (MTOR, AMY1A, AMY2A) were absent under their exact symbols, so the signature as tested has 20 of the 23 intended genes.
* No diabetes status. This cohort carries no diabetes field, so this study tests whether diabetes related genes track survival in pancreatic cancer; it cannot test whether patients with diabetes differ.
* All 125 analysis samples are primary tumours with survival recorded; the other samples in the file (metastases, normal tissue, cell lines) have no survival data and were excluded by design.
* Exploratory. The per gene tests were predeclared as a set, and correction was applied, but a single corrected hit in an exploratory multi gene screen should be read as hypothesis generating.
* Survival is overall survival in months as recorded in the file; no treatment, stage, or grade covariates were available in the file to adjust for, beyond the tumour and stroma subtype fields used above.

## Files

Code and result tables are saved in the study folder: `hidden_files/harvest/geo_signature_study/` inside the pancreas mission goal. It holds `analysis.py` (the full analysis), `summary.json` (every headline number), `per_gene_cox.csv` (the per gene table), `gene_presence.csv`, `analysis_samples.csv` (the 125 analysis samples with their signature scores), `platform_annotation_excerpt.csv` (the GPL20769 annotation rows for the genes in question, from the platform SOFT file downloaded free from GEO), and `run_log.txt`. Analysis used Python with pandas, numpy, scipy and lifelines 0.30.3 (local venv in the study folder); the median split log rank p value was cross checked against the lifelines log rank test and matched exactly.
