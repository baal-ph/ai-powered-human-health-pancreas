# WGBS precursor methylation wave: the laser captured PanIN dataset, read at last

## Plain verdict first

The dataset that could not be read before has now been read. In purified laser captured tissue, the NEUROD1 shore methylation gain is already present in PanIN, the precancer lesion, at clear size, and it grows much larger in cancer. That confirms in purified epithelium what the earlier bulk tissue data suggested.

For SLC2A2 the picture is different from the bulk tissue story and more complicated. In PanIN, methylation at the SLC2A2 island is much higher than in normal duct, and the north shore is also higher on the smoothed measure, though the raw count measure for the shore does not reach significance. In cancer, both SLC2A2 sets sit close to normal duct. So in this dataset the SLC2A2 methylation gain is a PanIN stage feature that is not carried through at the same size into cancer, which is the opposite order from the bulk tissue result, where the shore gain appeared only in cancer. The two datasets measure different tissue mixtures, and this report does not pretend they agree. It records both, with the purified tissue result now on the table.

Nothing here claims cause, screening value, or a timeline in patients. These are resected tissue accompaniments from 18 patients, and sample counts are not independent patient counts.

## What was read and how

GSE222147 is whole genome bisulfite sequencing of laser captured acini (8 samples), non neoplastic ducts (7), PanIN lesions (14) and pancreatic cancer lesions (6), 35 samples in total. GEO posts one supplementary file, a 6,157,718,740 byte gzipped R bsseq object, with no per CpG tables. The first attempt in this mission spent a full work block on it and produced no verdict. The blockers were exact: the object is gzipped twice, once by R and once for posting, and single thread decompression of the roughly 10.9 billion byte uncompressed stream ran at about 4 megabytes per second on this loaded machine, so a naive pass could not finish inside the allotted time, and the extracted values were held only in memory, so nothing survived the stop.

The second attempt fixed both. A streaming parser from the first attempt had already mapped the object structure and recorded the uncompressed offsets of the row position vector and the three assay matrices. This attempt decompressed both gzip layers with a faster inflate library, streamed the object once in bounded chunks, and pulled only the 184 CpGs inside the two declared extraction windows, writing each assay to disk as a checkpoint the moment it was extracted. Peak memory was 205 megabytes. The full extraction, position scan through smoothed assay, took 1,467 seconds. Sample identity was verified from the object itself: the 35 sample titles appear twice in the object head, in identical order, immediately before the first assay matrix, and that order gives group counts of 8 acini, 7 duct, 14 PanIN and 6 cancer, matching GEO exactly. Assay identity was verified from the values: the first matrix never exceeds the second, the second is coverage with a minimum of 2, and the third is the smoothed coefficient on the logit scale, converted back to a proportion with the logistic transform named in the object.

## Design, declared before values were examined

The design was written on December 21, 2026 before the object was opened, and is held at hidden_files/wgbs_wave/DESIGN_PREDECLARED.md. Sets follow the frozen probe discipline of the earlier waves. SLC2A2 island is chr3 170746073 to 170746292 and its north shore is the two kilobases below it, chr3 170744073 to 170746072. NEUROD1 island is chr2 182547874 to 182549177 and its north shore is chr2 182545874 to 182547873, with the recorded caveat that this island sits about two and a half kilobases upstream of the NEUROD1 transcription start. The endpoint per sample and set is the mean smoothed methylation over CpGs in the set, with a floor of at least 10 CpGs for a sample to contribute. Raw methylation, methylated count divided by coverage averaged over the set, is the declared sensitivity endpoint. The primary family is eight tests: two genes by two sets by two contrasts, PanIN against duct and cancer against duct, each a two sided Mann Whitney test with rank biserial effect size, corrected across the family by Benjamini Hochberg. Acini enter no primary test.

Every set cleared the floor in every sample. CpG counts per set are 13 for the SLC2A2 island, 15 for its north shore, 25 for the NEUROD1 island and 63 for its north shore. All 14 PanIN, all 6 cancer and all 7 duct samples contributed to every test.

## Results

Primary family, smoothed methylation, medians shown as proportions:

| Gene and set | Contrast | Median lesion | Median duct | Median difference | Effect r | p | Corrected q |
|---|---|---|---|---|---|---|---|
| SLC2A2 island | PanIN vs duct | 0.302 | 0.055 | 0.248 | 0.959 | 0.000069 | 0.00048 |
| SLC2A2 island | Cancer vs duct | 0.071 | 0.055 | 0.017 | 0.524 | 0.138 | 0.138 |
| SLC2A2 north shore | PanIN vs duct | 0.291 | 0.153 | 0.139 | 0.673 | 0.0125 | 0.0166 |
| SLC2A2 north shore | Cancer vs duct | 0.207 | 0.153 | 0.054 | 0.571 | 0.101 | 0.116 |
| NEUROD1 island | PanIN vs duct | 0.133 | 0.044 | 0.089 | 0.939 | 0.00012 | 0.00048 |
| NEUROD1 island | Cancer vs duct | 0.507 | 0.044 | 0.464 | 1.000 | 0.00117 | 0.00186 |
| NEUROD1 north shore | PanIN vs duct | 0.146 | 0.066 | 0.080 | 0.878 | 0.00052 | 0.00138 |
| NEUROD1 north shore | Cancer vs duct | 0.545 | 0.066 | 0.479 | 1.000 | 0.00117 | 0.00186 |

