# Islet cell type atlas study: where in the islet does the diabetes signal live?

Pancreas Mission, Workstream 1, December 17, 2026. Exploratory throughout. Free public data only, downloaded from open posting. No emails, no applications, no signups, no registrations, no contact with anyone. There are no cure claims, no efficacy claims, and no recommendations to any person anywhere in this document.

Code, provenance, and full result tables: `hidden_files/harvest/cellxgene_atlas/celltypes/` in this goal workspace (inspection script and output, primary script, independent check script, per donor by cell type pseudobulk tables from both passes, full results tables, and `check_report.md`). Where any number here and those files disagree, the results files are the record.

## Why this study existed

The beta cell atlas study (`beta-cell-atlas-study.md`) tested the mission's fixed 23 gene set inside beta cells only, in this same CELLxGENE collection (58e85c2f-d52e-4c19-8393-b854b84d516e), and found SLC2A2 lower in type 2 diabetic beta cells (Hedges g minus 1.35, BH corrected p 0.00114), HNF1A lower as the strongest signal in the set (g minus 2.18, BH 0.00017), HNF4A and INS lower, IRS1, IRS2 and AKT2 higher, and ABCC8 a clean null. That left one question open: is that programme a beta cell programme, or does the same thing move in the other cells of the islet? This study runs the identical predeclared method on the collection's integrated file, which carries all annotated cell types from the same 48 donors, and asks the question cell type by cell type.

## Verdict, up front

**The diabetes signal in this gene set lives in beta cells, and only in beta cells.** In the primary test (type 2 diabetic versus healthy donors), beta cells are the only one of the ten testable cell types in which any gene survives Benjamini Hochberg correction, and they reproduce the beta cell study exactly: the same seven survivors, with the same statistics to every reported digit. In alpha, delta, ductal, acinar, endothelial, gamma, immune, stellate and activated stellate cells, not one of the 23 genes survives correction in the primary test.

**SLC2A2 is beta specific here in two independent senses.** Its expression is essentially confined to beta cells in this atlas (10,090 raw counts in beta cells across the whole file, against 227 in ductal, 58 in alpha, 20 in delta, 13 in stellate and 35 in acinar cells), and its diabetic lowering appears only in beta cells. The one nominal lean elsewhere, delta cells at raw p 0.014 (BH 0.32), rests on 20 counts in the entire cell type and carries no information; it is reported as a sparse measurement artifact, not a lean.

**HNF1A is expressed broadly but moves only in beta cells.** Alpha cells carry 5,704 HNF1A counts, ductal 1,089, acinar 993 and delta 611, so those cell types could in principle have shown the effect. None did: HNF1A in alpha g minus 0.17 (BH 1.0), ductal g minus 0.25 (BH 0.92), delta g plus 0.16 (BH 0.99), acinar g minus 0.37 (BH 0.69), against beta g minus 2.18 (BH 0.00017). The HNF1A diabetes pattern is a within beta cell pattern in this atlas, not an islet wide one.

**ABCC8 stays a null in beta cells and gains no corrected support anywhere else.** Its closest approach outside beta cells is ductal (g minus 0.97, raw p 0.016, BH 0.37), which does not survive correction and rests on only 1,623 counts in ductal cells against 586,039 in beta cells. Nothing here changes the beta cell study's reading: ABCC8's bulk diabetes signal gets no support as a within cell effect in any islet cell type tested.

One secondary result outside beta cells does survive correction and is reported in full below, with its caveat attached: in the secondary prediabetic versus healthy comparison only, stellate cells show CTRB1 and CTRB2 higher. Both are acinar digestive enzyme genes measured sparsely in stellate cells (1,262 and 2,446 counts across all stellate cells, against about 2.0 and 4.5 million in acinar cells), the primary diabetic comparison in the same cells shows nothing for either gene (BH 0.25 and 0.26), and ambient acinar RNA is the standing alternative explanation. It is an observation to note, not a finding to build on.

## Data and inspection findings

