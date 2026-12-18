# Mechanism wave: why is SLC2A2 lower in the tumour?

Pancreas Mission, December 16, 2026. Exploratory throughout. Free public data only, open tier GDC data and data already held in the mission workspace. No emails, no applications, no signups, no contact with anyone. There are no cure claims, no efficacy claims, and no recommendations to any person anywhere in this document.

Code, data, provenance, and full result tables: `hidden_files/harvest/mechanism_wave/` in this goal workspace (`tcga_copy_number/`, `tcga_methylation/`, `regulators/`, and the independent `check/` folder). Where any number here and those files disagree, the results files are the record.

## Why this wave existed

Earlier waves established the fact to be explained. SLC2A2 is lower in pancreatic cancer in bulk tissue after composition adjustment, lower in its association with HbA1c in donor islets after composition adjustment, and lower inside malignant ductal cells themselves at single cell resolution, which gave it three independent supporting lines. ABCC8 is lower inside malignant ductal cells too. A level difference is not a mechanism. This wave tested the three candidate mechanisms that public data can reach, with every test and every verdict rule fixed in advance: gene copy number loss, promoter methylation gain, and transcriptional regulation, read through the expression of SLC2A2's known regulators.

## Verdict table

| Mechanism | SLC2A2 verdict | ABCC8 (comparison) | INS (negative control) |
|---|---|---|---|
| Copy number loss | **Unsupported.** Association is significant but in the wrong direction for a dosage effect, and only 5 of 177 tumours carry a derived deletion. | **Unsupported.** Same wrong direction, and deletion tumours have higher median expression than diploid. | Null, as a control should be (rho minus 0.048, p 0.527). |
| Promoter methylation gain | **Supported as an association, under the predeclared primary test, with a structural caveat.** The supporting signal is carried by CpG shore probes; the CpG island only sensitivity points the other way. | **Supported as an association, weaker.** Its island only sensitivity agrees in direction. | **Untestable as the primary test.** No INS probe meets the frozen promoter plus island or shore rule; its all promoter sensitivity shows no negative association. |
| Transcriptional regulation | **Supported as an association, not proven as causation.** SLC2A2 tracks a pancreatic identity regulator programme in TCGA and across GEO cohorts. The classic regulators HNF1A and HNF4A do not track it in TCGA. | Not tested in this workstream. | Not applicable. |

The short answer: the data does not support SLC2A2 being lower because the gene is deleted. It supports two association level explanations that cannot be fully separated in bulk tumour data: methylation at the promoter region, mainly its shores, rises as expression falls; and SLC2A2 falls together with the transcription factor programme that defines differentiated pancreatic cell identity. Either could be cause, consequence, or fellow traveller of the same cell state change. Nothing in this wave orders them in time.

## Test 1: copy number

Data: open tier GDC Data Release 46.0, Masked Copy Number Segment files (DNAcopy workflow, Affymetrix SNP 6.0), 184 primary tumour cases, matched to held expression in 177 cases. Gene body segment values came from GENCODE v36 coordinates on GRCh38: SLC2A2 chr3:170,996,347 to 171,026,743; ABCC8 chr11:17,392,498 to 17,476,879; INS chr11:2,159,779 to 2,161,221. Deletion, diploid, and gain categories are derived in this analysis from segment means at thresholds of minus 0.3 and plus 0.3; they are not GDC calls. The support rule was fixed in advance: a positive Spearman association between segment value and expression at corrected significance, with deletion tumours expressing less than diploid.

* **SLC2A2:** Spearman rho minus 0.304 (95 percent CI minus 0.439 to minus 0.162), p 3.8e-5, BH q 1.2e-4. Significant, and backwards: higher segment values go with lower expression, the opposite of dosage. Derived deletions are rare, 5 of 177 (2.8 percent), with median expression 0.53 against 1.50 in diploid tumours; gains are 7 of 177 with median 0.38. A mechanism carried by 5 tumours and contradicted by the overall direction is not supported.
* **ABCC8:** rho minus 0.223, p 0.0029, BH q 0.0043, also backwards. Deletions 9 of 177 (5.1 percent), and their median expression, 4.11, is higher than the diploid median of 2.79. Unsupported.
* **INS:** rho minus 0.048, p 0.527, a clean null, which is what the negative control was there to show.

Reading: whatever makes SLC2A2 low in these tumours, it is not that the gene is commonly missing. The negative correlations themselves are most plausibly confounding, for example by tumour purity or tissue composition, and this wave claims nothing from them beyond the failed dosage test.

## Test 2: promoter methylation

