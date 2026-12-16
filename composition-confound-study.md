# Is the shared beta cell shutdown a cell composition artifact?

Pancreas Mission falsification study, December 16, 2026. Exploratory throughout. Free public data only, all of it already on disk from earlier harvest waves. No emails, no applications, no signups, no contact with anyone. There are no cure claims and no recommendations to any person anywhere in this document.

Code and numeric results: `hidden_files/harvest/composition_wave/` in this goal workspace (`analysis.py`, `marker_scores.csv`, `marker_genes.csv`, `per_dataset_effects.csv`, `pooled_effects.csv`, `attenuation.csv`, `transporter_levels.csv`, `dataset_notes.csv`, `results.json`, `run_log.txt`). Where any number here and those files disagree, the results files are the record.

## Verdict, up front

**The shared shutdown does not survive as a five gene pattern. Once cell composition is accounted for, only SLC2A2 keeps a significant disease effect on both sides in the primary model, and even SLC2A2 loses its cancer side effect when a stromal score is added, so the clean cross disease signal is mostly composition, with one partially surviving gene whose human beta cell abundance is low.**

Per gene, in one line each:

* **INS: composition artifact likely.** Cancer effect flips sign after adjustment; diabetes effect shrinks by about two thirds and is no longer significant.
* **GCK: composition artifact likely, small residual not excluded.** Vanishes and flips on the diabetes side; shrinks by about two thirds on the cancer side and is no longer significant.
* **MAFA: composition artifact likely.** Shrinks by about two thirds in cancer and by over 90 percent in diabetes; significant on neither side after adjustment.
* **KCNJ11: partially composition, cancer side unresolved.** Vanishes in diabetes. The cancer residual is large on paper but is carried by one dataset and heterogeneity stays above 90 percent, so it cannot be read as a clean residual.
* **SLC2A2: partially composition, survives the primary adjustment on both sides, does not survive the fuller cancer side adjustment.** About one third of the cancer effect and about half of the diabetes effect is composition by this accounting. Adding a stromal score on the cancer side removes the rest. The diabetes side residual is the most robust adjusted signal in the study.
* **IRS1: the shared pattern does not survive.** It stays strongly higher in cancer after every adjustment, including stromal, and vanishes in diabetic islets after beta score adjustment. Whatever IRS1 is doing, these data no longer support calling it cross disease.

## Why this check matters

Study C in `hard-wave-studies.md` found INS, GCK, MAFA, KCNJ11 and SLC2A2 lower in both pancreatic cancer tissue versus normal pancreas and diabetic islets versus healthy islets, with SLC2A2 cleanest (cancer Hedges g minus 0.69, diabetes g minus 1.44, zero heterogeneity on both sides), and IRS1 higher in both. All of those measurements are bulk tissue. A tumour sample contains far fewer beta cells than a normal pancreas sample, and a diabetic islet preparation can differ from a healthy one in beta cell fraction and purity. A gene expressed mainly in beta cells will therefore look downregulated in bulk even if every remaining beta cell expresses it at exactly the normal level. That confound is not a subtle one here; it predicts precisely the pattern Study C found. This study tests it directly.

## Methods

Datasets are exactly Study C's ten, with the same case and control labels, so the unadjusted numbers reproduce Study C and the only thing that changes is the adjustment. Cancer side, tumour versus normal or non tumour pancreas: GSE62165 (118 tumour, 13 normal), GSE15471 (39, 39), GSE16515 (36, 16), GSE28735 (45, 45), GSE62452 (69, 61). Diabetes side, type 2 diabetic versus control islets: GSE25724 (6, 7), GSE38642 (9, 54), GSE41762 (20, 57), GSE76894 (19, 84), E-MTAB-5060 (4, 3, RNA sequencing RPKM). Probe choice follows Study C: exact gene symbol only, highest mean expression probe. For GSE62165 the target genes use the earlier wave's saved probe map so the unadjusted effects match Study C exactly; marker and transporter genes not in that map use the GPL13667 platform table already on disk. Expression is on the log2 scale throughout, with the same scale handling as Study C.