* File: `integrated.h5ad`, 5,868,428,962 bytes exactly as posted, 245,878 cells, 26,936 features, downloaded in full and verified at the exact byte size before any analysis. Donors: 48, with disease labels `normal` (17 donors), `prediabetes syndrome` (14) and `type 2 diabetes mellitus` (17), matching the posted 17 healthy, 14 prediabetic, 17 type 2 diabetic donors. Every donor carries exactly one label.
* Cell types: the file's own fine annotation, obs column `Annotated_Clusters`, carries 14 types: Acinar (13,400 cells), Activated_Stellate (904), Alpha (74,812), Beta (99,029), Delta (10,770), Ductal (24,290), Endothelial (4,383), Epsilon (179), Gamma (4,347), Immune (1,505), Mast (350), Proliferating_Alpha (725), Schwann (310) and Stellate (10,874). The coarser ontology column `cell_type` (12 values) merges the two stellate types and the two alpha types; the 14 type annotation is used throughout, as the brief's "14 cell types" specifies. Beta cells here number exactly 99,029, the same cells as the beta only file, and the beta results below reproduce that study digit for digit, which independently confirms that the two files and the two pipelines describe the same cells.
* Expression layers: as in the beta only file, the main `X` is a corrected, reintegrated matrix (non integer fraction 0.997 in the sampled rows) and `raw/X` holds integer counts (non integer fraction 0.0). The analysis uses `raw/X` counts, normalises each cell to 10,000 total counts, and takes log2(normalised plus 1) per cell, exactly as the beta cell study did under its predeclared fallback.
* Gene identity: all 23 genes of the fixed set were found exactly once each under `feature_name` in `raw/var`, including NKX6-1. No gene is missing.

## Method (predeclared, identical to the beta cell study, extended per cell type)

* Unit of statistics: the donor, never the cell.
* Per donor by cell type pseudobulk: mean of per cell log2(normalised plus 1) expression across that donor's cells of that type, computed by walking the raw CSR arrays in row blocks without loading the full matrix into memory (peak use well inside the machine's roughly 6 GB working limit; the matrix itself was never held whole).
* Thresholds, stated in advance of looking at results: a donor enters a cell type's tests only with at least 20 cells of that type; a cell type is tested only with at least 4 donors per arm (type 2 diabetic and healthy for the primary test; prediabetic and healthy for the secondary).
* Primary test: two sided Mann Whitney U at donor level, type 2 diabetic versus healthy, run separately inside each cell type. Effect sizes: rank biserial r and Hedges g. Benjamini Hochberg correction across all 23 genes, separately within each cell type's tested set (so each cell type's family is its own 23 genes, exactly as the beta only family was).
* Secondary, labelled secondary: prediabetic versus healthy, identical test, its own BH across 23 within each cell type.
* SLC2A2 and HNF1A received no special status in testing; they get headline reporting only, as before.
* No genome wide run was added. The brief allowed one as an explicitly labelled exploratory supplement; with the mission question answered by the fixed set and every headline number requiring independent recomputation, the genome wide supplement was left out rather than reported half verified. It remains available as follow up work on the same downloaded file.

## Testability, cell type by cell type

Donor counts below are donors passing the 20 cells per donor per type threshold, in the order type 2 diabetic / healthy / prediabetic.

| Cell type | Donors T2D / healthy / prediabetic | Primary verdict | Survivors (primary, T2D vs healthy) |
|---|---|---|---|
| Acinar | 17 / 17 / 14 | no gene survives BH | none of 23 |
| Activated_Stellate | 5 / 8 / 7 | no gene survives BH | none of 23 |
| Alpha | 17 / 17 / 14 | no gene survives BH | none of 23 |
| Beta | 17 / 17 / 14 | SIGNAL | HNF1A lower (g minus 2.18, BH 0.000174), SLC2A2 lower (g minus 1.35, BH 0.00114), IRS1 higher (g plus 1.29, BH 0.00115), HNF4A lower (g minus 1.47, BH 0.00115), IRS2 higher (g plus 1.01, BH 0.010), AKT2 higher (g plus 1.06, BH 0.022), INS lower (g minus 0.96, BH 0.039) |
| Delta | 17 / 17 / 14 | no gene survives BH | none of 23 |
| Ductal | 17 / 17 / 14 | no gene survives BH | none of 23 |
| Endothelial | 15 / 16 / 13 | no gene survives BH | none of 23 |
| Epsilon | 0 / 1 / 0 | NOT TESTABLE | fewer than 4 donors in any arm at 20 or more cells per donor (179 cells in total) |
| Gamma | 13 / 9 / 10 | no gene survives BH | none of 23 |
| Immune | 12 / 12 / 9 | no gene survives BH | none of 23 |
| Mast | 2 / 3 / 1 | NOT TESTABLE | fewer than 4 donors per arm at 20 or more cells per donor (350 cells in total) |
| Proliferating_Alpha | 2 / 4 / 3 | NOT TESTABLE | fewer than 4 donors per arm at 20 or more cells per donor (725 cells in total); the healthy arm alone reaches 4, the diabetic arm does not |
| Schwann | 0 / 1 / 1 | NOT TESTABLE | fewer than 4 donors in any arm at 20 or more cells per donor (310 cells in total) |
| Stellate | 17 / 17 / 14 | no gene survives BH | none of 23 in the primary test; see the secondary note below |

