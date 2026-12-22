# Self test wave 2

BAAL STUDIOS (Pancreas Mission). December 22, 2026. Free public data only. No outreach, no fees, no cure claim, no diagnostic claim.

## Plain verdict first

Four new desk tests ran on datasets not used before in this mission. None rescued a killed idea and none produced a breakthrough. The candidate panel stays killed as a fluid panel, now with stronger negative evidence: in two new serum datasets only 2 of its 10 proteins were measured at all, and both were lower in pancreatic cancer than in pancreatitis, opposite the predicted direction. No new beta cell dataset showed a selective rise of SLC2A2, the sugar gate gene, and none showed a broad identity programme rise under the criterion declared before outcomes were read. The full identity programme is still untestable at protein level in precursor tissue because four of its seven transcription factors have no row in the newest PanIN proteome, although PDX1 and SLC2A2 protein are lower in low grade PanIN than in normal duct from the same batch. No single marker in two large prediagnostic blood resources reached the declared separation bar. Every null below is carried in full. Every design was declared in writing before outcomes were inspected. Every headline number was independently recomputed by a second script.

## 1. Candidate panel in new fluid datasets: kill confirmed and strengthened

Datasets, both new to this mission. Lih 2024 serum proteomics, ProteomeXchange PXD039273: pancreatic ductal adenocarcinoma 53, nondiseased controls 55, pancreatitis 10, with the caveat that the article does not state the pancreatitis is chronic, so that comparator is weaker than a true chronic pancreatitis arm. Medicina 2026 serum proteomics after abundant protein depletion: resectable nonmetastatic pancreatic cancer 35, noncancer controls 34, no pancreatitis arm, matrix of 407 retained proteins.

Declared design, written before panel outcomes were inspected, with one dated amendment replacing Kim 2025 before any Lih panel outcome was read. Floor: quantified values in at least 30 percent of each compared group. Test: two sided Mann Whitney U with AUC and rank biserial correlation, Benjamini Hochberg q within dataset and contrast. Support required AUC at least 0.70 higher in cancer with q below 0.05 for at least three proteins in the primary contrast, plus corroboration in the second dataset. Kill rule: fewer than 5 of 10 proteins measured and passing floor in the primary contrast.

Coverage. LGALS3BP and TIMP1 were the only panel proteins measured in either dataset. REG4, SERPINB5, TFF1, MSLN, CEACAM5 including under the declared CEA alias rule, MUC5AC, LAMB3 and AGR2 were absent from both matrices in every group. Coverage alone triggers the kill rule.

Headline statistics, exact. Lih cancer versus pancreatitis, LGALS3BP: AUC 0.033962264150943396, rank biserial minus 0.9320754716981132, p 3.545528764515135e-06, q 7.0629945289312895e-06, log2 median ratio minus 2.103428001254899. TIMP1 same contrast: AUC 0.014285714285714285, rank biserial minus 0.9714285714285714, p 7.0629945289312895e-06, q 7.0629945289312895e-06, log2 median ratio minus 2.0434445563252113. Both proteins are far lower in cancer than in pancreatitis, the opposite of the panel prediction. Against nondiseased controls in Lih, LGALS3BP AUC 0.4075471698113208, p 0.09830180095263766, and TIMP1 AUC 0.5442857142857143, p 0.5868329544228862, neither significant. In Medicina, LGALS3BP AUC 0.3915966386554622, p 0.12299864619850502, and TIMP1 AUC 0.5260504201680672, p 0.7143104384944245, neither significant.

Sensitivity check, declared as post hoc. Lih pancreatitis samples carry higher total intensity, median total about 2.6 times the cancer median. After median normalisation the direction against pancreatitis stayed opposite prediction: LGALS3BP AUC 0.1641509433962264, p 0.0008420947684303779; TIMP1 AUC 0.10714285714285714, p 0.00028354240665269146. Verdict unchanged. One secondary note only: normalised TIMP1 against nondiseased controls gave AUC 0.7157142857142857, p 0.007328828652709232. A single protein in a secondary contrast is not panel support.

Blockers. Kim 2025 serum Olink has a true chronic pancreatitis group but its supplement holds summary rows only, no per sample values and no separate chronic pancreatitis mean, so the declared test could not run there and no Kim panel row was inspected. Other candidates were blocked by pooled urine, reviewer access raw spectra, data access agreements, or raw spectra without ready labelled quantified matrices. Exact blockers sit in the search log. The three earlier kill datasets were not reused.

Independent recomputation: a second script reparsed raw matrices and labels, computed U by pairwise comparison with a separate correction implementation, and matched all 270 compared fields exactly.

