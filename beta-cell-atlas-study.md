# Beta cell atlas study: are SLC2A2 and ABCC8 lower inside diabetic beta cells?

Pancreas Mission, December 16, 2026. Exploratory throughout. Free public data only, already downloaded from open posting. No emails, no applications, no signups, no registrations, no contact with anyone. There are no cure claims, no efficacy claims, and no recommendations to any person anywhere in this document.

Code, provenance, and full result tables: `hidden_files/harvest/cellxgene_atlas/analysis/` in this goal workspace (primary script, independent check script, per donor pseudobulk table, results tables, and `check_report.md`). Where any number here and those files disagree, the results files are the record.

## Why this study existed

The single cell wave (`single-cell-wave-studies.md`) asked whether SLC2A2 and ABCC8 are lower inside beta cells themselves, diabetic versus healthy donors, and could not answer: the freely posted islet datasets carried too few donors, and the pooled primary test (5 diabetic versus 6 control donors) was structurally incapable of confirming any gene, because its smallest possible p value, 0.0043, sat above the Benjamini Hochberg threshold of 0.0022. SLC2A2 leaned lower in every small dataset (per dataset Hedges g about minus 0.71 to minus 0.73, pooled primary g minus 0.96, raw p 0.178, BH 0.657; sensitivity pool raw p 0.0078, BH 0.169) without ever being confirmable. ABCC8 pointed in inconsistent directions across those datasets. The dataset named then as the one that could settle both questions is the CELLxGENE islet atlas, collection 58e85c2f-d52e-4c19-8393-b854b84d516e, beta cells only, 48 donors. It has now been downloaded in full and analysed with the identical predeclared method. This report is that test.

## Verdict, up front

**SLC2A2: LOWER inside type 2 diabetic beta cells, confirmed at last.** Across 17 type 2 diabetic versus 17 healthy donors, SLC2A2 donor level pseudobulk is lower in diabetic beta cells (median difference minus 0.030 log2 units, rank biserial r minus 0.79, Hedges g minus 1.35, raw p 9.9e-05, BH adjusted p 0.0011). It survives correction across all 23 genes under the rule declared in advance. The lean seen in the small datasets was real, and this dataset was capable of saying so.

**ABCC8: NOT lower inside type 2 diabetic beta cells.** The atlas gives no difference in either direction worth the name (median difference plus 0.057 log2 units, r plus 0.11, g plus 0.10, raw p 0.605, BH adjusted p 0.819). The direction, if anything, leans slightly higher in diabetic donors, opposite to its bulk tissue effect. Combined with the inconsistent directions in the small datasets, the honest reading is now firm: ABCC8's bulk diabetes signal gets no support as a within beta cell effect, and composition, meaning fewer or different beta cells in diabetic islet preparations rather than less ABCC8 per cell, remains the standing explanation on the diabetes side. This is the reverse of the tumour side, where ABCC8 was confirmed lower inside ductal cells themselves.

Per gene headline lines are below; five further genes also survive correction in the primary test and are reported in full, not buried.

## Data and inspection findings

* File: `beta_cells.h5ad`, 2,477,777,480 bytes, 99,029 beta cells, 26,936 features. Cells are the collection's own beta cell reintegration; the file's `cell_type` is a single value, type B pancreatic cell, for every cell.
* Donor identity is carried by obs column `donor_id` (48 donors); disease status by obs column `disease`, with exactly three labels: `normal` (17 donors), `prediabetes syndrome` (14 donors), and `type 2 diabetes mellitus` (17 donors). Every donor carries exactly one label. These match the posted 17 healthy, 14 prediabetic, 17 type 2 diabetic donors exactly.
* Expression layers: the file carries two matrices. `raw/X` holds integer counts (non integer fraction zero). The main `X` is not counts and is not a per cell rescaling of the counts: within a single cell the ratio of X to the raw count varies from gene to gene, and in the first 2,000 cells X carries nonzero values at 36,575 positions where the raw count is zero. X is a corrected, reintegrated matrix. Following the predeclared fallback for exactly this situation, the analysis uses `raw/X` counts, normalises each cell to 10,000 total counts, and takes log2(normalised plus 1) per cell. That choice is stated plainly here and in the code.
* Gene identity: features are Ensembl IDs in the index; all 23 genes of the fixed set were found exactly once each under `feature_name`, including NKX6-1 with its hyphen. No gene is missing from this file.
* One gene is unmeasured in practice: AMY1A totals exactly zero counts across all 99,029 beta cells, so every donor value is zero and its test is degenerate; it is reported as p 1.0 by the standard convention and carries no information. AMY2A is nearly as sparse (148 counts in the whole file). Both are acinar genes included in the fixed set for completeness, and their nulls here mean only that beta cells do not express them.

