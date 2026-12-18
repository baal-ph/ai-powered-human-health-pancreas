# Tumour subtype and mutation strata study, with identity score survival (Workstreams 2 and 3)

Pancreas Mission, December 17, 2026. Exploratory throughout. Free public data only, and only data already held by the mission, plus the published PurIST classifier specification, which is freely published in full (see Method). No emails, no outreach, no applications, no signups, no contact with anyone, no spending. There are no cure claims, no efficacy claims, and no recommendations to any person anywhere in this document.

Code, data, provenance, and full result tables: `hidden_files/harvest/subtype_wave/` in this goal workspace (`analysis.py`, `per_sample_subtype.csv`, `subtype_tests_slc2a2.csv`, `subtype_tests_identity.csv`, `mutation_tests.csv`, `survival_per_cohort.csv`, `survival_pooled.json`, per cohort survival sample files, and the independent `check/` folder). Where any number here and those files disagree, the results files are the record.

## Predeclared tests (fixed in the wave brief, before any result was looked at)

Workstream 2 tests are: (a) SLC2A2 expression by tumour subtype, (b) the six gene identity score (PDX1, NKX6-1, MAFA, NEUROD1, FOXA2, GCK) by tumour subtype, and (c) in TCGA only, SLC2A2 and the identity score across KRAS, TP53, CDKN2A and SMAD4 mutation strata (mutated versus wild type per gene). Workstream 3 pools the six gene identity score against overall survival across every held cohort with survival data, using the mission's established meta analytic discipline (per cohort hazard ratio per standard deviation of score, DerSimonian Laird random effects pooling, I squared, Benjamini Hochberg where a family is tested), with SLC2A2 alone restated alongside for contrast, recomputed in the same run.

Subtype is derived from expression itself, because the one harvested TCGA Moffitt subtype file contains no SLC2A2 and no patient barcodes and cannot be linked (falsification wave). The identity score is the mean of the within cohort z scores of the six genes, the mission's Arm B convention from the last desk checks wave; a sample's score requires all six genes, with no partial score substituted.

## Method: PurIST, implemented exactly as published

Subtype calls use PurIST (Rashid NU et al., Purity Independent Subtyping of Tumors (PurIST), a clinically robust, single sample classifier for tumor subtyping in pancreatic cancer, Clin Cancer Res 2020;26(1):82 to 92), the published single sample classifier for the Moffitt classical versus basal like schema. Its full specification is freely published in US patent 12,000,003, Table 1: eight top scoring gene pairs with coefficients, where a pair scores its coefficient when the first (basal like) gene exceeds the second (classical) gene in the same sample. Pairs and coefficients: GPR87/REG4 1.994, KRT6A/ANXA10 2.031, BCAR3/GATA6 1.618, PTGES/CLDN18 0.922, ITGA3/LGALS4 1.059, C16orf74/DDC 0.929, S100A2/SLC40A1 2.505, KRT5/CLRN3 0.485, intercept minus 6.815. The basal like probability is the inverse logit of the score; a sample is basal like when that probability exceeds 0.5. A cohort is subtype testable only when all 16 classifier genes are measured in it, and a sample is called only when all eight pair comparisons are available. Gene mapping follows the mission's standing discipline: exact symbols only, highest mean expression probe per gene per cohort, from the same held annotation sources as the mechanism wave.

Two implementation checks, both passed before any test result was read as evidence. First, against published PurIST output values: the independent checker recomputed basal like probabilities for nine GSE71729 samples spanning both subtypes from the raw series matrix and matched the probabilities printed in Table 12 of the patent specification to within 5e-4 in every case, including one sample the published table calls basal like against its Moffitt label and one it calls classical against its Moffitt label. Second, against the published Moffitt calls in GSE71729 itself (the falsification wave extraction, 125 survival samples): agreement 87.2 percent, Cohen kappa 0.640, with PurIST calling 20 basal like against 36 published basal. GSE71729 was one of PurIST's three training datasets, so that agreement is an implementation check, not independent validation, and the gap between 20 and 36 is part of the record: PurIST is the more conservative basal caller on this cohort, and every subtype result below is a result about PurIST calls, stated as such.

