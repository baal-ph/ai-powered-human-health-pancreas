# Hard wave studies: a real classifier, a national timing count, and a two disease expression atlas

Pancreas Mission study wave, December 15, 2026. Brody's order was to study harder. All three studies ran on data already harvested from free public posting. No emails, no applications, no signups, no contact with anyone. Every hypothesis below was fixed in advance in the wave brief. Null results are reported as plainly as positive ones. Everything in this wave is exploratory. There are no cure claims and no screening readiness claims anywhere in this document.

Full code and numeric results for all three studies sit under `hidden_files/harvest/hard_wave/` in this goal's workspace, in the subfolders `study_a_debernardi/`, `study_b_czech/`, and `study_c_atlas/`. Each subfolder holds its own section report, and where any number here and a section report disagree, the section report and its results files are the record.

## Verdicts, up front

* **Study A, the Debernardi urinary biomarker classifier: it works as a classifier on this dataset, and the dataset cannot prove screening value.** The four marker panel separates pancreatic cancer from non cancer at AUC 0.866 and from benign pancreatic disease at AUC 0.826, honestly evaluated with nested cross validation. At 95 percent specificity it catches about half the cancers against all non cancer and about a third against benign disease alone. The panel beats the single best marker, LYVE1, modestly on AUC and more clearly at high specificity. Most of the panel signal is already in LYVE1.
* **Study B, the Czech national timing count: the early detection opportunity is real and bounded, and now it has exact national numbers.** Of 2,547 pancreatic cancer cases diagnosed in Czechia in 2022, 12.52 percent under the broad diabetes definition and 11.07 percent under the narrow one had new onset diabetes within 3 years before diagnosis. That is the ceiling of what any new onset diabetes based strategy could reach in that population. The other roughly 88 percent had long standing diabetes only, diabetes only after diagnosis, or no diabetes recorded, and no strategy built on the new onset signal can reach them.
* **Study C, the two disease expression atlas: a shared shutdown of the insulin producing machinery is the clearest cross disease pattern.** Six of the 23 predeclared pathway genes move in the same direction in cancerous pancreas and in diabetic islets, five of them downward, and they are the core beta cell genes. Twelve genes move in cancer only, one in diabetes only, two in opposite directions on fragile evidence, and two show no clear movement. GCGR, treated as an ordinary gene in this wave, is cancer only, with no cross disease pattern.

## Study A: a real early detection model on real patients

Data: the Debernardi 2020 urinary biomarker dataset, 590 patients verified row by row against the published paper in the harvest audit: 183 controls, 208 patients with benign pancreatic disease, and 199 pancreatic cancer cases. The panel is the four urinary markers creatinine, LYVE1, REG1B, and TFF1.

Design, fixed before modelling: nested cross validation, 5 outer folds by 5 inner folds, stratified, seed 20261215. Imputation, log transform, scaling, hyperparameter tuning, and single marker selection all happened inside training folds only. Models were L2 regularised logistic regression as the primary model and a fixed setting random forest. Metrics are pooled out of fold predictions with 95 percent confidence intervals from 2,000 stratified bootstraps. Two tasks were predeclared: pancreatic cancer versus all non cancer, and the harder pancreatic cancer versus benign pancreatic disease only.

| Task | Model | AUC (95% CI) | Sensitivity at 90% specificity | Sensitivity at 95% specificity | Sensitivity at 99% specificity | Brier score |
|---|---|---|---|---|---|---|
| Cancer vs all non cancer (n 590) | Panel logistic | 0.866 (0.835 to 0.895) | 0.633 | 0.513 | 0.241 | 0.137 |
| Cancer vs all non cancer | Panel random forest | 0.881 (0.851 to 0.907) | not headlined | 0.442 | not headlined | not headlined |
| Cancer vs all non cancer | Single best marker (LYVE1) | 0.847 (0.813 to 0.876) | not headlined | 0.382 | not headlined | not headlined |
| Cancer vs benign only (n 407) | Panel logistic | 0.826 (0.788 to 0.864) | 0.558 | 0.362 | 0.266 | 0.170 |
| Cancer vs benign only | Panel random forest | 0.821 (0.781 to 0.860) | not headlined | 0.357 | not headlined | not headlined |
| Cancer vs benign only | Single best marker (LYVE1) | 0.811 (0.768 to 0.849) | not headlined | 0.357 | not headlined | not headlined |