Marker scores, per dataset: each marker gene is z scored across the labelled samples and the score is the mean of the available markers. Beta cell: INS, IAPP, PDX1, NKX6-1, MAFA. Alpha cell: GCG, ARX. Acinar: PRSS1, CPA1, AMY2A. Ductal: KRT19, CFTR, SOX9. Stromal: COL1A1, ACTA2. Availability is recorded per dataset in `marker_scores.csv`. The main gaps: MAFA is absent from GSE15471, GSE16515, GSE25724 and GSE76894; PDX1 is absent from GSE76894; ARX from GSE25724, where the alpha score is GCG alone; ACTA2 from GSE38642, where the stromal score is COL1A1 alone. INS values are missing for part of GSE41762 (finite in 10 diabetic and 38 control samples of the 20 and 57 labelled), handled by using finite values only, as Study C did.

Models, per dataset per target gene (INS, GCK, MAFA, KCNJ11, SLC2A2, IRS1): ordinary least squares of expression on disease status, unadjusted, and adjusted. The primary adjusted model adds the beta cell score on the diabetes side, and the beta cell score plus the acinar score on the cancer side. When the target gene is itself a beta marker (INS, MAFA), it is removed from its own beta score, so no gene is ever adjusted for itself. Sensitivity models: beta score only and acinar score only on the cancer side; an identity only beta score (IAPP, PDX1, NKX6-1, excluding the regulated INS and MAFA for every target); beta plus acinar plus stromal on the cancer side; and diabetes pooling without GSE41762, which likely shares donors with GSE38642.

Effect sizes are standardised the same way before and after adjustment: the disease coefficient divided by the pooled within group standard deviation of the gene, with the Hedges small sample correction. The unadjusted standardised effect is therefore Study C's Hedges g, and the adjusted one is on the identical scale, so attenuation percentages are meaningful. Pooling is DerSimonian Laird random effects per disease, as in Study C. One technical note: Study C pooled with the Hedges g variance formula while the adjusted effects carry regression standard errors. Both unadjusted poolings are in `pooled_effects.csv`; they differ only slightly except for IRS1 in diabetes (g plus 0.67 with Study C weights, plus 0.79 with regression weights, because that pooling is heterogeneous). Attenuation percentages use the regression weighted unadjusted value so the comparison is like with like, and the table below shows Study C's published value.

## How composition shifts between disease and control

Pooled marker score shifts, disease minus control, in Hedges g units:

| Score | Cancer, tumour vs normal pancreas | Diabetes, diabetic vs control islets |
|---|---|---|
| Beta cell | minus 1.41, p 1.9e-12, I squared 68% | minus 1.17, p 5.1e-13, I squared 2% |
| Alpha cell | minus 0.46, p 5.5e-06, I squared 0% | minus 0.46, p 0.025, I squared 36% |
| Acinar | minus 0.74, p 1.5e-07, I squared 43% | plus 0.25, p 0.12, I squared 11% |
| Ductal | plus 0.71, p 2.5e-05, I squared 60% | plus 0.47, p 0.0018, I squared 0% |
| Stromal | plus 2.00, p 6.3e-05, I squared 94% | plus 0.05, p 0.82, I squared 52% |

Per dataset beta score shifts (g): cancer GSE62165 minus 2.02, GSE62452 minus 1.51, GSE28735 minus 1.60, GSE16515 minus 1.24, GSE15471 minus 0.77. Diabetes GSE76894 minus 1.36, GSE41762 minus 1.25, GSE38642 minus 1.13, E-MTAB-5060 minus 1.39, GSE25724 minus 0.21. Full per dataset scores for all five cell types are in `marker_scores.csv`, and individual marker genes in `marker_genes.csv`.

Read plainly: the confound is large and in exactly the predicted direction. On the cancer side the beta score falls by 1.41 standard units while the stromal score rises by 2.00 and the ductal score by 0.71; tumour tissue has replaced normal pancreas, endocrine and acinar alike (alpha minus 0.46, acinar minus 0.74). Any beta cell gene measured in bulk starts with a large composition tailwind toward looking downregulated. On the diabetes side the beta score falls by 1.17 with almost no heterogeneity, the alpha score also falls (minus 0.46, so this is not a simple beta to alpha swap inside the islet), the ductal score rises (plus 0.47, consistent with lower islet purity or more ductal contamination in diabetic preparations), and acinar and stromal scores do not move significantly. A beta score shift of that size in diabetic islets is itself ambiguous: it can mean fewer beta cells per preparation, beta cells that have lost identity marker expression, or both, and bulk data cannot separate those. That ambiguity cuts both ways in what follows, and the limits section states it honestly.

## Adjusted versus unadjusted, side by side