Raw count sensitivity, same family structure:

| Gene and set | Contrast | Median lesion | Median duct | Effect r | p | Corrected q |
|---|---|---|---|---|---|---|
| SLC2A2 island | PanIN vs duct | 0.195 | 0.010 | 0.786 | 0.0046 | 0.0073 |
| SLC2A2 island | Cancer vs duct | 0.009 | 0.010 | minus 0.071 | 0.886 | 0.886 |
| SLC2A2 north shore | PanIN vs duct | 0.340 | 0.290 | 0.408 | 0.149 | 0.199 |
| SLC2A2 north shore | Cancer vs duct | 0.299 | 0.290 | 0.238 | 0.534 | 0.610 |
| NEUROD1 island | PanIN vs duct | 0.152 | 0.043 | 0.857 | 0.00077 | 0.0023 |
| NEUROD1 island | Cancer vs duct | 0.565 | 0.043 | 1.000 | 0.00117 | 0.0023 |
| NEUROD1 north shore | PanIN vs duct | 0.133 | 0.063 | 0.878 | 0.00052 | 0.0023 |
| NEUROD1 north shore | Cancer vs duct | 0.554 | 0.063 | 1.000 | 0.00117 | 0.0023 |

## Reading the result honestly

NEUROD1 is the clean story. Shore and island methylation are already elevated in PanIN on both the smoothed and raw measures, at corrected significance, and rise to roughly half methylated in cancer with complete separation from duct. The early NEUROD1 shore gain seen in bulk IPMN tissue is confirmed in purified PanIN epithelium, and it is not a two probe artefact here: the shore set carries 63 CpGs. NEUROD1 expression is already down at the precancer step in the earlier waves, so for this gene the methylation gain and the expression fall coincide early, and both deepen toward cancer.

SLC2A2 does not follow the simple script. The island gain in PanIN is large and survives on the raw measure, median 0.195 against 0.010 in duct. The north shore gain in PanIN is present on the smoothed measure at corrected significance but not on the raw measure, where the medians are 0.340 against 0.290 and the corrected q is 0.199. Smoothing borrows signal from neighbouring CpGs, so the shore claim for PanIN rests partly on that borrowing and is labelled accordingly: suggestive, not settled. In cancer, neither SLC2A2 set differs from duct on either measure. That directly contradicts the bulk tissue pattern, where cancer shore methylation sat far above normal. Possible reconciliations exist, including bulk tissue composition, the difference between IPMN and PanIN precursor routes, and the small cancer arm here at 6 samples, but none is tested by this wave and none is claimed. What can be said is that in laser captured tissue the SLC2A2 methylation gain accompanies the PanIN stage and is not present at the same size in the cancer samples in this cohort.

Two further observations are recorded descriptively. Acini, which enter no test, carry SLC2A2 island methylation at PanIN like levels, median 0.298, while duct is low at 0.055. The low island state may be a duct identity feature rather than a lesion gain in absolute terms. And the two sample batches in the cohort, the A series and the B series, show the same direction for every headline contrast when split, so the result is not carried by one batch. Coverage is comparable across groups, with median per CpG coverage between about 6 and 16 depending on set and group, lowest in cancer at the NEUROD1 island, which is noted because low coverage widens raw estimate noise there. The smoothed and raw measures agree on NEUROD1 despite that.

The promoter window sensitivity, transcription start minus 1500 to plus 500 in strand aware orientation split by context, agrees where it is computable: SLC2A2 north shore PanIN median 0.292 against duct 0.168, p 0.031; NEUROD1 north shore PanIN median 0.114 against 0.048, p 0.00033, and cancer median 0.524, p 0.00117. The island context inside the promoter window is empty for both genes under the declared coordinates and is reported undefined, not as a null.

## What this changes and what it does not

The early step mechanism wave concluded that the tumour shore led SLC2A2 methylation pattern was not present at the precancer step, on the only dataset that could then be run, and named this dataset as the one that could settle the question in purified epithelium. That question now has an answer, and the answer is split. For NEUROD1, early shore gain is real in purified tissue. For SLC2A2, a methylation gain is present in PanIN, strongest at the island, weaker and smoothing dependent at the shore, and absent in this cohort cancer arm, so the bulk tissue cancer shore pattern is not reproduced in laser captured cancer here. The early SLC2A2 expression and protein falls therefore coincide with an early island methylation gain in PanIN, while the mechanism that maintains SLC2A2 silencing in established cancer remains unmeasured by this wave and cannot be read off these numbers.

## Records and verification

Records live under hidden_files/wgbs_wave/: DESIGN_PREDECLARED.md, ROUTE_LOG.md, extract_fast.py, extract_fast2.log, hits.json, sample_order.json, assay_M.npy, assay_Cov.npy, assay_coef.npy, extracted_region_values.csv, per_sample_set_values.csv, analyse_fast.py and test_results.json. Every headline number was independently recomputed from the extracted table by separately written code that did not read the primary analysis: sample mapping, CpG counts, the logistic transform, all eight primary tests and all eight raw tests agreed exactly. That record is hidden_files/wgbs_wave/CHECK_REPORT.md.

Free public data only. No outreach, no applications, nothing submitted anywhere.