Statistics: two sided Mann Whitney U per cohort for tests (a), (b) and (c), with rank biserial effect sizes (positive means higher in basal like for (a) and (b), higher in mutated for (c)) and per stratum n. Benjamini Hochberg correction is applied across cohorts within family (a), across cohorts within family (b), and across all eight tests of family (c). Workstream 3 uses per cohort Cox models (lifelines, Efron ties), hazard ratio per standard deviation, on exactly the grid wave's sample sets (942 patients, 627 deaths for SLC2A2), with Benjamini Hochberg across the two pooled tests.

## Subtype distribution per cohort

| Cohort | n tumours | Classical | Basal like | Status |
|---|---|---|---|---|
| TCGA-PAAD | 178 | 156 | 22 | Called |
| GSE71729 | 145 | 123 | 22 | Called |
| GSE62452 | 69 | 56 | 13 | Called |
| GSE78229 | 50 | 42 | 8 | Called |
| GSE28735 | 45 | 38 | 7 | Called |
| GSE16515 | 36 | 36 | 0 | Called; no basal like sample, so test (a) has no basal stratum |
| GSE15471 | 36 | 33 | 3 | Called |
| GSE85916 | 80 | 67 | 13 | Called |
| GSE62165 | 118 | 104 | 14 | Called |
| GSE79668 | 51 | 42 | 9 | Called |
| GSE183795 | 139 | not called | not called | Untestable: see below |
| GSE57495 | 63 | not called | not called | Untestable: see below |
| GSE21501 | 132 | not called | not called | Untestable: see below |

Basal like fractions in called cohorts run from 0 percent (GSE16515) to 19 percent (GSE62452), with TCGA at 12 percent. These are PurIST fractions on bulk tumour expression, not replications of any cohort's original clustering fractions.

## Test (a): SLC2A2 expression by subtype

SLC2A2 is lower in basal like tumours in eight of the nine testable cohorts, and the difference survives correction in three.

| Cohort | n basal | n classical | Median basal | Median classical | Rank biserial | p | BH q |
|---|---|---|---|---|---|---|---|
| TCGA-PAAD | 22 | 156 | 0.609 | 1.503 | minus 0.339 | 0.0102 | 0.0305 |
| GSE71729 | 22 | 123 | 0.917 | 1.413 | minus 0.455 | 0.000707 | 0.00318 |
| GSE62452 | 13 | 56 | 2.927 | 3.188 | minus 0.286 | 0.112 | 0.205 |
| GSE78229 | 8 | 42 | 2.966 | 3.276 | minus 0.315 | 0.168 | 0.252 |
| GSE28735 | 7 | 38 | 2.843 | 3.062 | minus 0.233 | 0.347 | 0.391 |
| GSE15471 | 3 | 33 | 3.180 | 3.486 | minus 0.576 | 0.114 | 0.205 |
| GSE85916 | 13 | 67 | 3.433 | 3.455 | plus 0.008 | 0.969 | 0.969 |
| GSE62165 | 14 | 104 | 3.358 | 3.815 | minus 0.710 | 1.72e-5 | 1.55e-4 |
| GSE79668 | 9 | 42 | 0.288 | 0.492 | minus 0.254 | 0.241 | 0.309 |

GSE16515 contributes no test: all 36 of its tumours are called classical, so there is no basal stratum to compare. GSE85916 is the one flat cohort, with medians effectively identical. Reading: the direction is consistent with everything the mission already holds, since basal like tumours are the less differentiated state and SLC2A2 falls with the identity programme, but the per cohort evidence is uneven, three cohorts corrected significant, five nominal or null, one flat, and basal strata are small everywhere (3 to 22 samples).

## Test (b): the six gene identity score by subtype

The identity score is lower in basal like tumours in all eight cohorts where it can be tested, and survives correction in four.

