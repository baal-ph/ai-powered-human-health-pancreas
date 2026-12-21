# PDC label rebuild wave: the large IPMN protein cohort can be read after all, and the sugar gate is lower before cancer

Pancreas Mission, December 21, 2026. Free public sources only. No emails, no outreach, no applications, no signups, no spending. This report tests accompaniment in resected tissue. It does not establish cause, a screening test, or a timeline in patients.

Record: `hidden_files/pdc_label_wave/` in this goal workspace, with the design declared before group values were examined, the retrieved supplements, code, the full label mapping, results, robustness checks, and an independent check that recomputed every headline number from the raw supplement and held annotation and matched the primary analysis exactly.

## Plain answer first

The labels were recovered in full. The original publication's own Supplementary Table S1A names every one of the 155 samples in the large IPMN protein cohort and states what tissue each sample is. With those labels restored, the test that could not run before now runs, and the answer agrees with the earlier microdissected tissue result: the SLC2A2 sugar gate protein is lower in noninvasive precursor lesions than in normal pancreatic ducts, already at low grade, in the largest bulk precursor proteome in the public record.

## How the labels were rebuilt

The cohort is Wang et al., Cancer Cell 2025, "Multi-omic profiling of intraductal papillary neoplasms of the pancreas reveals distinct patterns and potential markers of progression" (DOI 10.1016/j.ccell.2025.08.001; PMID 40882635; PMCID PMC12482137). Its data availability statement names PDC000629 to PDC000633, and its text reports 64 IPMNs, 5 IOPNs, and 76 macrodissected normal duct tissues.

Supplementary Table S1A contains 334 rows keyed by case_id, with sample_type, Diagnosis, Grade, and a paired normal duct or NAT case id field. Joining case_id exactly to the 155 PDC000630 matrix aliquot identifiers matches 155 of 155, with no unmatched identifier and no duplicate on either side. This meets the predeclared source rule: the publication itself maps sample identifiers to tissue groups explicitly. No naming token was decoded or guessed.

The matched composition is 76 normal duct samples (44 labelled normal duct and 32 labelled paired normal duct) and 79 lesion samples (64 IPMN, 5 IOPN, 4 MCN, 5 SCN, and 1 row whose Diagnosis is PDAC). The 64 IPMN, 5 IOPN, and 76 normal duct counts reproduce the paper's stated cohort exactly. Two further supplements corroborate the identifiers: Table S2G carries the 5 IOPN identifiers as data columns, and Table S4C carries 64 IPMN case identifiers, and every one of those identifiers is present in the matrix.

Cross checking against PDC case level fields: for the 73 lesion rows in the design groups, the Supplementary Table S1A diagnosis category agrees with the PDC case primary diagnosis in all 73. Grade agrees with the PDC case tumor grade except for 2 of 62 noninvasive rows. Normal duct rows sit under disease cases in PDC metadata, including neuroendocrine tumour and ductal carcinoma cases, which is exactly why PDC metadata alone could not label them and why the publication table was needed.

## Groups and endpoint

Groups were declared in the design before any SLC2A2 value was examined by group:

- Normal duct: 76 aliquots.
- Noninvasive precursor: IPMN, IOPN, or MCN with low grade or high grade dysplasia, 62 aliquots.
- Invasive associated precursor: IPMN or IOPN with associated invasive carcinoma, 11 aliquots. These are lesion samples from cases with invasive carcinoma, not pure invasive cancer tissue.
- Excluded from the primary family: 5 SCN and 1 PDAC diagnosis row.

The endpoint is the held SLC2A2 log2 precursor area value per aliquot. An aliquot counts as quantified only when that value is present. Tests are two sided Mann Whitney U on quantified values, with rank biserial effect sizes, and Benjamini Hochberg correction across the two primary tests.

## Results

| Arm | Aliquots | Quantified | Detection | Median log2 | Interquartile range |
| --- | ---: | ---: | ---: | ---: | --- |
| Normal duct | 76 | 49 | 64.47 percent | 13.841 | 13.168 to 14.901 |
| Noninvasive precursor | 62 | 26 | 41.94 percent | 12.566 | 11.595 to 13.141 |
| Invasive associated precursor | 11 | 7 | 63.64 percent | 12.839 | 12.700 to 13.758 |

Primary tests:

