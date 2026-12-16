# GCGR replication study: three predeclared workstreams

Pancreas Mission study. Free public data only, all of it already harvested to disk before this wave began. No emails, no applications, no signups, no contact with anyone.

## Why this study exists

In the previous wave, the predeclared 23 gene diabetes set was tested against overall survival in the GSE71729 pancreatic cancer cohort. The combined signature was null, and in TCGA it was null as well, but one gene stood out in GSE71729 alone: GCGR, the glucagon receptor gene, with a hazard ratio of 1.43 per standard deviation of expression, adjusted p = 0.035 after Benjamini Hochberg correction across the genes tested. A single corrected hit in a single cohort is a lead, not a finding. This wave was designed to try to break it. All three hypotheses below were fixed in advance by that result, before any of these data were touched:

1. GCGR expression, and the full signature score, should track survival in the other harvested pancreatic cancer cohorts, and in a pooled meta analysis.
2. In GSE79668, the one free cohort holding tumour expression, survival, and diabetes status on the same patients, GCGR and the signature should differ by diabetes status, and survival may differ by diabetes status.
3. In type 2 diabetes islet expression sets, GCGR expression should differ between diabetic and control islets, as a cross disease check on the same gene.

The gene set, exactly as predeclared: INS, INSR, IRS1, IRS2, PIK3CA, AKT2, MTOR, GCK, HNF1A, HNF4A, PDX1, NKX6-1, MAFA, KCNJ11, ABCC8, SLC2A2, TCF7L2, GLP1R, GCGR, AMY1A, AMY2A, CTRB1, CTRB2. The signature score is the mean of per gene z scored expression across the genes found under their exact symbols in each cohort. Absent genes are reported absent and were never silently substituted (no FRAP1 for MTOR, no AMY1C or AMY2B for AMY1A or AMY2A). Where a platform carried several probes for a gene, the highest mean expression probe was used, as predeclared.

## Verdicts, up front

* Workstream 1, GCGR across cohorts: **not replicated.** Pooled hazard ratio 1.02, interval includes no effect comfortably, with real heterogeneity between cohorts. One replication cohort (GSE21501) did show the original direction significantly; most did not.
* Workstream 1, the signature across cohorts: **not replicated.** The original signature result was itself nonsignificant, and the pooled estimate across ten cohorts is 0.99, a clean null with low heterogeneity.
* Workstream 2, GSE79668: **the cohort can neither confirm nor refute anything at moderate effect sizes.** Every headline comparison is null with wide intervals, and the power calculation shows the cohort could only have detected very large effects. One nominal signal (signature score lower in patients with diabetes, p = 0.046) is reported as an exploratory lead only.
* Workstream 3, GCGR in diabetic islets: **the data cannot tell, cleanly.** GCGR ran significantly lower in diabetic islets in the two largest sets, the smallest set pointed the other way, and neither pooled estimate is significant, with high heterogeneity.

Everything in this wave is exploratory. There are no cure claims and no accuracy claims anywhere in this document.

## Workstream 1: GCGR and the signature across ten cohorts

Each cohort was run with the same model as the original study: a Cox model on continuous z scored expression, hazard ratio per one standard deviation, overall survival. TCGA was recomputed in the same continuous form from the mission's saved TCGA expression matrix (log2(TPM+1) before z scoring); the original TCGA analysis used median splits, and its GCGR median split result (hazard ratio 1.10, 95 percent CI 0.73 to 1.65, p = 0.66) is recorded here for completeness. One scaling caveat, stated rather than hidden: the saved GSE71729 signature hazard ratio is expressed per 1 unit of the mean z score (that score's own standard deviation was 0.352) rather than per 1 standard deviation as in all new cohorts. It was pooled as saved, and the direction of that inconsistency works against the null pooled result, not for it.

