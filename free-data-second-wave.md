# Free Data Second Wave: TCGA Tumour Biology and the Reverse Direction Retry

Pancreas Mission, second wave of free data studies. Completed December 14, 2026.

This document holds the plain language results for Study B and Study C. Study A, the drug combination shortlist built on DepMap and PRISM, has its own document in this folder: drug-combination-shortlist.md. All three studies ran on free open data only, with no institutional signups, no payments, and no one contacted. Null results are reported here as proudly as positive ones, and no cure or accuracy claim is made anywhere.

Headlines: Study B found the predeclared diabetes and insulin pathway gene set is almost never mutated in TCGA pancreatic tumours (9.3 percent of cases had any mutation in any set gene, against 61.6 percent for KRAS alone), is widely expressed, and showed no survival association that survived multiple testing correction. Diabetes status itself is entirely absent from the TCGA clinical data. Study C found that the largest pancreatic cancer GWAS, PanScan and PanC4 at up to 9,040 cases, are not openly downloadable; it reran the reverse Mendelian randomization on FinnGen Release 12 (3,139 cases) and on a 5,979 case cross biobank meta analysis, and the reverse direction remains honestly unanswered: the primary run still rests on 2 instruments, and the larger run instruments are too heterogeneous to trust.

---

## Study B: Diabetes relevant genes in TCGA pancreatic tumours (open data only)

### What this study did

We took the open, freely downloadable part of the TCGA Pancreatic Adenocarcinoma collection (TCGA PAAD) from the NCI Genomic Data Commons and asked three simple questions about a set of diabetes and insulin signalling genes that was written down in advance, before any results were looked at. The questions were: how often are these genes mutated in pancreatic tumours, how strongly are they expressed, and is their expression linked to how long patients lived. The four classic pancreatic cancer driver genes (KRAS, TP53, SMAD4, CDKN2A) were analysed separately as a comparison set, so the diabetes genes could be judged against genes that are known to matter in this cancer.

One honest bookkeeping note: the mission brief called the diabetes set a 25 gene set, but the list it spelled out contains 23 unique gene symbols (INS, INSR, IRS1, IRS2, PIK3CA, AKT2, MTOR, GCK, HNF1A, HNF4A, PDX1, NKX6-1, MAFA, KCNJ11, ABCC8, SLC2A2, TCF7L2, GLP1R, GCGR, AMY1A, AMY2A, CTRB1, CTRB2). We used the spelled out list exactly as given and added nothing. All multiple testing correction was done across those 23 genes.

### Data and exact case counts

All data came from the GDC API on 2026-12-15 (Data Release 46.0), open tier only, no login, no controlled data, no germline data. Every file, query, size and checksum is recorded in the study PROVENANCE file.

- Clinical records returned for the project: 185 cases.
- Somatic mutation data: 180 masked MAF files covering 172 unique cases, 24,849 variant rows in total.
- Gene expression data: 178 primary tumour STAR Counts files, one per case, 178 cases, 60,664 genes measured per file. Expression is reported as TPM (the tpm_unstranded column supplied in the GDC files).
- Overall survival could be built for 184 of the 185 cases: 100 deaths and 84 patients censored alive at last follow up.
- The survival and expression analysis, which needs both data types for the same patient, ran on 177 cases.
- Diabetes status in the clinical records: absent. We searched the full clinical data returned by the GDC (demographics, diagnoses, treatments, exposures, family histories and follow ups) for diabetes, diabetic, insulin, glucose, HbA1c and metformin. Every count was zero. So this dataset cannot say anything directly about which patients had diabetes. That is a real gap, reported plainly: any diabetes link here is at the level of genes, not at the level of patients' actual diabetes history.

### Mutation findings: diabetes genes are rarely mutated, drivers are not

Mutations in the diabetes gene set were uncommon. Only 16 of 172 cases (9.3 percent) carried a somatic mutation in any one of the 23 genes, and no single gene stood out:

- The most frequently mutated diabetes set gene was IRS1, in 5 of 172 cases (2.9 percent), followed by PIK3CA in 4 cases (2.3 percent) and MTOR in 3 cases (1.7 percent).
- INSR, IRS2, ABCC8 and AMY2A were each mutated in 2 cases (1.2 percent). AKT2, GCK, HNF1A, PDX1, SLC2A2, TCF7L2 and GLP1R were each mutated in exactly 1 case (0.6 percent).
- Nine of the 23 genes had no somatic mutation in any case: INS, HNF4A, NKX6-1, MAFA, KCNJ11, GCGR, AMY1A, CTRB1 and CTRB2.