Pooled effects. Unadjusted is Study C's published pooling, reproduced exactly by this code. Adjusted is the primary model: beta score in diabetes, beta plus acinar scores in cancer. Attenuation is against the regression weighted unadjusted pooling on the same scale.

Cancer, tumour versus normal pancreas:

| Gene | Unadjusted g (p) | Adjusted g, 95% CI (p) | Attenuation | Adjusted I squared |
|---|---|---|---|---|
| INS | minus 0.46 (0.0083) | plus 0.21, minus 0.41 to plus 0.83 (0.51) | over 100%, sign flips | 90% |
| GCK | minus 1.09 (1.2e-05) | minus 0.38, minus 0.84 to plus 0.08 (0.11) | 66% | 83% |
| MAFA | minus 0.71 (1.3e-08), k 3 | minus 0.25, minus 0.62 to plus 0.12 (0.18) | 65% | 35% |
| KCNJ11 | minus 1.25 (0.0015) | minus 0.56, minus 1.30 to plus 0.18 (0.14) | 56% | 93% |
| SLC2A2 | minus 0.69 (2.4e-11) | minus 0.46, minus 0.75 to minus 0.17 (0.0021) | 34% | 33% |
| IRS1 | plus 1.61 (1.0e-08) | plus 1.22, plus 0.44 to plus 1.99 (0.0021) | 25% | 91% |

Diabetes, diabetic versus control islets:

| Gene | Unadjusted g (p) | Adjusted g, 95% CI (p) | Attenuation | Adjusted I squared |
|---|---|---|---|---|
| INS | minus 1.01 (3.2e-09) | minus 0.37, minus 0.86 to plus 0.12 (0.14) | 64% | 56% |
| GCK | minus 0.63 (3.1e-05) | plus 0.18, minus 0.07 to plus 0.42 (0.16) | over 100%, sign flips | 0% |
| MAFA | minus 0.98 (2.8e-06), k 3 | minus 0.08, minus 0.38 to plus 0.21 (0.58) | 92% | 0% |
| KCNJ11 | minus 0.81 (7.2e-05), k 3 | plus 0.04, minus 0.27 to plus 0.35 (0.81) | over 100%, sign flips | 0% |
| SLC2A2 | minus 1.44 (2.1e-18) | minus 0.67, minus 1.10 to minus 0.24 (0.0021) | 54% | 56% |
| IRS1 | plus 0.67 (0.0092) | plus 0.19, minus 0.31 to plus 0.69 (0.46) | 76% | 61% |

Per dataset adjusted effects are in `per_dataset_effects.csv`. The patterns worth naming: SLC2A2 adjusted effects are negative in all five cancer datasets (minus 0.12 to minus 1.07) and all five islet sets (minus 0.09 to minus 1.46), with the smallest diabetes residual in GSE38642, the set with only 9 diabetic donors. KCNJ11's cancer residual is one dataset: GSE62165 adjusted minus 2.11 against minus 0.43, minus 0.49, plus 0.11 and plus 0.06 in the other four. INS adjusted cancer effects flip positive in the two sets where the unadjusted effect was weakest or reversed, which is what overadjustment against a noisy, highly collinear score looks like, and its adjusted interval is correspondingly wide.

Sensitivity models, pooled:

* **Identity only beta score** (IAPP, PDX1, NKX6-1; plus acinar in cancer): SLC2A2 still survives on both sides, cancer minus 0.32 (p 0.036) and diabetes minus 0.71 (p 0.002). INS diabetes minus 0.43 (p 0.074) and GCK cancer minus 0.30 (p 0.053) sit just past the significance line. Everything else stays non significant. So the headline does not depend on including the regulated INS and MAFA in the score, though those two borderline residuals are real features of the data and are why INS and GCK are called artifact likely rather than artifact proven.
* **Beta plus acinar plus stromal, cancer side:** SLC2A2 falls to minus 0.17 (95% CI minus 0.67 to plus 0.32, p 0.50, I squared 69%), GCK to minus 0.08, KCNJ11 to minus 0.18, INS to minus 0.08, MAFA flips to plus 0.15, and only IRS1 survives, at plus 0.66 (p 0.0005). In other words, on the cancer side the entire five gene shutdown is explainable by the three composition scores together, and the primary model's SLC2A2 residual was standing in for tumour purity and stroma that the beta and acinar scores had not fully captured. Collinearity is high in this model (disease status R squared on the covariates 0.32 to 0.68 per dataset), so its intervals are wide and it cannot prove the residual is exactly zero. It does show the cancer side residual is not robust to a fuller composition accounting.
* **Diabetes without GSE41762:** SLC2A2 adjusted minus 0.75 (p 0.022, k 4). INS adjusted minus 0.53 (p 0.088). GCK, MAFA, KCNJ11 and IRS1 remain non significant. The diabetes side SLC2A2 residual does not depend on the possibly overlapping set.
* **Cancer beta only versus acinar only:** acinar adjustment alone barely moves the beta cell genes (SLC2A2 minus 0.55, GCK minus 1.04, KCNJ11 minus 1.09, all still significant), while beta adjustment alone does most of the work (SLC2A2 minus 0.50, p 0.00018). The operative confound on the cancer side is the endocrine and stromal replacement, not acinar loss by itself.