Panel versus single marker, on identical splits: LYVE1 was selected inside the training data in all 10 outer folds, so the comparator is LYVE1 throughout. The panel's AUC advantage is small (0.866 against 0.847, and 0.826 against 0.811, with overlapping intervals). The advantage at the operating points that matter for screening is larger: at 95 percent specificity in the first task, the panel catches 51.3 percent of cancers against LYVE1 alone at 38.2 percent. The honest summary is that LYVE1 carries most of the signal and the other three markers add a real but modest amount, concentrated at high specificity.

Calibration: the panel logistic model is well calibrated on its own out of fold predictions (Task A intercept 0.02, slope 1.02; Task B intercept 0.00, slope 1.04). The random forest is mildly miscalibrated in Task A (intercept minus 0.36). The single marker model is poorly calibrated (slopes 2.43 and 2.73, an artefact of heavy shrinkage chosen by the inner cross validation); its ranking is usable and its raw probabilities are not. All of this calibration is measured at the dataset's enriched prevalence and would need full recalibration at any real population prevalence.

Secondary analyses, labelled secondary in the section report: age and sex alone reach AUC 0.728 and 0.731 on the two tasks, which is a confounding warning, not a model. Panel plus age and sex reaches 0.878 and 0.851. An expanded panel adding plasma CA19 9 and REG1A reaches 0.929 and 0.899, but those two markers were measured only in a subset (CA19 9 missing in 240 of 590 rows, REG1A in 284 of 590), so the section report flags the expanded panel as the least trustworthy number in the study. The four panel markers, age, sex, and diagnosis are complete with no missing values.

What this dataset can and cannot prove, stated plainly:

* It is a case control study with deliberately enriched prevalence (199 cancers in 590 people). Real screening populations run near 1 percent prevalence or below. At a hypothetical 1 percent prevalence, the section report's worked example shows only about 9 percent of positive results at the Task A operating point would be true cancers. AUC survives the design; predictive value does not transfer.
* Spectrum bias is visible inside the study itself: every number falls when the comparison group is benign pancreatic disease instead of a mix including healthy controls, and benign disease is the comparison a real test actually faces.
* The samples are diagnostic, not prediagnostic, on the documentation. Nothing here shows the markers rise before diagnosis, which is the property early detection actually needs.
* The cases are mostly advanced: 76 stage III and 68 stage IIB against 3 stage IA and 12 stage IB. Early stage sensitivity could not be estimated; the counts are too small, and no number in this study should be read as early stage performance.
* Age confounding is strong: cancer cases average 66.2 years against about 55 for non cancer, and age and sex alone reach AUC about 0.73.
* It is a single collection with no external validation cohort. These are honest internal numbers, nothing more.

## Study B: the national timing signal

Data: the Czech Institute of Health Information and Statistics (ÚZIS) deposit on Zenodo, record 21802739, "Occurrence of Diabetes Mellitus Among Pancreatic Cancer Cases," aggregated counts from the Czech National Health Information System for pancreatic cancer cases diagnosed in 2022, stratified by age group and by the timing of diabetes relative to the cancer diagnosis. Two versions are published: version A defines diabetes broadly (any antidiabetic prescription, first diabetes related procedure, and/or first recorded diagnosis or condition), and version B defines it narrowly (at least one antidiabetic prescription, ATC group A10, in the interval).

The timing categories, from the methodology documents: codes 1 to 5 are diabetes diagnosed within 1, 2, 3, 4, and 5 years prior to the cancer diagnosis, read as successive one year bands; code 6 is diabetes 6 or more years prior; code 7 is diabetes after the cancer diagnosis; code 8 is diabetes undiagnosed, meaning no diabetes in the record. The codes behave as a mutually exclusive partition of the cases: age group totals are identical under both versions (21, 337, 1,167, and 1,022, summing to 2,547). The methodology names no single new onset cutoff, so the section report tables every cumulative window from 1 to 5 years and uses the 3 year window as the headline, labelled as an analytic choice. That choice matches the window the wider literature uses for new onset diabetes as a pancreatic cancer signal.

Total cases, identical under both versions: 2,547.