Data: open tier GDC Data Release 46.0, Illumina Human Methylation 450 beta values (SeSAMe level 3), 184 primary tumour files, matched to expression in 178 cases. Probe sets were frozen from annotation alone, before any beta value was read, using the GPL13534 manifest: a probe belongs to the primary set if it is annotated to the gene in a promoter group (TSS1500, TSS200, 5 prime UTR, or 1stExon) and sits in a CpG island or one of its shores. The support rule was fixed in advance: a negative Spearman association at corrected significance, with the highest methylation tertile expressing less than the lowest.

* **SLC2A2, primary set of 9 probes** (cg01146875, cg03464896, cg03699904, cg07062764, cg07139301, cg09710316, cg14777768, cg17142134, cg24302235): median methylation 0.432; rho minus 0.265 (CI minus 0.396 to minus 0.122), p 3.6e-4, BH q 0.0011; median expression 0.89 in the top methylation tertile against 1.78 in the bottom. The rule is met. Two facts ride with it and are part of the result, not footnotes to it. First, one probe, cg01146875, is masked to NA in every file, so the endpoint effectively averages 8 probes. Second, the set disagrees with itself: the four shore probes each correlate negatively with expression, the measured island probes correlate positively, and the island only sensitivity set of 4 probes gives rho plus 0.269, p 2.8e-4, the opposite sign. So the supported statement is narrow: methylation across the promoter region set, driven by its shores, is associated with lower SLC2A2. The statement "the SLC2A2 CpG island is hypermethylated and silences the gene" is not supported; on island probes alone the data point the other way.
* **ABCC8, primary set of 12 probes** (cg00289429, cg03181582, cg03790908, cg04674590, cg10469152, cg13185308, cg13851843, cg14469826, cg15683950, cg17381377, cg18097532, cg22240472): median methylation 0.254; rho minus 0.181, p 0.0158, BH q 0.0238; tertile medians 2.37 against 3.65. Supported, weaker than SLC2A2, and cleaner inside: its island only set of 9 probes agrees, rho minus 0.242, p 0.0011.
* **INS, the control that could not run:** under the frozen rule the INS primary set is empty. All 17 of its promoter group probes sit outside annotated islands and shores in this manifest (12 with no CpG relation, 5 on the shelf), which is an annotation property, verified independently, not missing data. Its all promoter sensitivity set gives rho plus 0.103, p 0.171, no negative association, behaving as a control should, but a sensitivity set is not the primary test and is not counted as one.

Reading: promoter region methylation is the first mechanism in this wave to pass its own predeclared test, for both candidate genes. It remains an association in bulk tumours, where methylation, expression, and cell composition move together, and methylation gain can follow expression loss rather than cause it.

## Test 3: the regulator programme

Method: Spearman correlation of SLC2A2 with each of eight predeclared regulators (HNF1A, HNF4A, FOXA1, FOXA2, PDX1, NKX6-1, MAFA, NEUROD1), Benjamini Hochberg correction across the eight within each analysis. TCGA PAAD is primary: all nine genes extracted from the held per sample STAR files, 178 tumours, log2(TPM + 1). Twelve held GEO tumour cohorts were analysed separately and pooled with a Fisher z random effects meta analysis, TCGA never pooled in. Associations only: a regulator tracking SLC2A2 is consistent with shared regulation or a shared cell identity programme and proves neither.

TCGA results:

| Regulator | rho | p | BH q | Reading |
|---|---|---|---|---|
| PDX1 | 0.524 | 6.3e-14 | 5.0e-13 | Strongest association in the wave |
| NKX6-1 | 0.469 | 4.2e-11 | 1.7e-10 | Strong |
| MAFA | 0.433 | 1.6e-9 | 4.3e-9 | Strong |
| NEUROD1 | 0.419 | 6.0e-9 | 1.2e-8 | Strong |
| FOXA2 | 0.205 | 0.0062 | 0.0099 | Modest, survives correction |
| HNF4A | 0.097 | 0.197 | 0.231 | Null in TCGA |
| HNF1A | 0.096 | 0.202 | 0.231 | Null in TCGA |
| FOXA1 | minus 0.008 | 0.920 | 0.920 | Null in TCGA |