## SLC2A2 abundance in human tissue, from our own data

SLC2A2 encodes GLUT2, the main glucose transporter of rodent beta cells, with much lower expression reported in human beta cells, where SLC2A1 and SLC2A3 dominate. What our own data can and cannot say about that needs care. On microarrays, signal levels are not comparable across genes, because each probe has its own binding affinity; a lower log2 value for SLC2A2 than for SLC2A1 on the same array is suggestive and nothing more. With that caveat stated, the array pattern is consistent in every set: in control islets the median log2 SLC2A2 signal sits 0.78 to 2.96 below SLC2A1 and 0.32 to 1.56 below SLC2A3, and in normal pancreas samples it sits 0.98 to 2.60 below SLC2A1 and 2.05 to 3.88 below SLC2A3, with normal pancreas median log2 SLC2A2 values of 3.62 to 4.61, close to array background on those platforms. Full numbers per dataset and group are in `transporter_levels.csv`.

The one set that supports a genuine relative abundance reading is E-MTAB-5060, whole islet RNA sequencing in RPKM, and it is small: 4 diabetic and 3 control donors. Median RPKM in control islets: SLC2A1 11.60, SLC2A3 2.78, SLC2A2 2.22. In diabetic islets: SLC2A1 10.76, SLC2A3 2.03, SLC2A2 0.96. So in the only directly comparable measurement on disk, SLC2A2 is expressed in human islets at roughly one fifth the level of SLC2A1 and slightly below SLC2A3 in controls, falling to under one tenth of SLC2A1 in diabetic islets, while SLC2A1 itself barely moves. That is consistent with the known species caveat in direction and rough size: SLC2A2 is present and diabetes responsive in human islets in these data, but it is not the dominant transporter, and any mechanism story built on it has to carry that. No RNA sequencing set with normal pancreas is on disk, so the normal pancreas side of the abundance question rests on the caveated array signals alone.

## Verdicts per gene

* **INS, composition artifact likely.** Adjusted cancer plus 0.21 (p 0.51), adjusted diabetes minus 0.37 (p 0.14), attenuation 64 percent in diabetes and a sign flip in cancer. The identity score sensitivity leaves a borderline diabetes residual (minus 0.43, p 0.074), so a small within beta cell INS reduction in diabetes is not excluded. It is not established either.
* **GCK, composition artifact likely, small residual not excluded.** Adjusted diabetes plus 0.18 (p 0.16), a full sign flip with zero heterogeneity, which is the cleanest artifact signature in the study. Adjusted cancer minus 0.38 (p 0.11), and minus 0.30 (p 0.053) under the identity score, so a modest cancer side residual remains possible but unproven, and it disappears entirely once the stromal score is added (minus 0.08).
* **MAFA, composition artifact likely.** Adjusted cancer minus 0.25 (p 0.18), adjusted diabetes minus 0.08 (p 0.58), attenuation 65 and 92 percent. MAFA is itself a beta identity marker, so part of this verdict is built into the design even with the leave one out score; the identity score sensitivity, which excludes MAFA from every score, gives the same answer (cancer minus 0.23, diabetes minus 0.16, both non significant).
* **KCNJ11, partially composition, cancer side unresolved.** Adjusted diabetes plus 0.04 (p 0.81): artifact, cleanly. Adjusted cancer minus 0.56 (p 0.14) with I squared 93 percent, carried by GSE62165 alone, and minus 0.18 once stromal adjustment is added. These data cannot distinguish a real cancer side KCNJ11 residual in one cohort from composition that the scores capture imperfectly there.
* **SLC2A2, partially composition, survives primary adjustment on both sides, does not survive fuller cancer side adjustment.** Adjusted cancer minus 0.46 (p 0.0021) and adjusted diabetes minus 0.67 (p 0.0021), attenuation 34 and 54 percent, robust to the identity score on both sides and to dropping GSE41762 in diabetes. But beta plus acinar plus stromal adjustment takes the cancer side to minus 0.17 (p 0.50). The honest summary is that the diabetes side residual is the strongest adjusted signal here, the cancer side residual is composition sensitive, and the cross disease claim therefore rests on the weaker of its two legs. Combined with the low human islet abundance above, SLC2A2 remains a lead worth cell type resolved data, not a settled shared mechanism.
* **IRS1, shared pattern does not survive.** Adjusted cancer plus 1.22 (p 0.0021), and plus 0.66 (p 0.0005) even with stromal adjustment, so the cancer side increase is not composition in any accounting tried here, though it is heterogeneous (I squared 91 percent primary, 50 percent with stromal) and bulk data cannot say which cells express it. Adjusted diabetes plus 0.19 (p 0.46), attenuation 76 percent. One sided, not shared.

