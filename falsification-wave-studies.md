# Falsification wave studies: ABCC8 and SLC2A2 under deliberate attack

Pancreas Mission study wave, December 16, 2026. All data was already on disk from free public posting. No emails, no applications, no signups, no contact with anyone. Every test in this wave was declared in advance in the wave brief, and the purpose of the wave was the opposite of promotion: to try to kill the mission's two surviving candidates, ABCC8 and SLC2A2. Every headline number was independently recomputed by a second analyst working from the raw data without reading the primary analyst's code, and the cross check outcomes, including the disagreements, are stated beside the results they cover. Everything here is exploratory. There are no cure claims and no efficacy claims anywhere in this document.

Full code and numeric results sit under `hidden_files/harvest/falsification_wave/` in this goal's workspace: `workstream1_abcc8/`, `workstream1_drugline/`, and `workstream2_slc2a2/` hold the primary analyses, and `check_workstream1_abcc8/`, `check_drugline/`, and `check_workstream2_slc2a2/` hold the independent recomputations. Where any number here and a section report disagree, the section reports and their results files are the record.

## Verdicts, up front

* **ABCC8 survives its battery weakened, not intact and not dead.** Its survival association keeps its direction under every leave one cohort out removal, but loses significance when TCGA-PAAD is removed, so it leans on one cohort more than a robust finding should. Its composition test splits by disease: on the cancer side the claim is dead (the adjusted pooled effect reverses sign), and on the diabetes side it is weakened (about two thirds of the effect is composition, a smaller adjusted effect remains). Its HbA1c null is robust to how the composition score is built. Its diabetes status test in GSE79668 is null at that cohort's low power. No subtype hidden effect exists in GSE71729. The SUR1 drug line gives it no support at all.
* **SLC2A2 does not earn a third line.** Under the rule fixed in advance, a subtype or adjusted survival analysis had to reach corrected significance in the consistent direction. None did, in the only cohort that carries subtype calls, and no other cohort can contribute: the one harvested file with TCGA subtype and purity fields contains no SLC2A2 and no patient identifiers to link it with. SLC2A2 keeps its two existing lines and gains nothing here.
* **Cross checks: near total agreement, with the disagreements recorded, not smoothed.** The ABCC8 checker reproduced 83 of 84 numeric comparisons within tolerance; the one outside tolerance is a secondary composition sensitivity whose two versions are both null and are reported side by side below. The drug line checker found zero disagreements across 129 check rows. The SLC2A2 checker found no material discrepancy and confirmed the verdict under every plausible correction family.

## Workstream 1: the ABCC8 falsification battery

ABCC8 entered this wave on one line: a pooled survival association across ten cohorts (hazard ratio 0.893, p 0.0057, corrected q 0.034 within its line, zero heterogeneity), found in the grid wave as an additional row rather than a predeclared gene. Six tests were fixed in advance to attack it.

### (a) Leave one cohort out survival pooling: WEAKENED

The baseline reproduced exactly: HR 0.893 (95 percent interval 0.824 to 0.968, p 0.00569, I squared 0 percent), and the earlier sensitivity pooling without GSE78229 reproduced at HR 0.897, p 0.00981.

| Removed cohort | Pooled HR | p |
|---|---|---|
| GSE71729 | 0.874 | 0.00213 |
| GSE62452 | 0.898 | 0.01215 |
| GSE57495 | 0.894 | 0.00914 |
| GSE21501 | 0.878 | 0.00259 |
| GSE28735 | 0.889 | 0.00480 |
| GSE78229 | 0.897 | 0.00981 |
| GSE85916 | 0.883 | 0.00362 |
| GSE183795 | 0.912 | 0.04422 |
| GSE79668 | 0.889 | 0.00578 |
| TCGA-PAAD | 0.922 | 0.06843 |

No removal reverses the direction: all ten poolings sit between HR 0.874 and 0.922 with heterogeneity at or near zero, so the association is not a mirage created by any single cohort's sign. But removing TCGA-PAAD, the strongest single cohort (HR 0.752, p 0.0058), takes the pooled result across the significance line to p 0.068, and removing GSE183795 leaves only p 0.044. Under the criteria fixed in advance that is weakened: a real directional pattern whose statistical confidence leans materially on one cohort.

**Cross check: supported.** The checker's from scratch Cox implementation reproduced all ten grid wave per cohort ABCC8 fits to within 0.00002 before pooling, then reproduced the baseline and every leave one out pooling, including TCGA-PAAD removal at HR 0.9221, p 0.0684 as the only removal losing significance in its run.

### (b) Subtype adjusted survival in GSE71729: the null survives