GEO pooled results (cohort counts and totals vary by regulator because not every platform measures every gene): NEUROD1 pooled rho 0.504, p 2.8e-51, no heterogeneity (I squared 0 percent); FOXA2 0.348, q 8.8e-10; NKX6-1 0.331, q 2.2e-9; PDX1 0.326, q 5.3e-9; HNF4A 0.220, q 2.7e-7; FOXA1 minus 0.159, q 0.0025, the one negative pooled association; HNF1A 0.178, q 0.015 with high heterogeneity (I squared 74 percent); MAFA 0.165, q 0.017, also highly heterogeneous (I squared 75 percent). All eight pooled tests survive correction, and a sensitivity pooling that removes the one overlapping cohort changes nothing. The texture matters: the four identity factors that dominate in TCGA (PDX1, NKX6-1, MAFA, NEUROD1) plus FOXA2 are positive in both data worlds, while HNF1A and HNF4A are null in TCGA and positive only in the GEO pooling, and FOXA1 is null in TCGA and negative in the pooling. The coherent cross data signal is the identity programme, not the two classic HNF regulators acting alone.

Reading: SLC2A2 does not fall alone. It falls with PDX1, NKX6-1, MAFA, and NEUROD1, the factors that mark a differentiated pancreatic and beta cell identity, the same factors the single cell wave found lower inside malignant ductal cells. That pattern is what loss of a cell identity programme looks like in expression data. It is consistent with transcriptional regulation of SLC2A2 as part of that programme, and it is equally consistent with all five genes simply being readouts of the same cell state. Bulk correlation cannot separate those two, and this report does not pretend otherwise.

## Cross check

Every headline number in this report was independently recomputed by a second analyst from source data with separate code, without reading any primary analysis code: 196 comparisons, 196 in agreement, zero discrepancies, the largest difference anywhere at the level of floating point rounding (2.2e-16). The checker rederived the methylation probe sets from the GPL13534 manifest probe for probe, confirmed the INS primary set is truly empty, redownloaded three complete GDC methylation files and matched all 38 selected probe values exactly, re extracted the TCGA regulator table from the raw STAR files, and rebuilt the GEO pooling from the per cohort values with raw matrix spot checks in two cohorts, all exact. Not recomputed, by design: the copy number bootstrap confidence intervals (seed dependent; the correlations, p values, counts, and medians around them were verified exactly) and secondary Pearson sensitivities outside the headline families. Full record: `hidden_files/harvest/mechanism_wave/check/CHECK_REPORT.md`.

## Honest limitations

* **Bulk tissue everywhere in this wave.** Methylation, copy number, and expression are all tumour mixture averages. Tumour purity and residual normal pancreas content can manufacture or mask correlations in any of the three tests, and no purity adjustment was predeclared. The single cell wave showed the SLC2A2 difference exists inside malignant cells; these mechanism tests, run in bulk, cannot by themselves prove the mechanism operates inside those same cells.
* **The methylation support is set level and, for SLC2A2, shore led.** Its island only sensitivity reverses sign. ABCC8's methylation support is internally cleaner but weaker.
* **The negative control is incomplete.** INS served fully in the copy number test and only as a sensitivity analysis in methylation, because its primary probe set does not exist under the frozen annotation rule.
* **Cross sectional data cannot order events.** Methylation gain, regulator loss, and SLC2A2 loss are measured in the same tumours at the same moment. Any of them could be upstream of the others, or all three could be downstream of the cell state change that defines the tumour.
* **Annotation and processing versions are part of the result.** Methylation probe sets rest on the GPL13534 v1.1 manifest on genome build 37 and on GDC SeSAMe level 3 betas from Data Release 46.0; copy number rests on GENCODE v36 coordinates and DNAcopy segments; a different manifest version could move individual probes between sets, which is why every selected probe ID is printed in this report and in the results files.
* **Exploratory throughout.** Rules were predeclared inside this wave and corrections applied as specified, and the cross check was total, but none of this is a validated mechanistic finding. It is a ranked, evidence bounded answer to a narrow question, ready to be tested in data that can order events, such as cell type resolved methylation or perturbation experiments that this mission does not run.

## What this wave adds up to

Of the three doors, one is closed and two are open, at different widths. Copy number loss is closed: the gene is rarely deleted, and the dosage direction is contradicted. Promoter region methylation is open: it passes its predeclared test for both SLC2A2 and ABCC8, with the SLC2A2 signal honestly labelled shore driven and its island core pointing the other way. The transcriptional programme is open widest: SLC2A2 falls with the identity factors PDX1, NKX6-1, MAFA, and NEUROD1 across TCGA and twelve GEO cohorts, while the textbook regulators HNF1A and HNF4A, the two most often named for this gene, show no association in TCGA at all. The most defensible single sentence the data supports is this: in pancreatic tumours, SLC2A2 is lower as part of a broader loss of differentiated pancreatic identity, accompanied by higher methylation across its promoter region, and not because its gene is deleted. Which of those accompaniments is cause and which is consequence is the question the next kind of data, not more of this kind, would have to answer.