## Power and limits, stated plainly

* **Few datasets, some small.** Five sets per side, three for MAFA and for KCNJ11 in diabetes. E-MTAB-5060 has 7 donors total and GSE25724 has 13; both carry wide intervals and the pooling leans on the larger sets. Adjusted intervals are wide throughout: the study can show that effects shrink a lot under adjustment, and for most genes it cannot rule out residuals of a few tenths of a standard unit. Non significant after adjustment means not established, not proven zero.
* **The scores are proxies, and proxy error leaves residual confounding.** A marker score measures beta cell fraction with noise, so adjustment removes only part of the composition effect even if composition is the whole story. That biases toward finding residuals. SLC2A2's diabetes residual could still be composition that the score failed to capture, and the stromal sensitivity shows exactly that happening on the cancer side.
* **Overadjustment biases the other way.** The beta score genes are themselves regulated in disease. If diabetic beta cells lose identity, PDX1, NKX6-1, IAPP, INS and MAFA fall inside each cell, the score falls with them, and adjusting for the score removes genuine within cell regulation along with composition. The identity score sensitivity narrows but does not close this gap, because identity markers are the very genes dedifferentiation would move. Bulk data cannot separate fewer beta cells from beta cells that have stopped looking like beta cells. Only cell type resolved data can, and none is in the free harvest.
* **Collinearity.** Disease status and the composition scores are strongly correlated by construction of the problem: R squared of disease on the primary covariates runs 0.14 to 0.48 per dataset, and 0.32 to 0.68 in the stromal model. Adjusted estimates are therefore imprecise and occasionally unstable, as the INS sign flips show.
* **Design inheritances from Study C.** Paired tumour and normal designs were analysed unpaired for consistency, GSE15471 carries technical replicates, two islet sets likely share donors (handled by the sensitivity pooling), platform annotations are of varying age, and AMY2A shares annotated probes with AMY1A on array platforms, so the acinar score's amylase component is a combined amylase signal there.
* **Cross gene abundance on arrays is not quantitative**, as stated in the transporter section. The RPKM comparison rests on 7 donors from one set.
* **Exploratory.** Six genes, several models, no multiplicity correction across the sensitivity family. The primary model was fixed before running; the stromal model was added after seeing the primary results and is labelled a sensitivity for that reason, even though it changes the cancer side reading.

## What this changes for the mission

Study C's shared shutdown should no longer be quoted as a five gene cross disease pattern. Four of the five downward genes are explained, wholly or mostly, by the changing cellular makeup of the bulk samples, and IRS1's shared increase collapses to a cancer only increase. What remains is narrower and more defensible: SLC2A2 is lower in diabetic islets beyond what beta cell composition scores explain, robustly across the sensitivities tried on that side, at low absolute abundance relative to SLC2A1; and its cancer side counterpart is real in bulk but not separable from tumour composition with the data on disk. The next evidence that would actually settle this is cell type resolved expression, single cell or sorted beta cell, in both diseases, which is not in the free harvest yet. Until then, the composition explanation is the default for the shared pattern, and SLC2A2 is a partially surviving lead, not a confirmed shared mechanism.