GSE71729 is the only locally harvested survival cohort carrying actual subtype calls. Extracted from the raw series matrix for the exact 125 survival samples: classical 89 patients with 57 deaths, basal 36 with 27 deaths, and no unclassified samples in this subset. ABCC8 is null in this cohort before adjustment (HR 1.030, p 0.793, reproducing the grid wave), null after subtype adjustment (HR 1.107, p 0.378), and null inside each subtype (classical HR 1.075, p 0.614; basal HR 1.141, p 0.472). Subtype itself is strongly prognostic (basal versus classical HR 2.020, p 0.0042), so the adjustment had something real to adjust for; it simply does not reveal any hidden ABCC8 effect, in either direction, in this cohort.

**Cross check: supported, every number matched.** The checker re-extracted the subtype calls from the raw matrix itself and confirmed the matrix expression values are identical to the mission's sample file for all 125 samples.

### (c) Composition: cancer DEAD, diabetes WEAKENED

ABCC8's atlas movement was diabetes side only and had never been composition tested. This test ran the composition study's primary adjusted model on ABCC8 in both diseases, in the composition study's own datasets: five cancer sets (tumour versus normal pancreas) and five islet sets (diabetic versus control), with ABCC8 present in all ten. These sets only partly overlap the survival cohorts, and the distinction matters: this test asks whether bulk tissue disease differences in ABCC8 survive composition accounting, not whether the survival association does.

Cancer side: the unadjusted pooled effect was already weak and divided (g minus 0.473, p 0.088, I squared 86 percent, with per dataset signs disagreeing). Under the primary adjustment (beta plus acinar scores) the pooled estimate reverses sign (primary run g plus 0.381, p 0.162). A pooled claim that flips direction when composition is accounted for is dead, and it is recorded that way.

Diabetes side: the unadjusted islet effect was the strongest and most consistent ABCC8 signal in the mission (g minus 1.105, p 1.3e-13, I squared 0 percent). Beta score adjustment removes about two thirds of it (attenuation 67.4 percent) and a smaller effect remains (adjusted g minus 0.360, p 0.039), with the identity only score sensitivity in the same place (g minus 0.464, p 0.011). That is weakened, in the exact sense the composition study taught this mission to use: most of the bulk signal is cell composition, and a residual component may remain at much smaller size.

**Cross check: supported, with two recorded discrepancies, neither changing a verdict.** The checker reproduced the diabetes side to three or four decimals throughout, including the 67.40 percent attenuation. On the cancer primary adjusted pooling the checker obtained g plus 0.406, p 0.134 against the primary's plus 0.381, p 0.162: same sign reversal, same non significance, a small per dataset difference somewhere that neither run could localise further. In the secondary beta plus acinar plus stromal sensitivity, the primary pooled four datasets (g minus 0.014, p 0.935) while the checker, pooling all five, obtained g plus 0.014, p 0.924; the primary's numbers reproduce exactly when GSE62165 is excluded, so the difference is one dataset's inclusion in a secondary sensitivity, with no reason for the exclusion stated in the primary output. Both versions are null. The discrepancy is recorded here rather than resolved by preference, and it touches no verdict: the cancer claim is dead on the primary model in both runs.

### (d) HbA1c under alternative composition scores: the null is ROBUST

The grid wave found ABCC8's raw HbA1c association in GSE50398 (Spearman rho minus 0.381, p 0.00064, n 77) reduced to a null by the primary beta score adjustment (partial rho minus 0.052, p 0.654). This test asked whether that null is an artefact of one score definition. It is not. The identity only score (IAPP, PDX1, NKX6-1) gives partial rho minus 0.083, p 0.476; the first principal component of the five markers gives minus 0.052, p 0.654 (that component carries 72.1 percent of marker variance and correlates 0.9999 with the primary score, so its agreement is expected); and the leave INS out score gives minus 0.066, p 0.569. The Pearson partial correlations agree in every case. No construction tried restores the raw association, so the adjusted null stands as a property of the data, not of the score.

**Cross check: supported.** Every value reproduced, including the raw correlation and all four adjusted variants.

### (e) Diabetes status in GSE79668: NULL at stated power

In the 51 patient cohort (22 with diabetes, 29 without), ABCC8 expression is lower in the diabetes group without reaching significance (medians 5.165 versus 5.752 on the log2 CPM scale, Mann Whitney U 245, asymptotic p 0.162, permutation p 0.163, rank biserial minus 0.232, Cohen d minus 0.438), and its within cohort survival association is null (HR 0.947, p 0.725). This cohort detects only large effects (standardised difference 0.79, survival HR 2.32 at 80 percent power), and the observed difference sits well inside that blind spot, so the correct reading is the narrow one: nothing detected, moderate effects not excluded.