| Cohort | n | Deaths | GCGR HR per SD (95% CI) | GCGR p | Signature HR (95% CI) | Signature p | Genes found |
|---|---|---|---|---|---|---|---|
| GSE71729 (original) | 125 | 84 | 1.43 (1.14 to 1.79) | 0.0018 | 1.45 (0.78 to 2.71) | 0.24 | 20 of 23 |
| GSE62452 | 65 | 49 | 0.84 (0.63 to 1.11) | 0.21 | 0.87 (0.65 to 1.17) | 0.36 | 21 of 23 |
| GSE57495 | 63 | 42 | 0.84 (0.60 to 1.18) | 0.32 | 0.92 (0.70 to 1.21) | 0.55 | 20 of 23 |
| GSE21501 | 102 | 66 | 1.48 (1.14 to 1.92) | 0.0034 | 1.12 (0.88 to 1.43) | 0.37 | 20 of 23 |
| GSE28735 | 42 | 29 | 1.06 (0.72 to 1.56) | 0.78 | 0.97 (0.65 to 1.43) | 0.86 | 21 of 23 |
| GSE78229 | 49 | 35 | 0.78 (0.56 to 1.09) | 0.15 | 0.80 (0.57 to 1.13) | 0.20 | 21 of 23 |
| GSE85916 | 79 | 57 | 0.98 (0.77 to 1.25) | 0.89 | 0.90 (0.69 to 1.17) | 0.43 | 23 of 23 |
| GSE79668 | 51 | 45 | 1.20 (0.87 to 1.66) | 0.27 | 1.45 (1.06 to 1.99) | 0.021 | 23 of 23 |
| GSE183795 | 191 | 127 | 0.91 (0.77 to 1.08) | 0.26 | 0.96 (0.81 to 1.14) | 0.64 | 17 of 23 |
| TCGA-PAAD | 177 | 93 | 0.89 (0.72 to 1.10) | 0.28 | 0.98 (0.80 to 1.21) | 0.85 | 23 of 23 |

Absent genes, by cohort: GSE71729 and GSE21501 lacked MTOR, AMY1A, AMY2A under exact symbols. GSE62452, GSE28735 and GSE78229 lacked AMY1A and CTRB1. GSE57495 lacked AMY1A, AMY2A, CTRB1. GSE183795 lacked INS, HNF1A, HNF4A, AMY1A, AMY2A, CTRB1 (verified by direct search of its series matrix; those transcript clusters are not in the file). GSE85916, GSE79668 and TCGA carried all 23. A platform note behind several of these: on GPL6244, the two CTRB clusters are annotated primarily to CTRB2, so CTRB1 reads as absent on every GPL6244 cohort.

Random effects meta analysis (DerSimonian Laird), pooling all ten cohorts:

* GCGR: pooled HR 1.02, 95% CI 0.88 to 1.18, p = 0.78. Heterogeneity is real: tau squared 0.034, I squared 66.1 percent, Cochran Q 26.55 on 9 degrees of freedom, Q p = 0.0017. Excluding GSE78229, which overlaps the GSE62452 programme and is not fully independent: pooled HR 1.05, CI 0.90 to 1.21, p = 0.55, I squared 66.7 percent. The verdict does not move.
* Signature: pooled HR 0.99, 95% CI 0.90 to 1.09, p = 0.86, tau squared 0.0047, I squared 19.4 percent, Q p = 0.26. Excluding GSE78229: HR 1.01, CI 0.91 to 1.11, p = 0.90. A consistent null, not a noisy one.

Direction count for GCGR: the hazard ratio sat above 1 in 4 of the 10 cohorts (GSE71729, GSE21501, GSE28735, GSE79668), which is 3 of the 9 replication cohorts. Only GSE21501 was significant in the original direction among the replication cohorts. The honest summary is that the GSE71729 GCGR result behaves like a cohort specific signal: strong in two cohorts, absent or reversed in the rest, and null on average. That is what replication is for, and the lead, as a general claim about pancreatic cancer, does not survive it.

## Workstream 2: GSE79668, the diabetes status cohort

This cohort's series matrix holds no expression table at all (every sample data row count is 0), so expression came from its supplement file of shared gene counts: 48,956 gene rows across the 51 tumours, analysed as log2(CPM + 1). Diabetes status, survival time in days, and survival status were parsed from the series matrix sample characteristics. All 23 predeclared genes were found under their exact symbols, each with exactly one row, so the signature here is the complete 23 gene version, the only cohort besides GSE85916 and TCGA where that is true. The cohort: 51 patients, 22 with diabetes and 29 without; 45 deaths in total (18 of 22 with diabetes, 27 of 29 without).