Meaning. A targeted assay for REG4, SERPINB5, TFF1 or MSLN still starts from zero fluid support, and LGALS3BP and TIMP1 now carry direct negative evidence against pancreatitis in serum. Nothing here revives the panel.

## 2. Beta cell perturbation and SLC2A2: measured nulls, one pattern to carry

Datasets, both new. GSE249310: human islet grafts in mice, harmine plus exendin against vehicle at day 7, two samples per arm. GSE341850: primary human islets, interferon gamma plus interleukin 1 beta cytokine treatment against control, five donor preparations per arm with donor pairing visible. Genes declared before outcomes: SLC2A2 primary; HNF1A, PDX1, MAFA, NKX6-1 and INS secondary. SLC2A2 was clearly present at baseline in both datasets, so these are measured nulls, not absence artefacts.

GSE249310 exact values, treatment minus control on log2 scale: SLC2A2 0.124, Welch p 0.812. HNF1A 0.232, p 0.170. PDX1 minus 0.139, p 0.446. MAFA minus 0.302, p 0.337. NKX6-1 0.013, p 0.975. INS 0.380, p 0.375. Classification under the declared criterion: neither selective rise nor programme rise. The contrast cannot separate harmine from exendin, and at two against two the null is weak. File caution recorded: the workbook fold change column runs control over treatment, opposite sign to the effect reported here, verified from group average columns. Reading that column at face value would invert every direction in this dataset.

GSE341850 exact values: SLC2A2 log2 fold change 0.130, Welch p 0.490, paired p 0.199. HNF1A minus 0.093, p 0.664. PDX1 minus 0.173, p 0.137. MAFA minus 1.354, p 0.006, paired p 0.0004. NKX6-1 minus 0.525, p 0.029, paired p 0.0035. INS minus 0.400, p 0.283. Classification: neither. The pattern worth carrying is relative sparing under cytokine stress: SLC2A2 moved slightly up while MAFA and NKX6-1 fell hard, a gap of 0.530 log2 units between SLC2A2 and the secondary median. The absolute SLC2A2 move was small and not significant and did not meet the declared selective rise bar. Bulk islet composition could produce part of the gap, so the honest label is relative sparing in bulk, worth a cell resolved check. GSE251730, human islet single cell cytokine treatment across 23 samples, is the named next test because cell resolved data can separate beta cell SLC2A2 from composition.

Independent recomputation by a standard library only route covered 346 numeric values, maximum absolute difference 1.137e-13, classifications matched exactly. No access blockers. Limits are arm size, graft material at one time point, combined treatment, and bulk composition.

Meaning. The selective raiser field stays empty in the public record. Harmine evidence from human islets in the earlier candidate wave is not contradicted by a two against two graft null, and it is not strengthened either.

## 3. Precursor identity proteins: programme still untestable, testable part not uniform

Dataset one, PXD072559 protein, laser microdissected PanIN: 9181 protein group rows, 115 region columns, all matched to labels, patient as the unit. NKX6-1, MAFA, NEUROD1 and FOXA2 have no row at all. Only 3 of 7 transcription factors pass the declared abundance floor in the primary contrast, below the score floor of 4, so no identity score was computed. That floor failure is a coverage finding, not a null.

Primary contrast, incidental low grade PanIN versus incidental normal duct, same batch, 9 versus 11 patients. PDX1 median difference minus 0.945 log2 units, rank biserial minus 0.644, p 0.01996, q 0.04991. SLC2A2 median difference minus 1.516, rank biserial minus 0.795, p 0.00254, q 0.01270. HNF1A flat among the few detected patients, rank biserial 0.000, p 1.000, sparse and uninformative. HNF4A trends higher, median difference plus 0.285, p 0.05752, q 0.09587. ABCC8 median difference plus 0.226, p 0.3727, detected in 9 of 9 PanIN patients versus 3 of 11 normal duct patients, which runs against a uniform loss story. Secondary contrasts: incidental ADM versus normal duct has SLC2A2 lower, q 0.01535, PDX1 lower before correction only. Cancer associated contrasts have only 3 normal patients and nothing passes correction. High grade PanIN sits in its own batch with no same batch normal comparator, descriptive only, no p value claimed.

Dataset two, GSE210351 transcript, FFPE precursor tissue: 19019 gene rows, 41 samples across acinus, PanIN low and high grade, gastric and intestinal IPMN low and high grade, and PDAC. NKX6-1 and MAFA have no row in the posted matrix. Five transcription factors are present so the score floor is met. Primary contrast, high grade versus low grade precursor pooled, 16 versus 18 samples: identity score median difference minus 0.073, rank biserial minus 0.014, p 0.9587. A clean null for grade. All seven named genes null after correction. PDAC versus all precursor samples is the positive control direction: score median difference minus 0.985, rank biserial minus 0.956, p 0.000190, q 0.000948. SLC2A2 and HNF1A rows are floor bound in many samples, carried as a limit.