| Cohort | n basal | n classical | Median basal | Median classical | Rank biserial | p | BH q |
|---|---|---|---|---|---|---|---|
| TCGA-PAAD | 22 | 156 | minus 0.346 | minus 0.042 | minus 0.323 | 0.0144 | 0.0366 |
| GSE71729 | 22 | 123 | minus 0.345 | 0.056 | minus 0.386 | 0.00405 | 0.0162 |
| GSE62452 | 13 | 56 | minus 0.310 | 0.048 | minus 0.308 | 0.0871 | 0.116 |
| GSE78229 | 8 | 42 | minus 0.354 | 0.173 | minus 0.440 | 0.0505 | 0.0808 |
| GSE28735 | 7 | 38 | minus 0.108 | 0.022 | minus 0.143 | 0.570 | 0.570 |
| GSE85916 | 13 | 67 | minus 0.341 | 0.041 | minus 0.258 | 0.144 | 0.165 |
| GSE62165 | 14 | 104 | minus 0.790 | 0.036 | minus 0.762 | 3.94e-6 | 3.15e-5 |
| GSE79668 | 9 | 42 | minus 0.790 | minus 0.155 | minus 0.508 | 0.0183 | 0.0366 |

Two cohorts cannot contribute to this test for a measurement reason, stated exactly: in GSE16515 and GSE15471 the held GPL570 annotation mapping carries no MAFA probe, so the six gene score cannot be built there under the all six genes rule (test (a) still ran in both, and in GSE16515 it had no basal stratum in any case). Reading: the identity programme and the PurIST subtype axis move together, which is expected rather than surprising, because classical tumours are by construction the differentiated ones and several identity genes are differentiation markers. This test shows the score tracks subtype; it does not show the score adds anything beyond subtype, and no such claim is made.

## Test (c): TCGA mutation strata

Mutation status is the tcga_study convention: a case is mutated for a gene when the held open masked somatic MAF files carry at least one variant row for that gene (case identity is the first 12 characters of the tumour barcode). The MAF universe is 172 cases; 178 cases carry expression, and the strata below are counted within those 178. In the full MAF the mutated counts are KRAS 106, TP53 99, CDKN2A 30, SMAD4 36 of 172.

| Gene | Outcome | n mutated | n wild type | Median mutated | Median wild type | Rank biserial | p | BH q |
|---|---|---|---|---|---|---|---|---|
| KRAS | SLC2A2 | 99 | 79 | 1.200 | 1.737 | minus 0.227 | 0.00933 | 0.0373 |
| KRAS | Identity score | 99 | 79 | minus 0.242 | 0.241 | minus 0.292 | 0.000836 | 0.00669 |
| TP53 | SLC2A2 | 95 | 83 | 1.192 | 1.647 | minus 0.204 | 0.0194 | 0.0516 |
| TP53 | Identity score | 95 | 83 | minus 0.206 | 0.025 | minus 0.168 | 0.0543 | 0.109 |
| CDKN2A | SLC2A2 | 29 | 149 | 1.192 | 1.465 | minus 0.057 | 0.628 | 0.694 |
| CDKN2A | Identity score | 29 | 149 | minus 0.335 | minus 0.022 | minus 0.096 | 0.415 | 0.553 |
| SMAD4 | SLC2A2 | 36 | 142 | 1.359 | 1.453 | minus 0.043 | 0.694 | 0.694 |
| SMAD4 | Identity score | 36 | 142 | minus 0.189 | minus 0.038 | minus 0.141 | 0.193 | 0.309 |

Reading, plainly: KRAS mutated tumours carry lower SLC2A2 and a lower identity score, both surviving correction within this family of eight. TP53 is nominal only (its SLC2A2 test misses correction at q 0.0516, its identity test is not significant). CDKN2A and SMAD4 are null on both outcomes. Two caveats ride with the KRAS result. First, KRAS mutation is close to a defining feature of this cancer (99 of 178 expression cases), so the wild type stratum is the unusual group, enriched for tumours that may differ in kind and in purity, and a bulk expression difference across that split cannot be read as an effect of the mutation itself. Second, for CDKN2A the MAF route captures sequence mutations only; the gene's common loss route, homozygous deletion, is not in these files, so the CDKN2A null is a null about sequence mutation strata, not about CDKN2A loss.

## Workstream 3: identity score survival, pooled