* GCGR expression by diabetes status: median 1.57 (IQR 2.81) in patients with diabetes versus 1.97 (IQR 1.36) without, on the log2 CPM scale. Mann Whitney U p = 0.327 (permutation p = 0.330 on 100,000 permutations), rank biserial correlation minus 0.163. No clear difference, and the point direction is lower GCGR in the diabetes group.
* Signature score by diabetes status: median minus 0.170 in patients with diabetes versus 0.053 without. Mann Whitney U p = 0.047 (permutation p = 0.046), rank biserial correlation minus 0.329. This is the only nominally significant comparison in this workstream. It sits just under 0.05 in a small cohort across several comparisons, so it is reported as an exploratory lead, not a finding.
* Survival by diabetes status: Kaplan Meier median survival 589 days with diabetes versus 561 days without. Log rank p = 0.381. Cox hazard ratio for diabetes versus no diabetes 0.76, 95% CI 0.42 to 1.39, p = 0.382. No clear difference, and the interval is wide enough to hold both meaningful harm and meaningful benefit.
* GCGR versus survival in this cohort (same Cox form as Workstream 1): HR 1.20 per SD, 95% CI 0.87 to 1.66, p = 0.272. Same direction as GSE71729, smaller, nonsignificant; its interval includes both 1.00 and the GSE71729 estimate of 1.43, so this cohort neither confirms nor contradicts the original estimate. This is the same number carried in the Workstream 1 table.

Power, in numbers rather than adjectives, using closed form approximations at alpha 0.05, two sided, 80 percent power:

* Group expression comparisons with 22 versus 29 patients: the smallest standardised difference this cohort could reliably detect is d = 0.79 standard deviations. Every observed expression effect here is far inside that blind spot.
* The diabetes survival comparison, with 45 observed deaths and 43.1 percent of patients in the diabetes group (Schoenfeld formula): the smallest detectable hazard ratio is 2.32, or symmetrically 0.43 in the protective direction. The observed 0.76 is nowhere near either bound.

Verdict for this workstream: GSE79668 is complete and analysable, and its documented nulls with honest intervals are its contribution. At n = 51 it was never capable of settling moderate effects, and the numbers above show exactly how large an effect it would have taken. Any future claim about diabetes status and tumour biology needs a cohort several times this size.

## Workstream 3: GCGR in type 2 diabetes islets

The cross disease check: is GCGR expression different in pancreatic islets from donors with type 2 diabetes versus control donors? Per set, a Mann Whitney U test on GCGR expression (exactly one GCGR probe on each platform), with effects pooled as Hedges g standardised mean differences under a DerSimonian Laird random effects model, precisely because the platforms' expression scales differ. Group counts in every set matched the harvest provenance exactly.

| Set | T2D / control n | Median GCGR, T2D vs control | log2 fold change of medians | Hedges g | p |
|---|---|---|---|---|---|
| GSE25724 | 6 / 7 | 5.757 vs 5.387 | +0.369 | +1.08 | 0.234 |
| GSE38642 | 9 / 54 | 6.090 vs 6.240 | −0.150 | −0.50 | 0.181 |
| GSE41762 | 20 / 57 | 6.151 vs 6.282 | −0.131 | −0.89 | 0.00087 |
| GSE76894 | 19 / 84 | 6.463 vs 6.835 | −0.372 | −1.14 | 0.000044 |
| E-MTAB-5060 | 4 / 3 | 3.026 vs 3.180 (log scale) | −0.154 | −0.25 | 0.629 |

Pooled results:

* All five sets: pooled g = −0.48, 95% CI −1.10 to +0.14, p = 0.126. Heterogeneity is high: tau squared 0.33, I squared 71.3 percent, Q 13.94 on 4 degrees of freedom.
* Sensitivity pooling, dropping GSE41762 and keeping GSE38642, because that pair very likely share donors (same donor ID scheme, matching covariates), so treating both as independent would overstate the evidence: pooled g = −0.30, 95% CI −1.18 to +0.58, p = 0.506, I squared 77.5 percent. The all sets number must never be quoted without this overlap caveat. Neither pooling is significant, so the caveat does not change the verdict.

One tension, reported rather than resolved: GCGR does not appear at all in the published GSE76894 differential expression supplement (608 rows), meaning the original authors' own covariate adjusted moderated model did not call GCGR differentially expressed in that dataset, even though our unadjusted rank test in the same data gives p = 0.000044. Different test, no covariate adjustment on our side. That disagreement is a reason for caution about the per set significance, and it is part of why the verdict below is not "GCGR is lower in diabetic islets."