Blockers. Protein coverage is the binding blocker: the next test is a targeted protein assay or deeper ductal proteome quantifying NKX6-1, MAFA, NEUROD1 and FOXA2. PXD060378 IPMN contours are blocked because only assessment tables are posted as processed files and clinical data sit in a raw archive of about 161 gigabytes. Batch confounding blocks the high grade PanIN protein contrast. No chronic pancreatitis tissue proteome with a labelled matrix was located. The Wang IPMN proteome was excluded because its accessions include PDC000630, prior evidence, not rerun.

Independent recomputation matched every primary number with zero mismatches.

Meaning. The early event stays narrow: PDX1 and SLC2A2 protein lower in low grade PanIN, HNF4A leaning the other way, programme level identity at protein level still unmeasured rather than measured and flat. The targeted assay experiment in the laboratory pack remains the decisive step.

## 4. Early detection validation resources: no single marker reaches the bar

Declared bar before outcomes: AUC at least 0.60 with Holm adjusted p below 0.05. No tested marker met it in either resource.

Resource one, MTBLS7260, PLCO prediagnostic serum metabolomics: cancer 173, healthy control 866 as labelled in the deposit, with the abstract reporting 172 and 863, a deposit gap carried as a limit. Indole derivative AUC 0.474369, p 0.286635. TMAO AUC 0.541944, p 0.081196. Six features share the indoleacrylic acid name; the strongest gave AUC 0.581742 with Holm p 0.012896 and still misses the 0.60 floor, the other five ranged from 0.494944 to 0.564721. No unique three marker panel could be reconstructed honestly from shared feature names.

Resource two, GSE314577, five prospective cohorts prediagnostic plasma miRNA: 2614 samples, 1307 cases and 1307 controls, no join loss. hsa-miR-155-5p AUC 0.522511, Holm p 0.041396. hsa-miR-493-3p AUC 0.526022, Holm p 0.020717. Both sit above chance overall and miss the 0.60 floor by a wide margin. Matched sensitivity gave Wilcoxon p 0.003741 and p 0.000620 with median paired log2 difference 0.0 for both. The secondary thirteen miRNA family ranged from AUC 0.475360 to 0.526022 and none survived Holm correction.

Blockers and limits. Neither deposit carries lead time, stage or diabetes fields, so lead time and early stage splits could not run and signal close to diagnosis is not ruled out. CA19-9, MUC1, THBS2, TIMP1, CEACAM5, LGALS3BP, REG1 and REG3 were absent from both deposits. ENDPAC inputs were absent apart from age at sample, so ENDPAC cannot be computed here. The PLCO serial protein panel, China Kadoorie and UK Biobank proteomics, EPIC miRNA and all ENDPAC health record cohorts are controlled access or have no open individual matrix located. No application was made. GSE259327 is public and is the clean reserve for a later wave, unused only because the cap was two resources. Both used resources are derivation cohorts for their published panels, so even a strong result would not have been outside validation.

Independent recomputation by explicit pairwise counting matched all 23 AUC and p values, maximum AUC absolute difference 1.11e-16.

Meaning. Strong single marker separation before diagnosis is not present in the public matrices as deposited. Panels, repeat testing and timing remain open questions that public data as deposited cannot settle. The prospective validation design already published remains the decisive step.

## What this wave changes and what it does not

Changed: the fluid panel kill now rests on five public fluid datasets instead of three, with LGALS3BP and TIMP1 carrying direct negative evidence against pancreatitis. PDX1 protein joins SLC2A2 protein as lower in low grade PanIN in a same batch contrast. Relative sparing of SLC2A2 under cytokine stress is a named pattern with a named cell resolved next test.

Not changed: no selective SLC2A2 raiser exists in the public record. Programme identity at protein level in precursors is unmeasured, not flat. No validated early detection improvement is claimed. Lives saved zero. The decisive steps remain laboratory and institutional: the beta cell protection test with harmine and forskolin as programme comparators, the targeted identity protein assay in precursor tissue, and prospective early detection validation.

## Records

Design declarations, search logs with exact blockers, downloaded matrices, analysis code, independent recomputation code and results for all four lanes sit in hidden_files/self_test2/ under fluid, beta, precursor and early. Each design file was written before that lane inspected outcomes. Free knowledge, CC BY 4.0. Allegiance to humanity.