The comparison set looked completely different, which is a useful sanity check that the data and the counting worked. KRAS was mutated in 106 of 172 cases (61.6 percent), TP53 in 99 (57.6 percent), SMAD4 in 36 (20.9 percent) and CDKN2A in 30 (17.4 percent). In plain terms: pancreatic tumours in this collection are driven by mutations in the classic driver genes, while the diabetes and beta cell genes are almost never mutated in the tumours themselves. Whatever connects diabetes and pancreatic cancer, in this dataset it does not appear to work through these genes being mutated in the tumour.

### Expression findings: the genes are present, some very strongly

Expression told a different story from mutation. Most of the diabetes set genes are actively expressed in these tumours. The tumour wide reference point was a median TPM of 6.47 (the median gene in the median tumour). Against that:

- INS (insulin itself) had by far the highest median expression of the set, median TPM 384, about 59 times the tumour wide median, but with enormous spread between tumours (middle half of tumours ranged from TPM 21 to 1,700). A likely explanation is that some tumour samples contain leftover normal pancreatic islet tissue, which makes insulin at very high levels. This number should not be read as the cancer cells themselves making insulin.
- The digestive enzyme genes CTRB2 and CTRB1 were also high (median TPM 42.9 and 29.1, about 6.6 and 4.5 times the reference), and AMY2A had a low median (2.19) but a very high average (mean TPM 522), meaning a small number of tumours scored extremely high. The same leftover normal pancreas explanation applies here, since these enzymes are made by normal acinar tissue.
- Core signalling and beta cell identity genes sat comfortably above the reference: INSR median TPM 37.5 (5.8 times), HNF4A 26.0 (4.0 times), TCF7L2 23.2 (3.6 times), PDX1 22.1 (3.4 times), AKT2 21.9 (3.4 times), IRS1 18.1, IRS2 16.1 and MTOR 14.1.
- The quiet end of the set: AMY1A had a median TPM of 0 (not detected in at least half the tumours), GCGR 0.61, GCK 0.82, MAFA 1.09, SLC2A2 1.71 and GLP1R 2.14, all well below the tumour wide median.

### Survival findings: a null result after proper correction

For each gene, tumours were split into high and low expression at that gene's median (the split point was decided in advance), and overall survival was compared with a log rank test and a Cox model. Full numbers, raw and corrected, are in the results table (survival_associations.csv).

The headline is a null result, reported as proudly as any positive one: after Benjamini Hochberg correction for testing 23 genes, no diabetes set gene was significantly associated with overall survival. Every corrected p value was 0.35 or higher.

The closest any gene came before correction:

- KCNJ11: raw log rank p 0.053, corrected p 0.354. Hazard ratio 0.67 (95 percent confidence interval 0.44 to 1.01), meaning the high expression half had a point estimate of lower risk, but the interval includes no effect and the corrected test is nowhere near significant.
- ABCC8: raw p 0.058, corrected p 0.354. Hazard ratio 0.67 (0.45 to 1.02).
- PDX1: raw p 0.075, corrected p 0.354. Hazard ratio 0.69 (0.46 to 1.04).

KCNJ11 and ABCC8 are the two halves of the beta cell potassium channel that triggers insulin release, and PDX1 is a master beta cell identity gene, so the direction of these weak signals is at least biologically coherent. But coherence is not evidence: with 23 genes tested, raw p values around 0.05 are exactly what chance produces, and the correction exists precisely to say so. These are, at most, names to watch in a bigger or independent dataset. They are not findings.

For context only, the comparison driver genes (not part of the corrected family, so these numbers are exploratory and uncorrected): high KRAS expression was associated with worse survival (raw p 0.011, hazard ratio 1.70, confidence interval 1.12 to 2.58) and high SMAD4 expression with better survival (raw p 0.012, hazard ratio 0.59, 0.39 to 0.89). TP53 (p 0.35) and CDKN2A (p 0.57) showed nothing.

### Honest limitations