Ten of 14 cell types were testable in both comparisons. Four were untestable for the exact reason in the table: too few donors contribute 20 or more cells of that type in the diabetic arm (and for Epsilon and Schwann, in any arm). Those four are rare populations in islet preparations; the data to test them at donor level are not in this atlas, and no cell level substitute was run, because cell level testing would break the mission's donor level rule.

## The central question, answered directly

Where does the diabetes signal live, cell type by cell type? In this atlas and this gene set: in beta cells, full stop. The seven gene beta cell programme from the earlier study (HNF1A, SLC2A2, HNF4A and INS lower; IRS1, IRS2 and AKT2 higher) reproduces exactly in the integrated file, and no other testable cell type shows a corrected signal for any of the 23 genes in the primary comparison. The closest any non beta cell type comes in the primary test is a best BH of 0.25 (stellate IRS2) to 0.32 (delta SLC2A2, on 20 total counts) to 0.37 (ductal ABCC8), with alpha, the second largest population, nowhere close (best BH 0.91). These are plain nulls in well populated cell types, not near misses: alpha, ductal, acinar, delta and stellate all carry the full 17 versus 17 donor arms, so their tests had the same power as the beta test that produced seven survivors.

Do SLC2A2 and HNF1A stand alone? SLC2A2 stands alone twice over: it is barely expressed outside beta cells in this atlas, so there is effectively no SLC2A2 signal available to move elsewhere, and what little is measured elsewhere does not move. HNF1A stands alone once: it is genuinely expressed in alpha, ductal, acinar and delta cells, at levels that gave those tests something to measure, and it moves in none of them. The shared programme hypothesis, that the beta cell pattern is one visible edge of an islet wide shift, gets no support from any other cell type in either comparison, with the single caveated secondary exception below.

Per gene detail for the three headline genes, primary test (type 2 diabetic versus healthy), every testable cell type:

* SLC2A2: Beta g minus 1.35, raw p 9.9e-05, BH 0.00114, total counts 10,090. Acinar g minus 0.07, BH 0.69, counts 35. Activated_Stellate g plus 0.69, BH 0.73, counts 2. Alpha g plus 0.15, BH 1.0, counts 58. Delta g minus 0.61, raw p 0.014, BH 0.32, counts 20 (sparse; uninformative). Ductal g minus 0.11, BH 0.84, counts 227. Endothelial g plus 0.54, BH 0.60, counts 5. Gamma g minus 0.12, BH 0.83, counts 12. Immune g minus 0.39, BH 1.0, counts 2. Stellate g plus 0.20, BH 1.0, counts 13.
* HNF1A: Beta g minus 2.18, raw p 7.5e-06, BH 0.000174, counts 4,258. Alpha g minus 0.17, BH 1.0, counts 5,704. Ductal g minus 0.25, BH 0.92, counts 1,089. Acinar g minus 0.37, BH 0.69, counts 993. Delta g plus 0.16, BH 0.99, counts 611. Endothelial g plus 0.86, BH 0.60, counts 19 (sparse; uninformative). Gamma g plus 0.24, BH 0.98. Immune g minus 0.39, BH 1.0. Stellate g minus 0.65, raw p 0.036, BH 0.25, counts 28 (sparse in stellate despite the nominal lean). Activated_Stellate g plus 0.36, BH 0.88.
* ABCC8: Beta g plus 0.10, raw p 0.605, BH 0.82, counts 586,039 (well measured null). Ductal g minus 0.97, raw p 0.016, BH 0.37, counts 1,623. Acinar g minus 0.76, raw p 0.033, BH 0.43. Alpha g minus 0.40, BH 0.93, counts 106,874 (well measured, no signal). Delta g plus 0.28, BH 0.99, counts 30,350. Gamma g minus 0.81, BH 0.41. Endothelial g minus 0.13, BH 0.71. Immune g minus 0.12, BH 1.0. Stellate g minus 0.09, BH 1.0. Activated_Stellate g plus 0.65, BH 0.88.

Full per gene numbers (median difference, rank biserial r, Hedges g, raw and BH corrected p, donor counts) for all 23 genes, all ten testable cell types and both comparisons are in `results_by_celltype.csv` (460 tested rows).