**Cross check: supported.** All values reproduced; the permutation p differs at the third decimal between runs (0.1623 against 0.163 to 0.164), a Monte Carlo and tie definition level difference only.

### (f) The SUR1 drug line: no support, exactly as it sits

ABCC8 encodes SUR1, the regulatory subunit of the beta cell ATP sensitive potassium channel. The predeclared list of compounds acting on that protein was searched in the leap wave's reversal screen rankings (3,921 compounds each for the cancer and diabetes signatures) and in the underlying LINCS libraries, with spelling, salt and synonym variants, and with glyburide and glibenclamide treated as the single compound they are.

Present, and given no support (every reversal q equals 1.0 in both rankings):

| Compound | Cancer rank | Cancer reversal p | Diabetes rank | Diabetes reversal p |
|---|---|---|---|---|
| Glyburide (same compound as glibenclamide) | 1523 | 0.838 | 896 | 0.862 |
| Tolbutamide | 904 | 0.661 | 506 | 0.702 |
| Gliclazide | 780 | 0.597 | 3608 | 1.0 |
| Diazoxide (channel opener, opposite action) | 2333 | 0.948 | 3654 | 1.0 |

Three further sulfonylureas found by the class sweep sit in the same place: tolazamide (ranks 561 and 900), glipizide (688 and 1841), glimepiride (781 and 2507), all q 1.0. Absent entirely, verified in both rankings and both raw libraries rather than scored zero: repaglinide and nateglinide. Glibenclamide is absent only as a name string; the compound is present once, under glyburide, and is not double counted.

Read plainly: the screen contains the classic SUR1 blockers, scores them, and supports none of them in either signature. This is pharmacology context only. A reversal score in mostly non pancreatic cell lines is not a treatment signal in either direction, and nothing in this test is evidence about these compounds in people.

**Cross check: supported with zero disagreements.** The checker re-extracted every rank, p value, score and set count independently (129 check rows), and confirmed the absences in the raw libraries and the natural compounds file.

### ABCC8, after the battery

What remains standing: a survival association that points the same way in all ten cohorts and survives correction, but whose significance depends on TCGA-PAAD more than a settled finding's should; and a diabetes islet effect that survives composition adjustment at roughly one third of its bulk size. What fell: any cancer tissue disease effect beyond composition, any HbA1c association beyond composition, and any drug line support. ABCC8 is a weakened candidate with two partial survivals, not a validated finding, and the honest next evidence for it would have to come from data this harvest does not contain, such as cell type resolved expression or a survival cohort independent of TCGA-PAAD's weight in the pooling.

## Workstream 2: the SLC2A2 third line hunt

The rule was fixed in advance: SLC2A2 earns a third line only if a subtype specific or covariate adjusted survival analysis reaches Benjamini Hochberg corrected significance (q below 0.05) in the consistent direction (HR below 1, the direction of its overall pooled estimate, HR 0.942, itself null at p 0.156). Anything nominal would be reported nominal.

### What the data carries

The inventory across all ten survival cohorts is short. GSE71729 is the only cohort carrying genuine subtype calls together with SLC2A2 expression and survival: Moffitt tumour subtype (classical and basal) and stroma subtype (low, normal, activated) as sample level fields. The other eight GEO cohorts carry stage, grade, TNM, risk group and similar fields, none of which are molecular subtype calls, and none were used as substitutes. The TCGA GDC clinical file carries no subtype, purity or stromal field. One further harvested file, a 130 patient TCGA-PAAD subset (pdac.rda), does carry Moffitt cluster calls and purity measures (absolute purity 0.09 to 0.89), and cannot be used, for two independent reasons verified by byte level inspection: SLC2A2 is not among its 3,018 gene columns, and the file contains no patient barcodes anywhere, so its rows cannot be linked to the mission's TCGA expression and survival table. No harvested survival cohort carries a continuous purity or stromal score usable with SLC2A2, so no such covariate was constructed from expression to fill the gap; that part of the question stays open, stated plainly.

### The tests, in GSE71729

The overall fit reproduces the earlier waves exactly (n 125, 84 deaths, HR 1.030, p 0.803). Strata: classical 89 patients, 57 deaths; basal 36, 27; stroma low 17, 11; stroma normal 30, 18; stroma activated 78, 55. No survival sample was unclassified on either field. The eight predeclared tests, corrected together as one family:

| Test | HR | p | q |
|---|---|---|---|
| Subtype adjusted | 1.103 | 0.420 | 0.592 |
| Within classical | 1.195 | 0.201 | 0.592 |
| Within basal | 0.826 | 0.444 | 0.592 |
| Stroma adjusted | 1.052 | 0.669 | 0.669 |
| Within stroma low | 1.709 | 0.149 | 0.592 |
| Within stroma normal | 0.801 | 0.428 | 0.592 |
| Within stroma activated | 0.928 | 0.612 | 0.669 |
| Subtype and stroma adjusted | 1.121 | 0.347 | 0.592 |