Per cohort Cox hazard ratios per standard deviation of the identity score, overall survival, DerSimonian Laird random effects pooling. Eight of the ten survival cohorts contribute; the two that cannot are named below with their exact reason. Totals for the identity analysis: 777 patients, 519 deaths.

| Cohort | n | Deaths | Identity HR per SD | 95 percent interval | p | SLC2A2 HR per SD (same run) | SLC2A2 p |
|---|---|---|---|---|---|---|---|
| GSE183795 | 189 | 127 | 0.753 | 0.624 to 0.909 | 0.00320 | 0.900 | 0.263 |
| GSE62452 | 65 | 49 | 0.666 | 0.488 to 0.910 | 0.0106 | 0.875 | 0.368 |
| GSE78229 | 49 | 35 | 0.618 | 0.431 to 0.885 | 0.00859 | 0.842 | 0.357 |
| TCGA-PAAD | 177 | 93 | 0.750 | 0.604 to 0.930 | 0.00872 | 1.007 | 0.946 |
| GSE28735 | 42 | 29 | 1.037 | 0.681 to 1.580 | 0.865 | 1.006 | 0.974 |
| GSE85916 | 79 | 57 | 1.004 | 0.773 to 1.304 | 0.976 | 0.792 | 0.0733 |
| GSE71729 | 125 | 84 | 1.183 | 0.954 to 1.468 | 0.125 | 1.030 | 0.803 |
| GSE79668 | 51 | 45 | 1.154 | 0.841 to 1.583 | 0.376 | 1.264 | 0.157 |
| GSE57495 | 63 | 42 | not fitted | identity score untestable | n/a | 0.826 | 0.256 |
| GSE21501 | 102 | 66 | not fitted | identity score untestable | n/a | 0.967 | 0.790 |

**Pooled identity score: HR 0.871 (95 percent interval 0.733 to 1.036), p 0.118, Benjamini Hochberg q 0.156 across the two pooled tests, I squared 69.7 percent, tau squared 0.0416. NULL.** The sensitivity pooling excluding GSE78229 (the cohort overlapping the GSE62452 programme) is HR 0.906 (0.759 to 1.081), p 0.274, I squared 69.1 percent, also null.

**Pooled SLC2A2, recomputed in the same run for the side by side: HR 0.942 (0.868 to 1.023), p 0.156, q 0.156, I squared 0 percent, on all ten cohorts, 942 patients, 627 deaths. NULL**, reproducing the deepening and grid wave values exactly (HR 0.942, p 0.156), which is the pipeline check passing. Its sensitivity pooling excluding GSE78229 is HR 0.948 (0.871 to 1.031), p 0.213.

Reading, plainly: the identity score does not earn a survival line. Its pooled estimate leans protective, but it is not significant, and unlike SLC2A2's homogeneous null (I squared 0 percent, every cohort near the same small effect), the identity result is heterogeneous: four cohorts (GSE183795, GSE62452, GSE78229, TCGA-PAAD) show significant protective associations on their own, while GSE71729 and GSE79668 lean the other way and GSE28735 and GSE85916 sit at 1.0. A pooled number over that spread is an average of disagreeing cohorts, not a settled effect, and it is reported as a null with heterogeneity, not as a near miss. The two cohorts that cannot contribute, GSE57495 and GSE21501, fail for the same measurement reason as in test (b)'s family: their held probe maps (GPL15048 and GPL4133, built by the replication wave for its 23 genes) contain no FOXA2 and no NEUROD1 probe, so the six gene score cannot be built there; their SLC2A2 fits run normally and are in the SLC2A2 pooling.

## What could not be tested, with exact reasons