| Category | Version A (broad) | Version B (narrow) |
|---|---|---|
| New onset within 1 year | 184, 7.22% | 169, 6.64% |
| New onset within 3 years | 319, 12.52% | 282, 11.07% |
| Long standing, 6 or more years (code 6) | 909, 35.69% | 618, 24.26% |
| Diabetes after diagnosis (code 7) | 78, 3.06% | 82, 3.22% |
| No diabetes recorded (code 8) | 1,114, 43.74% | 1,470, 57.71% |

The opportunity in plain numbers: at the 3 year window, a detection strategy built on new onset diabetes could in principle reach 125 of every 1,000 pancreatic cancer cases under version A, or 111 of every 1,000 under version B. It structurally cannot reach the rest: 875 per 1,000 under A and 889 per 1,000 under B had long standing diabetes only, diabetes only after their diagnosis, or no diabetes recorded. Widening the window to 5 years raises the reachable share only modestly, and every widening also widens the pool of people with new onset diabetes who would need to be checked to find those cases, which this deposit cannot size.

Definition sensitivity is honest and informative: the two definitions disagree mainly about long standing diabetes (909 cases under A against 618 under B, with the difference moving into the no diabetes column). The new onset counts barely move (319 against 282 at 3 years). The signal this mission cares about is the most stable number in the deposit.

Limitations, stated plainly:

* These are aggregate counts, not patient level records. No stage, no outcomes, and no survival fields exist in the deposit, so nothing here speaks to whether earlier detection in this group would have changed any outcome.
* There is no denominator of people with new onset diabetes who never developed pancreatic cancer, so no predictive value, risk ratio, or false alarm rate can be computed from this deposit alone. It sizes the opportunity among cases; it cannot say how many people would need testing per case found.
* One country, one year: Czechia, 2022. Any use of these shares for another population is an extrapolation and is labelled as such wherever it appears.
* "No diabetes" means no diabetes found in the reimbursed care record, per the methodology's own coverage note. It is a records statement, not a biological certainty.
* No cell is suppressed or blank; all 64 cells carry explicit integers. Genuine zeros appear only in the Under 40 age group, which holds just 21 cases in total, so that group's percentages are flagged as unstable in the results files.

## Study C: the two disease expression atlas

Design, fixed in advance: the same 23 gene diabetes and insulin pathway set used in the earlier waves (INS, INSR, IRS1, IRS2, PIK3CA, AKT2, MTOR, GCK, HNF1A, HNF4A, PDX1, NKX6-1, MAFA, KCNJ11, ABCC8, SLC2A2, TCF7L2, GLP1R, GCGR, AMY1A, AMY2A, CTRB1, CTRB2), tested gene by gene in pancreatic tumour versus normal pancreas sets and in type 2 diabetic versus control islet sets, using Mann Whitney U tests with Hedges g effect sizes, Benjamini Hochberg correction within each set, and DerSimonian Laird random effects pooling per disease. Absent genes are reported absent and were never substituted. GCGR was analysed as one gene among the 23 with no special status. Five cancer side sets and five diabetes side sets carried usable contrasts. GSE78229 was excluded because all 50 of its samples are tumour with no normal group. GSE50398 was excluded because it records only continuous HbA1c with no categorical diabetes field, and a threshold split would be an invented label.

The decision rule, declared in the section report before the classification table and applied mechanically: a side counts as moving when its primary pooled random effects p value is below 0.05. Classes follow from the two sides' directions and significance.

| Class | Genes | Count |
|---|---|---|
| Same direction | INS, IRS1, GCK, MAFA, KCNJ11, SLC2A2 | 6 |
| Opposite directions | CTRB1, CTRB2 | 2 |
| Cancer only | INSR, IRS2, PIK3CA, MTOR, HNF1A, PDX1, NKX6-1, TCF7L2, GLP1R, GCGR, AMY1A, AMY2A | 12 |
| Diabetes only | ABCC8 | 1 |
| No clear movement | AKT2, HNF4A | 2 |

The same direction six are the story of this study. Five of them are lower in both diseases: INS (cancer g minus 0.46, p 0.0083; diabetes g minus 1.01, p 3.2e-09), GCK (minus 1.09; minus 0.63), MAFA (minus 0.71; minus 0.98), KCNJ11 (minus 1.25; minus 0.81), and SLC2A2, the cleanest signal in the atlas (cancer g minus 0.69, p 2.4e-11; diabetes g minus 1.44, p 2.1e-18, with zero heterogeneity on both sides). These are the genes of insulin production and glucose sensing in the beta cell. Both diseases, measured independently in different tissues by different groups, show them turned down. The sixth, IRS1, runs the other way: higher in both (cancer g plus 1.61, p 1.0e-08; diabetes g plus 0.67, p 0.0092), an insulin signalling adaptor rising while the production machinery falls, which reads as compensation rather than contradiction, though that reading is interpretation and is labelled as such.