- This is a small, selected cohort: TCGA PAAD patients were mostly surgical cases with resectable disease, which is not typical of pancreatic cancer as a whole, and only about 150 to 185 cases exist at all. Subtle effects cannot be detected at this size.
- There is no diabetes information in the clinical data at all (verified above, zero mentions). Nothing here can test whether patients with diabetes did better or worse, or whether diabetes came before the cancer.
- Open tier mutation data is aggregated and masked, and there is no germline data, so inherited diabetes gene variants (for example the MODY genes HNF1A, HNF4A, GCK and PDX1 in this very set) cannot be examined. That is a real blind spot, because the germline is exactly where several of these genes are known to act.
- Expression is bulk tumour RNA. High readings for insulin and digestive enzyme genes most likely reflect normal pancreatic tissue mixed into the sample, not the cancer cells, and this study cannot separate the two.
- The survival analysis is exploratory: a median split is a blunt tool, no adjustment was made for stage, treatment or other clinical factors, and the corrected result is null. Nothing here is a biomarker, a test, or a treatment lead, and no accuracy is promised for anything.
- One gene, AMY1A, had a median expression of zero, so its high group was only 36 of 177 cases rather than half; its survival numbers are especially rough.

### Bottom line

In the best free pancreatic cancer dataset in the world, the diabetes gene set is almost never mutated in the tumours (9.3 percent of cases had any mutation in any of the 23 genes, versus 61.6 percent for KRAS alone), the genes are widely expressed, sometimes strongly, and none of them showed a survival association that survived honest multiple testing correction. The diabetes and pancreatic cancer connection, if it runs through these genes at all, does not show up in tumour mutations or in this expression and survival analysis. The next honest place to look is germline and patient level diabetes data, which this open dataset simply does not contain.

---

# Study C: Power Retry of the Reverse Direction, Pancreatic Cancer Liability to Type 2 Diabetes

## What this study is

The first Pancreas Mission study ran Mendelian randomization in both directions between type 2 diabetes and pancreatic cancer. The forward direction (diabetes liability to pancreatic cancer) was well powered and found no effect. The reverse direction (pancreatic cancer liability to diabetes) was left unanswered: the FinnGen Release 11 pancreatic cancer file held only 1,992 cases, which produced just 2 usable instruments, too few to say anything firm. Study C is the retry of that reverse direction with larger data. It asks the same narrow question, with the same methods, on the biggest openly downloadable pancreatic cancer data that could be found.

The plain answer: the retry was run twice, on 3,139 cases and then, as a sensitivity check, on 5,979 cases, and the reverse direction is still not answered. The primary estimate sits near no effect but rests on 2 instruments again, and the larger sensitivity run, which finally produced 7 instruments, shows those instruments disagreeing with each other so strongly that no single summary estimate from them can be trusted. That is reported here exactly as computed, because an honest "still unanswered, and here is the evidence for why" is a real result.

## What was searched

The GWAS Catalog was searched for pancreatic cancer studies, and every serious candidate was checked for a genuinely open download: a file you can simply download, with no signup, no access application and no request only gate. The full record, with accessions, case and control counts, ancestry, genome build and the verdict for each candidate, is in SEARCH.md in this folder. The short version:

* The studies that would really help are not open. The largest, Klein et al. 2018 (PanScan I, II and III plus PanC4), has 9,040 cases and 12,496 controls, but the GWAS Catalog records no downloadable summary statistics for it, and the paper places the data in dbGaP behind an access application. The same is true of the other PanScan and PanC4 based Catalog studies at 7,638 cases (GCST002991), 5,107 cases (GCST003758) and a staged study reaching 6,101 cases in replication (GCST002553): all marked as having no full summary statistics available.
* Every pancreatic cancer file that IS openly downloadable from the GWAS Catalog is smaller than what the first study already used: PanGenEU at 1,317 cases (GCST90011858 and GCST90011857) and the European subset of the Sakaue et al. atlas at 1,196 cases (GCST90018893). Case count is what drives power in this direction, so none of them could improve the retry.
* FinnGen Release 13 was checked and set aside: it no longer carries the EXALLC endpoint at all, and its widest pancreatic cancer endpoint (3,485 cases) uses a changed definition whose controls do not exclude other cancers.
* Two genuinely larger plain free downloads do exist, both from FinnGen Release 12, and both were downloaded and used. First, the same endpoint as the first study (C3_PANCREAS_EXALLC) in Release 12: 3,139 cases and 378,749 controls, up 57 percent in cases from Release 11. Second, the Release 12 cross biobank meta analysis of that endpoint across FinnGen, MVP European and UK Biobank: 5,979 cases and 1,234,860 controls in total. Each file's download was verified: its size matches the server's reported size and its MD5 matches the checksum the server itself publishes for the file.

## How the rerun ran