## Secondary results: prediabetic versus healthy

Labelled secondary throughout, with its own BH correction per cell type. In beta cells the secondary comparison matches the earlier study: no gene survives (closest HNF1A, raw p 0.0065, BH 0.151). In every other testable cell type but one, no gene survives either; the best corrected values are delta CTRB1 (BH 0.085) and activated stellate CTRB1 (BH 0.089), both short of the line.

The one exception: stellate cells, CTRB1 higher (g plus 1.44, raw p 3.8e-04, BH 0.0044) and CTRB2 higher (g plus 1.70, raw p 2.7e-04, BH 0.0044) in prediabetic versus healthy donors. The caveats, stated plainly: both genes are acinar enzymes (acinar totals about 2.0 million and 4.5 million counts) measured in stellate cells at roughly one thousandth of that level (1,262 and 2,446 counts across all 10,874 stellate cells), so a small amount of ambient acinar RNA or doublets in the stellate annotation could manufacture exactly this pattern; the effect appears only in the prediabetic arm and not in the diabetic arm of the same cells (primary BH 0.25 and 0.26 for the two genes), which a real disease programme would not be expected to do; and the same two genes are the best (non surviving) secondary rows in delta and activated stellate cells too, which is the shape of a preparation wide artifact rather than a stellate specific biology. It is recorded here because it survived the declared correction rule, and it should be read as unconfirmed and probably technical.

## Composition context

Cell numbers contributed per donor differ by group in several types, as they did for beta cells in the earlier study (group totals across donors: beta 23,866 diabetic versus 39,484 healthy versus 35,679 prediabetic cells; alpha 27,423 versus 25,591 versus 21,798; ductal 10,332 versus 7,042 versus 6,916; delta 3,049 versus 4,677 versus 3,044). Pseudobulk values are per cell averages within each donor and type, so differing counts change the precision of a donor's value, not its expected level; the donor level tests are not manufactured by these imbalances. The imbalances themselves are part of the atlas's composition picture and are tabled in full in `cell_counts_by_type_group.csv`.

## Cross check

Every headline number was recomputed by a second, separately written script working from the raw H5AD by a different code path (different block size, bincount accumulation instead of add.at, hand built rank test with normal approximation, exact gamma form Hedges g, independent BH). Full detail in `hidden_files/harvest/cellxgene_atlas/celltypes/check_report.md`. Outcome: per donor by cell type pseudobulk values agree to a maximum difference of 3.9e-14; U statistics and rank biserial r agree exactly; survivor sets are identical in both passes (9 survivors: the 7 beta primary genes plus the 2 stellate secondary genes); the largest raw p difference anywhere is 0.012, confined to the smallest donor arm (activated stellate, 5 versus 8 donors) where the check's normal approximation and the primary's exact test differ most, on rows whose BH values are 0.70 or above in both passes. No headline number in this report rests on a single pass. Two process notes are recorded in the check report for honesty: an anndata backed per type slicing draft of the check was abandoned for I/O slowness before computing anything, and the first completed check run was interrupted by a service restart at about 90,000 rows and rerun from zero.

## Honest limitations

This is one atlas, one collection, analysed by a predeclared method with no covariate adjustment: centre (six islet centres), age, sex, BMI, HbA1c, medication, and islet preparation differences between donors are all unadjusted, exactly as in the beta cell study, and any of them could contribute to donor level patterns in any cell type. The expression source is the file's raw count layer because its main X is a reintegrated matrix; that choice follows the beta study's declared fallback and is stated above, but the two layers are not the same numbers. Several genes are sparsely counted outside their home cell types (SLC2A2 outside beta cells is the extreme case), and tests on sparse genes are uninformative rather than negative; the report flags each headline case. Small populations (gamma, immune, endothelial, activated stellate) carry fewer donors and their nulls are weaker than the full arm nulls in alpha, ductal, acinar, delta and stellate. Four rare types could not be tested at all at donor level. The prediabetic arm, at 14 donors, is the weakest comparison and its nulls are the least informative. BH correction was applied within each cell type's 23 gene family, as briefed; a reader who prefers one correction across all 460 tests should know the beta survivors are strong enough to survive that too at the top of the list (HNF1A raw p 7.5e-06 against a global top rank threshold of 0.05 divided by 460, about 1.1e-04), while the stellate secondary pair (raw p about 3e-04) would not, which is one more reason to read that pair cautiously. All findings are exploratory. Nothing here is a cure claim, an efficacy claim, or a recommendation to any person.