GCGR's atlas result closes its arc in this mission. It is cancer only: strongly lower in tumour versus normal pancreas (g minus 1.43, p 0.0015, but with very high heterogeneity, I squared 94 percent), and not clearly different in diabetic islets (g minus 0.48, p 0.13; sensitivity pooling minus 0.30, p 0.51). The diabetes side pooling exactly reproduces the previous wave's GCGR islet result, which confirms the two waves are measuring comparably. There is no cross disease GCGR pattern, and nothing in this atlas revives its survival lead.

The fragile and borderline results, flagged rather than buried:

* CTRB1 and CTRB2 sit in opposite directions (lower in cancer, higher in diabetic islets), but the diabetes side loses significance in the sensitivity pooling that drops GSE41762 for likely donor overlap with GSE38642 (p 0.21 and 0.095), and the two genes share annotated probes. The section report calls this a weak suggestion only.
* AMY1A and AMY2A carry numerically identical values on every array platform because the annotation assigns the same probe to both genes; only the E-MTAB-5060 sequencing set separates them. On array sets they are one combined amylase signal, reported as such.
* HNF4A is classified no clear movement under the fixed rule, but its diabetes sensitivity pooling is significant (g plus 0.82, p 0.0088). IRS2 (diabetes p 0.054) and GLP1R (diabetes p 0.056) sit just past the significance line on the diabetes side. All three are flagged in the classification table notes; the rule was not bent for them.
* ABCC8, diabetes only, is one of the strongest single disease signals in the atlas (diabetes g minus 1.10, p 3.6e-12, zero heterogeneity; cancer p 0.089), a sulfonylurea receptor subunit gene whose movement belongs to the islet disease alone in these data.
* MAFA is absent from four sets and KCNJ11 from two on platform grounds, and PDX1 is absent from GSE76894. Absences are recorded per set in the results files.

Limitations, stated plainly: bulk tissue throughout, so tumour samples include stroma and residual normal pancreas and islet preparations vary in purity, and no expression difference here can be assigned to a single cell type. Some of the cancer side signal, especially the digestive enzyme and beta cell genes, partly reflects the loss of normal pancreatic tissue in tumour samples rather than regulation inside cells; the atlas measures tissue level differences and says so. Platform annotations are of varying age, with the amylase and CTRB probe sharing documented above. Two islet sets likely share donors, handled by the sensitivity pooling. Several sets are small, paired designs were analysed unpaired for consistency, GSE15471 carries technical replicates, and the tests are unadjusted where some original authors published covariate adjusted models. Exploratory throughout.

## What this wave adds up to

Three different kinds of evidence now point at the same bounded claim. A real biomarker panel on real patients discriminates pancreatic cancer honestly at AUC 0.83 to 0.87 in internal validation, with its screening limits quantified rather than hidden. A complete national count says the new onset diabetes route to earlier detection tops out near one case in eight, and says exactly which seven in eight it can never reach. And a cross disease atlas says the shared biology between the two diseases concentrates in the insulin production machinery itself, not in the glucagon receptor lead that replication already killed. The mission's next questions are sharper for all three: prediagnostic samples are what the classifier question actually needs, a new onset diabetes denominator is what the timing question actually needs, and cell type resolved data is what the atlas question actually needs. None of those are in the free harvest yet, and this report does not pretend otherwise.

## Files

* Study A: `hidden_files/harvest/hard_wave/study_a_debernardi/` holds analysis.py, results.json, metrics.csv, calibration_bins.csv, oof_predictions.csv, fold_choices.csv, missing_counts.csv, and section_report.md.
* Study B: `hidden_files/harvest/hard_wave/study_b_czech/` holds count_study_b.py, results.json, results_overall.csv, results_by_age.csv, and section_report.md.
* Study C: `hidden_files/harvest/hard_wave/study_c_atlas/` holds analysis.py, per_set_results.csv, pooled_results.csv, pooled_results.json, classification.csv, and section_report.md.