The methods are the first study's methods, unchanged, with the analysis code copied from its script. Instruments are variants associated with pancreatic cancer at genome wide significance (p below 5 times 10 to the power of minus 8) with an effect allele frequency between 0.01 and 0.99. Instruments were pruned so no two kept variants sit within 250,000 base pairs of each other, keeping the most significant in each window; as in the first study, this distance based pruning is an approximation to true linkage disequilibrium clumping and is labelled as such. Alleles were harmonised between the exposure and the DIAMANTE diabetes file by rsID (the genome builds differ, GRCh38 against GRCh37, so positions were never matched directly), flipping the outcome effect where the allele order was reversed, and dropping ambiguous palindromic variants whose frequency sat near one half. The primary estimate is inverse variance weighted, with MR Egger and the weighted median as sensitivity methods, Cochran Q for heterogeneity, and odds ratios per one unit increase in the log odds of genetic liability to pancreatic cancer.

The sensitivity run on the meta analysis file needed three declared changes, and they are the reason it is a sensitivity run and not the headline. The meta file has no combined effect allele frequency, so the frequency filter and the exposure side of the palindromic check used the FinnGen component frequency. The meta file is its publisher's filtered output, and its filtering rules are not stated inside the file, although at 20,069,209 rows it is plainly still genome wide in scale. And UK Biobank is a component of both the meta exposure and the DIAMANTE outcome, so those two samples are not fully independent, unlike the primary run.

## Results: the primary retry (FinnGen Release 12, 3,139 cases)