No test reaches even nominal significance. The closest, within stroma low (HR 1.709, p 0.149, on 17 patients), points in the opposite direction to the one the rule required. The adjusted and combined models sit above 1, against the required direction. As context that the subtype calls themselves are real, the basal versus classical covariate is prognostic in the same models (HR 2.000, p 0.0046 in the subtype adjusted model; the checker notes it is HR 1.892, p 0.0099 in the combined model). Pooling within any subtype across cohorts was impossible, because only one cohort contributes to every stratum, and a multi cohort purity adjusted pooling is not defensible from covariates the data does not carry.

**Verdict: third line NOT earned.** SLC2A2 keeps its two lines (composition adjusted atlas effects on both disease sides, and the composition adjusted HbA1c association) and gains no survival based line of any kind: not overall, not within subtype, not adjusted for stroma.

**Cross check: supported, no material discrepancy.** The checker re-extracted the subtype and stroma calls from the raw series matrix, confirmed the matrix survival fields match the mission's sample file for all 125 samples with zero mismatches, refit every model with a hand written Cox implementation (all hazard ratios and p values within 0.0005), and verified the inventory claims independently, including the pdac.rda gene absence and barcode absence. On the correction family, the checker reproduced the stated q range (0.592 to 0.668) for the declared family of eight, and recorded one clarification: the basal covariate's own p value is not part of that family (counting it would be a different family, and under every alternative family the checker tried, including all nine fits, no SLC2A2 test reaches corrected significance either). The verdict does not depend on the family choice.

## Honest limitations

* **The subtype evidence is one cohort.** Every subtype and stroma result in this wave, for both genes, rests on GSE71729 alone, with strata as small as 17 patients and 11 deaths. Nulls there are real nulls at that size, not exclusions of modest effects, and nothing transports automatically to other cohorts.
* **ABCC8's survival fragility is structural.** Its pooled significance leans on TCGA-PAAD, and the bulk expression of a beta cell channel gene in tumour samples partly tracks how much residual normal pancreas a sample contains. The composition test's cancer side result (dead) is consistent with that caution, even though it measures a different contrast in partly different datasets.
* **Composition scores are proxies, in both directions.** Marker mean scores measure cell fractions with noise, which leaves residual confounding, and their genes are themselves disease regulated, which can overadjust. The composition verdicts (cancer dead, diabetes weakened) are the best accounting this data supports, stated with that two sided caveat, exactly as the composition study stated it.
* **One cross check discrepancy could not be fully resolved.** The cancer primary adjusted pooled value differs slightly between the primary and checker runs (plus 0.381 against plus 0.406), and the stromal sensitivity's dataset count differs (four against five, explained by one dataset's inclusion). Both disagreements are inside null territory and change no verdict, and they are recorded in the check reports and here rather than averaged away.
* **GSE79668 remains small.** Its detectable effects (d 0.79, HR 2.32) exceed everything observed in it, for ABCC8 as for every gene before it.
* **The reversal screen is transcriptional geometry in a dish.** Its cell lines are mostly non pancreatic, its compound sets are unions across doses and times, and two of the named compounds rest on a single perturbation set per direction. Its nulls for the SUR1 compounds close a drug line reading of this screen and say nothing about the compounds clinically.
* **Exploratory throughout.** Tests were predeclared within this wave, and correction was applied where the brief required it (the SLC2A2 family) and reported elsewhere as nominal and corrected values side by side, following the mission's earlier convention. Nothing in this wave is a validated finding, and nothing here supports a clinical, screening, or treatment claim of any kind.

## What this wave adds up to

The falsification battery did what it was built to do. Of the two candidates that entered, one, SLC2A2, was tested for the only kind of third line the brief allowed and did not earn it: its survival silence is now thorough, overall, by subtype, and by stromal adjustment, in the only data that can speak to it, and the remaining route to a third line (a TCGA linked subtype and purity analysis) is blocked by the harvested files themselves, not by a result. The other, ABCC8, took damage on almost every front and did not die: its survival direction is unanimous across cohorts while its significance is borrowed from one of them, its islet effect survives composition at a third of its size while its cancer tissue effect does not survive at all, and its drug line is empty. The mission's candidate list is therefore shorter and more honest than it was this morning: SLC2A2 with two lines and a closed survival question, ABCC8 with a weakened survival association and a composition thinned islet effect, and no candidate anywhere in the mission at three lines.