Verdict for this workstream: the data cannot tell, cleanly. The direction in the two largest sets is consistently lower GCGR in diabetic islets, and that direction is opposite in sign to the tumour survival association that prompted the check (higher GCGR tracking shorter survival in tumours), which is biologically interesting if true. But the smallest set points the other way, heterogeneity is high, the donor overlap between two sets weakens the pooled evidence, and the published analysis of the largest set does not agree with our unadjusted test. This stays an open question, not a result.

For completeness, the secondary gene table (exploratory, Benjamini Hochberg corrected within each set, full table in the workstream results file) showed a recurring lower in T2D pattern for the beta cell identity and function genes INS, PDX1, NKX6-1, MAFA, KCNJ11, ABCC8, SLC2A2 and GLP1R, passing correction in at least two of GSE38642, GSE41762 and GSE76894, with the caveat that the first two of those likely share donors, so their agreement is not independent replication. GSE76894 also showed INSR and IRS1 higher in T2D. That pattern is consistent with known beta cell dysfunction in type 2 diabetes and is reported as background coherence, not as a mission finding.

## Cohorts that turned out unusable

None. Every cohort named in advance was analysed. The near misses, all resolved and documented in the workstream files: GSE79668's series matrix carries no expression table, so its supplement count file was used; GSE183795's supplement is keyed by CEL filename rather than sample accession, so its series matrix was used; GSE21501's survival fields live in channel 2 sample characteristics and were parsed from there. Within cohorts, unusable samples were filtered for recorded reasons: GSE62452 contributed 65 of its 69 tumours (3 survival values recorded as "?" and 1 missing), GSE28735 contributed 42 of 45 tumours (3 recorded "na"), GSE85916 contributed 79 of 80 (1 missing survival), and GSE183795 contributed 191 of 244 samples (41 missing survival months, 12 missing survival status). On the islet side, no set was unusable for GCGR; the only gaps were secondary genes (MAFA and KCNJ11 have no probe in the GSE25724 platform annotation; MAFA has no probe on the GSE76894 platform and its PDX1 and KCNJ11 probes are absent from that series matrix's filtered rows), plus one secondary test run on reduced numbers because the GSE41762 INS probe carries missing values in 29 of 77 samples.

## Limitations

* Exploratory throughout. The GCGR lead came from a multi gene screen; this wave tested it honestly and it did not replicate as a general claim. The two nominal signals that remain (the GSE79668 signature by diabetes difference, and the islet direction in the two largest sets) are leads for future data, nothing more.
* Cohort independence is imperfect. GSE78229 overlaps GSE62452 at the sample level (shared GSM accessions), and GSE38642 and GSE41762 likely share islet donors. Sensitivity poolings excluding one member of each pair are reported wherever a pooled number appears, and no verdict changes under them.
* Platform and annotation age. Gene mapping rests on platform annotations of varying vintage; several genes read as absent for annotation reasons (the GPL6244 CTRB case above) rather than biology. Absence was always reported, never patched with a substitute.
* No adjustment for clinical covariates. The survival models are unadjusted single predictor models, matching the original study's form. Stage, treatment, age and subtype could all move these estimates, and most cohorts do not carry those fields in usable form.
* Small samples dominate the diabetes specific questions. The one cohort that can ask about diabetes status directly has 51 patients and, by the computed power bounds, could only have detected very large effects.
* Bulk tissue. Tumour expression includes stroma and any residual normal pancreas; islet preparations vary in purity. Expression differences at this level cannot be assigned to a single cell type.

## Files

All code and full numeric results sit under `hidden_files/harvest/replication_wave/` in this goal's workspace, in three subfolders: `workstream1_cohorts/` (analysis.py, per_cohort_results.csv, gene_mapping.md, meta_analysis.json, meta_analysis.md, section_report.md, platform tables and analysis detail), `workstream2_gse79668/` (analysis.py, results.json, section_report.md, analysis_samples.csv, run_log.txt), and `workstream3_islets/` (analysis.py, per_set_results.csv, pooled_results.json, section_report.md). This document is the plain language synthesis of those three section reports; where any number here and a workstream file disagree, the workstream file is the record.