Release 12 held 154 genome wide significant rows. After removing duplicate rsIDs and applying the frequency and allele filters, 141 remained (the first study's equivalent count on Release 11 was 96). Pruning kept 4 independent instruments: rs31490 on chromosome 5 (the TERT and CLPTM1L region), rs912805253 on chromosome 9 (the ABO region), rs12025810 on chromosome 1 (the NR5A2 region) and rs56123216 on chromosome 7. Only 2 of the 4, rs31490 and rs12025810, are present in the DIAMANTE diabetes file at all; the chromosome 9 and chromosome 7 lead variants have no row there, the same failure that cut the first study from 3 instruments to 2. No instrument was dropped as an ambiguous palindrome and none failed allele matching. The final analysis therefore again rests on 2 instruments, although they are stronger than before, with a mean F statistic of 54.2 against 42.5 in the first study.

* Inverse variance weighted, the primary method: odds ratio 1.04, with a 95 percent confidence interval from 0.99 to 1.09, p value 0.094, on 2 instruments.
* Weighted median: odds ratio 1.07, confidence interval 1.00 to 1.14, p value 0.045. With only 2 instruments the weighted median is close to a restatement of the larger weighted of the two single variant estimates, so this borderline p value carries very little weight and is not a finding.
* MR Egger could not be run, because it needs at least 3 instruments.
* Heterogeneity: Cochran Q was 0.61 on 1 degree of freedom, p value 0.43, which means almost nothing with only 2 instruments.

In plain language: the point estimate moved slightly up from the first study (1.04 against 1.02) and the interval narrowed a little, but an analysis on 2 instruments cannot settle this question in either direction, and this one does not.

## Results: the sensitivity run (cross biobank meta analysis, 5,979 cases)

The meta analysis file held 445 genome wide significant rows, 427 after deduplication and filtering. Pruning kept 7 instruments, and for the first time in this direction all 7 were found in the diabetes file, with none dropped as palindromic and none failing allele matching. Their mean F statistic was 60.5. On instrument count alone this is the best powered reverse direction run the mission has produced, which is exactly why its internal disagreement matters.

* Inverse variance weighted: odds ratio 0.99, with a 95 percent confidence interval from 0.83 to 1.18, p value 0.90.
* MR Egger: odds ratio 0.98, confidence interval 0.44 to 2.18, p value 0.97. The Egger intercept was minus 0.021 with a p value of 0.78, giving no sign of directional pleiotropy, although with 7 instruments that test is weak.
* Weighted median: odds ratio 1.06, confidence interval 1.00 to 1.13, p value 0.050.
* Heterogeneity: Cochran Q was 167.8 on 6 degrees of freedom, p value about 1.3 times 10 to the power of minus 33. This is extreme. The instruments do not tell one story at all.

The per instrument numbers show why. Two of the seven variants are themselves strongly associated with diabetes in the DIAMANTE file, in opposite directions: the chromosome 16 variant rs72802342 (the BCAR1 and CTRB region) gives a single variant odds ratio of 0.63 with a diabetes p value of 3.5 times 10 to the power of minus 25, and the chromosome 9 ABO variant rs677355 gives 1.29 with a diabetes p value of 1.7 times 10 to the power of minus 11. Variants that act on diabetes directly, not only through pancreatic cancer, break the core assumption that makes Mendelian randomization valid, and both of these regions have their own diabetes biology. The reported inverse variance weighted interval already uses a random effects style standard error that widens for this heterogeneity, but no widening fixes instruments that appear to be measuring different things.

## Direct comparison with the first study

* Cases behind the exposure: 1,992 (Release 11) to 3,139 (Release 12 primary) to 5,979 (meta sensitivity).
* Genome wide significant variants after filtering: 96 to 141 to 427.
* Instruments after pruning: 3 to 4 to 7.
* Instruments in the final analysis: 2 to 2 to 7.
* Mean F statistic: 42.5 to 54.2 to 60.5. Weak instruments were never the problem in any of the three runs.
* Inverse variance weighted odds ratio: 1.02 (0.98 to 1.07, p 0.37) to 1.04 (0.99 to 1.09, p 0.094) to 0.99 (0.83 to 1.18, p 0.90).
* MR Egger: not runnable to not runnable to 0.98 (0.44 to 2.18, p 0.97), intercept p 0.78.
* Weighted median: 1.02 (p 0.39) to 1.07 (p 0.045, on 2 instruments, not interpretable as a finding) to 1.06 (p 0.050).
* Cochran Q: 0.02 on 1 degree of freedom (p 0.89) to 0.61 on 1 (p 0.43) to 167.8 on 6 (p about 10 to the power of minus 33).

The bottleneck was never case count alone. In the FinnGen only runs it is the diabetes file that cuts the instrument list, because the lead variants at the chromosome 9 and (in Release 12) chromosome 7 loci simply have no row in DIAMANTE. In the meta run the instruments survive, but at least two of them carry their own strong diabetes associations, so the estimate falls apart on validity rather than on power.

## What this does and does not mean

It does mean the reverse direction has now been tried on every openly downloadable pancreatic cancer dataset larger than the original, including one with three times the cases, and no run produced a trustworthy positive or negative answer. The primary estimates all sit near 1.0, so there is no sign here of a large effect of pancreatic cancer liability on diabetes risk; but the instrument problems in every run mean a modest effect, in either direction, has not been ruled out either.

It does not mean pancreatic cancer does not cause diabetes in real patients. Mendelian randomization studies lifelong inherited liability to developing pancreatic cancer. It says nothing about the diabetes that a growing tumour itself can cause, which is the new onset diabetes early warning the Pancreas Mission cares most about, and nothing in this null leaning, underpowered result weakens that idea.

## Limitations, stated plainly

* The primary retry still rests on 2 instruments. Its interval looks reassuringly narrow only because two strong instruments happen to agree; it should not be quoted as evidence of no effect.
* The largest and best pancreatic cancer GWAS (PanScan and PanC4, up to 9,040 cases) are not openly downloadable. Their summary statistics sit behind a dbGaP access application, which this mission does not use. If those files ever become plain downloads, this direction should be run again on them.
* The sensitivity run's instruments are badly heterogeneous (Q p value about 10 to the power of minus 33), and two of its seven variants are genome wide significant for diabetes itself in the outcome file, in opposite directions. Its summary estimates are reported for completeness and should not be quoted as an effect estimate.
* The sensitivity run also reuses UK Biobank on both sides (inside the exposure meta analysis and inside DIAMANTE), so its two samples are not fully independent, and its frequency based steps used the FinnGen component frequency because the meta file publishes no combined frequency.
* Pruning used distance between variants, not measured linkage disequilibrium, in all runs, as in the first study.
* All data are European ancestry (Finnish in the primary run). Nothing here should be carried over to other ancestries.
* Matching by rsID loses variants whose identifiers have been merged or retired between builds and releases; the chromosome 9 lead variant in Release 12 (rs912805253) is the clearest example, present as the ABO signal in the exposure and absent from the diabetes file.

## Reproducing this run

Everything sits in this folder, reverse_retry, inside the first study's folder: SEARCH.md for the full candidate record, PROVENANCE.md for download addresses, sizes and checksums, the two downloaded exposure files and the FinnGen phenotype lists in data, both analysis scripts in scripts, and the run logs, machine readable results and harmonised instrument tables in results. The diabetes outcome file is the first study's own checksum verified DIAMANTE file, read in place from the parent study folder. Running either script again on these files regenerates the numbers quoted here.