- Noninvasive precursor versus normal duct: median difference minus 1.274 log2 units, rank biserial minus 0.600, p 2.17e-05, corrected q 4.33e-05. In plain terms, the median quantified SLC2A2 level in precursor lesions is about 2.4 fold lower than in normal ducts, and the protein is also detected less often, 41.94 percent against 64.47 percent (Fisher exact p 0.010).
- Invasive associated precursor versus normal duct: median difference minus 1.002 log2 units, rank biserial minus 0.341, p 0.154, corrected q 0.154. The direction is the same, but with only 7 quantified aliquots this comparison does not reach significance and proves nothing on its own.

Declared sensitivities, unadjusted p values, all in the same direction:

- Noninvasive IPMN only (56 aliquots, 23 quantified) versus normal duct: median difference minus 1.267, rank biserial minus 0.599, p 4.70e-05.
- Low grade precursor (34 aliquots, 16 quantified) versus normal duct: median difference minus 1.206, rank biserial minus 0.533, p 0.0015. The fall is already present at low grade.
- High grade precursor (28 aliquots, 10 quantified) versus normal duct: median difference minus 1.877, rank biserial minus 0.706, p 0.00049.
- The paired sensitivity could not run under the declared floor: 26 noninvasive lesions carry a paired normal duct link, but only 4 pairs are quantified in both arms. Three of those 4 differences are negative. That is descriptive only.

Robustness checks, declared after the primary result and labelled as such:

- Restricting to contributing sites that supplied both normal and precursor samples keeps the result: 20 quantified precursor against 29 quantified normal, median difference minus 1.239, p 0.0018.
- Normalising each aliquot's SLC2A2 value to that aliquot's median protein signal changes nothing material, because the posted matrix is already on a common scale.
- Precursor aliquots are not shallower. They quantify more proteins per aliquot than normal duct aliquots (median 9,016 against 7,655), so the lower SLC2A2 detection in precursors is not explained by thinner measurement.
- Site texture is uneven and is reported plainly. In the JHU subset the quantified fall is large (12 precursor against 6 normal, median difference minus 1.629, p 0.018). In the Kadai subset the quantified values are similar (6 against 12, median difference minus 0.240, p 0.964), while detection there is lower in precursors (6 of 23 against 12 of 30). The pooled result is therefore a mixture of lower abundance where the protein is measured and lower detection where it is not, with the balance differing by site.

## Honest limits

- The abundance tests compare quantified values only. Detection differs by arm, so missing values are not accounted for inside the Mann Whitney tests. If undetected values are mostly low abundance, the quantified only median difference understates the fall. If some missingness is technical, part of the detection gap could be workflow rather than biology. The depth check argues against a simple shallowness explanation, and nothing stronger than that is claimed.
- These are bulk resected tissues. A precursor sample mixes neoplastic epithelium with stroma and other cells, and a normal duct sample is macrodissected duct. Composition differences can move a bulk protein level without any change inside the lesion cells themselves. This result therefore accompanies the microdissected PanIN measurement and the laser microdissected detection pattern; it does not replace them.
- Site mix differs between arms. One site contributed normal ducts only and another contributed lesions only. The both arm site restriction holds, and the Kadai quantified values are flat, so the pooled number should be read as a cohort level accompaniment with site heterogeneity, not as a uniform effect in every centre.
- Normal ducts come from resection specimens, including ducts paired with lesions in the same pancreas. They are not healthy donor pancreas.
- The invasive associated arm is small and its samples are precursor lesions from cases with invasive carcinoma. Its nonsignificant result is a power statement, not evidence of recovery.

## Bottom line

The Phase 3 retry succeeded at the thing it was built to do. The large IPMN bulk proteome that sat unreadable in the public record is readable: the publication's own supplementary table labels all 155 samples explicitly, the labels reproduce the paper's stated cohort counts, and the SLC2A2 test runs at cohort scale for the first time. The sugar gate protein is lower in noninvasive precursor lesions than in normal ducts, median difference minus 1.274 log2 units, corrected q 4.33e-05, already present at low grade, with lower detection in precursors despite deeper overall measurement. That converts the early SLC2A2 fall from one direct microdissected measurement plus a detection pattern into a finding also present in the largest bulk precursor cohort, with site heterogeneity and bulk composition caveats carried in full. No third attempt is needed, and none should be made: the labels are recovered, the question is answered at the level this dataset can answer it, and the remaining uncertainty is biology and tissue composition, not missing labels.