* **Subtype in GSE183795.** The cohort's held GPL6244 annotation maps 14 of the 16 PurIST genes; the two missing genes are BCAR3 and REG4, and the reason is in the data file itself: the transcript cluster rows for those genes (7917754 and 7919067 in the GPL6244 annotation) are absent from the held GSE183795 series matrix, while the same rows are present in the other GPL6244 matrices. PurIST requires all eight pairs, so no call is made. The cohort's identity score and survival fits are unaffected and are reported above.
* **Subtype in GSE57495 and GSE21501.** None of the 16 PurIST genes is measurable from held data: the only held probe maps for their platforms (GPL15048 and GPL4133) are the replication wave's maps for its 23 mission genes, no full platform annotation for either platform is held, and downloading one was outside this wave's data rule (held data, plus the classifier's own published specification). Their identity scores are likewise untestable (no FOXA2 or NEUROD1 probe in the held maps), while their SLC2A2 values, which the held maps do carry, are used normally.
* **Identity score in GSE16515 and GSE15471.** MAFA has no probe in the held GPL570 annotation mapping for these cohorts (the same absence the mechanism wave recorded), so the all six genes score cannot be built. Subtype calls and test (a) ran in both cohorts, subject to GSE16515 having no basal like sample.
* **Test (a) in GSE16515.** All 36 tumours are called classical; there is no basal stratum, so no comparison exists to run. That is a result about the calls, reported as such, not missing data.

## Cross check

Every headline number in this report was independently recomputed by a second analyst from the raw and per sample data with separate code, without reading the primary analysis code: 1,838 comparisons, 1,838 in agreement, zero discrepancies. The checker recomputed every PurIST score and call from the per sample expression values, rebuilt every identity score under the all six genes rule, refit every Mann Whitney test and every Benjamini Hochberg family, rederived the TCGA mutation strata directly from the raw MAF files (mutated counts matching case for case), refit every survival Cox model with a hand written Efron implementation and rebuilt both poolings, and matched nine published PurIST basal like probabilities from the patent specification's Table 12 to within 5e-4. Full record: `hidden_files/harvest/subtype_wave/check/CHECK_REPORT.md`.

## Honest limitations

* **PurIST calls are model calls, not ground truth.** Agreement with the published GSE71729 Moffitt calls is 87.2 percent (kappa 0.640) and PurIST calls fewer basal like tumours there (20 against 36). Every subtype result in this wave is conditional on the classifier; a different published classifier would move individual samples, and basal strata are small (3 to 22 per cohort), so per cohort nulls are nulls at that size, not exclusions.
* **Subtype and identity are not independent measurements.** The identity genes are differentiation markers and the classical subtype is the differentiated state, so test (b)'s consistent direction is partly built into the definitions. It confirms coherence; it is not an independent line for either construct.
* **Bulk tissue everywhere.** Subtype, identity, SLC2A2, and mutation strata are all measured on the same bulk tumour mixtures. Tumour purity and residual normal pancreas content can manufacture or mask every association reported here, and no purity adjustment was predeclared in this wave. The KRAS strata result carries this caveat in its strongest form, since KRAS wild type pancreatic tumours are a selected minority.
* **CDKN2A is measured incompletely.** Sequence mutations only; homozygous deletions, the gene's main loss mechanism, are not in the MAF files, so its null is narrow.
* **The identity survival pooling is heterogeneous.** I squared near 70 percent with cohorts on both sides of 1 means the pooled null should not be read as evidence that the score is survival neutral in every setting; it is evidence that no consistent cross cohort association exists in these data.
* **Exploratory throughout.** Tests were predeclared inside this wave and corrections applied as specified, and the cross check was total, but none of this is a validated finding, and nothing here supports a clinical, screening, or treatment claim of any kind.

## What this wave adds up to

Subtype, derived properly from expression for the first time in this mission, gives SLC2A2 a coherent context and no new line: SLC2A2 and the identity programme both run lower in PurIST basal like tumours, consistently in direction and significantly in a minority of cohorts, which is the differentiation gradient the mission has already measured three other ways, now seen along the subtype axis. In TCGA, KRAS mutated tumours carry lower SLC2A2 and a lower identity score at corrected significance, with TP53 nominal and CDKN2A and SMAD4 null, under a purity caveat that keeps the KRAS result at association level. And the identity score's survival test, the last pooled survival question the mission had open for its central construct, comes back null with high heterogeneity, beside SLC2A2's homogeneous null recomputed in the same run: neither the single gene nor the six gene programme it travels with carries a consistent survival association in these cohorts.