## Method (predeclared, mirrored from the single cell wave)

* Unit of statistics: the donor, never the cell.
* Per donor pseudobulk: mean of per cell log2(normalised plus 1) expression across that donor's beta cells, computed in backed mode in row blocks without loading the full matrix into memory.
* Donors below 20 beta cells excluded. None failed: per donor beta cell counts run from 582 to 5,294. All 48 donors enter every test they belong to.
* Primary test: two sided Mann Whitney U at donor level, type 2 diabetic versus healthy. Effect sizes: rank biserial r and Hedges g. Benjamini Hochberg correction across all 23 genes. Verdict rule declared in advance: a gene counts as lower (or higher) inside beta cells only if the donor level test survives BH correction in that direction.
* Secondary, labelled secondary: prediabetic versus healthy, identical test, its own BH across 23. Sensitivity only: type 2 diabetic plus prediabetic combined versus healthy, identical test, its own BH across 23.
* SLC2A2 and ABCC8 received no special status in testing; they get headline reporting only.

## Power arithmetic

With 17 versus 17 donors, the smallest two sided Mann Whitney p that can exist is 2 divided by C(34,17), which is 8.6e-10. The BH threshold for the top ranked gene across 23 genes is 0.05 divided by 23, which is 0.00217. The floor sits far below the threshold, so unlike the earlier 5 versus 6 pool (floor 0.0043 against threshold 0.0022, incapable in advance), this test was fully capable of confirming a real effect, and equally capable of returning a clean null that means something. ABCC8's null here is therefore informative, not a power failure.

## Primary results: type 2 diabetic versus healthy, 17 versus 17 donors

Seven of 23 genes survive BH correction. In one line each, diabetic relative to healthy:

* **SLC2A2: LOWER, confirmed.** Median difference minus 0.030, r minus 0.79, g minus 1.35, raw p 9.9e-05, BH 0.0011.
* **ABCC8: no difference.** Median difference plus 0.057, r plus 0.11, g plus 0.10, raw p 0.605, BH 0.819.
* **HNF1A: LOWER, confirmed.** Median difference minus 0.020, r minus 0.90, g minus 2.18, raw p 7.5e-06, BH 0.00017. The strongest signal in the set.
* **HNF4A: LOWER, confirmed.** Median difference minus 0.014, r minus 0.76, g minus 1.47, raw p 1.5e-04, BH 0.0011.
* **INS: LOWER, confirmed.** Median difference minus 0.52, r minus 0.51, g minus 0.96, raw p 0.012, BH 0.039.
* **IRS1: HIGHER, confirmed.** Median difference plus 0.0064, r plus 0.75, g plus 1.29, raw p 2.0e-04, BH 0.0011.
* **IRS2: HIGHER, confirmed.** Median difference plus 0.052, r plus 0.62, g plus 1.01, raw p 0.0022, BH 0.010.
* **AKT2: HIGHER, confirmed.** Median difference plus 0.024, r plus 0.56, g plus 1.06, raw p 0.0059, BH 0.022.

The other 15 genes do not survive correction: KCNJ11 (BH 0.072) and INSR (BH 0.077) lean higher without surviving; MAFA, PDX1, NKX6-1, GLP1R, TCF7L2, GCK, PIK3CA, GCGR, MTOR, CTRB1, CTRB2, AMY2A and AMY1A show no corrected signal. Full numbers for every gene are in `results_all_comparisons.csv`.

A necessary honesty note on scale: several surviving genes are lowly expressed in beta cells in absolute terms. Total raw counts across all 99,029 cells: SLC2A2 10,090, HNF1A 4,258, HNF4A 3,610, IRS1 2,572, against INS at about 600 million and ABCC8 at 586,039. The donor level rank tests are consistent (r of minus 0.79 to minus 0.90 means nearly every diabetic donor sits below nearly every healthy donor), but the absolute per cell differences for the low count genes are small and rest on sparse measurement. INS, by contrast, is both hugely expressed and lower, and ABCC8 is well measured and flat. Read the low count survivors as consistent donor level patterns in sparse genes, not as large per cell changes.

## Secondary and sensitivity results

* Prediabetic versus healthy (14 versus 17), labelled secondary: no gene survives BH correction. The closest is HNF1A, again lower (raw p 0.0065, BH 0.151), with HNF4A (BH 0.349) and SLC2A2 (raw p 0.372, BH 0.713) leaning lower without support. ABCC8 leans lower here (median difference minus 0.133, raw p 0.512, BH 0.842), opposite to its direction in the primary test, which is itself a picture of no stable effect. Nothing in the prediabetic arm can be claimed.
* Sensitivity, type 2 diabetic plus prediabetic versus healthy (31 versus 17): four genes survive, all in the same directions as the primary test: HNF1A lower (BH 0.00041), HNF4A lower (BH 0.0060), SLC2A2 lower (BH 0.026), IRS1 higher (BH 0.041). ABCC8 is flat (raw p 0.983, BH 1.0). The sensitivity pool agrees with the primary test and adds no new survivors.

## Composition context

This file contains beta cells only, so a beta cell fraction of islets cannot be computed from it. What can be reported is beta cells contributed per donor, which differs by group: mean 1,404 per type 2 diabetic donor, 2,323 per healthy donor, 2,549 per prediabetic donor. Diabetic donors contributed fewer beta cells to this atlas. The pseudobulk values are per cell averages within each donor, so differing cell counts change the precision of a donor's value, not its expected level; the donor level test is not manufactured by this imbalance. But the imbalance is itself consistent with the composition pressure the bulk studies worried about, and it is reported here rather than smoothed over.

## Cross check

Every headline number was recomputed by a second, separately written script working from the raw H5AD by a different code path (direct h5py CSR reading, hand built rank test, independent BH and effect size code). Full detail in `hidden_files/harvest/cellxgene_atlas/analysis/check_report.md`. Outcome: per donor pseudobulk values for all 23 genes and all 48 donors agree exactly (maximum difference 0.0); raw p values, BH values, U statistics, rank biserial r and median differences agree exactly in all three comparisons; survivor sets are identical in all three comparisons. The only difference anywhere is Hedges g at or below 7e-05, fully explained by the two correction factor formulas used (standard approximation versus exact gamma form) and touching no reported digit and no verdict. No headline number in this report rests on a single pass.

## What this settles and what it does not

It settles the two questions the small datasets could not. SLC2A2 is lower inside type 2 diabetic beta cells themselves, donor level, corrected, in the largest free beta cell atlas available; the bulk and small dataset leans were pointing at a real within cell difference. ABCC8 is not lower inside type 2 diabetic beta cells in the same data, with a test that was capable of finding it if it were there; its bulk diabetes effect remains unexplained by a within beta cell change, and composition remains the standing candidate explanation. The HNF1A, HNF4A and INS lower results and the IRS1, IRS2 and AKT2 higher results are new observations from this atlas, reported as observations only. Nothing here says why any of these differences exist, and this report claims no mechanism.

## Honest limitations

This is one atlas, one collection, analysed once by a predeclared method with no covariate adjustment: centre (six islet centres), age, sex, BMI, HbA1c, medication (several diabetic donors recorded on metformin or oral agents), and islet preparation differences between donors are all unadjusted, and any of them could contribute to donor level patterns. The expression source is the file's raw count layer because its main X is a reintegrated matrix; that choice is declared above and follows the predeclared fallback, but a reader who prefers the posted X should know the two layers are not the same numbers. Several surviving genes are sparsely counted in beta cells, as flagged in the results. The prediabetic arm, at 14 donors, is the weakest of the three comparisons and its nulls are the least informative. All findings are exploratory. Nothing here is a cure claim, an efficacy claim, or a recommendation to any person.
