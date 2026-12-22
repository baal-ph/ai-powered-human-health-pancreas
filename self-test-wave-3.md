# Self test wave 3

BAAL STUDIOS (Pancreas Mission). December 22, 2026. Free public data only. No outreach, no fees, no cure claim, no diagnostic claim.

## Plain verdict first

Two followup tests ran. One gave a real pattern worth carrying. One gave a clean null.

Inside beta cells themselves, the sugar gate gene SLC2A2 did not fall under cytokine stress. It rose, while identity genes fell around it. That confirms the relative sparing pattern seen in bulk islets in wave 2 and rules out bulk composition as its whole explanation. It does not prove raising SLC2A2 protects beta cells, it does not give a treatment, and with three donor preparations the size is uncertain. Interferon gamma alone reproduced the pattern. Interleukin 1 beta alone was much weaker.

The reserve early detection miRNA resource separated diagnosed cancer from controls strongly, as its authors reported, but in prediagnostic samples taken before diagnosis the same three miRNA signature was weak and not significant. It missed the bar declared before outcomes were read. Nothing here is a validated early detection improvement.

## 1. Beta cell cytokine test, GSE251730

Dataset: single cell RNA sequencing of cytokine treated human islets, 23 samples across 3 replicate preparations. No cell annotations are deposited, so the beta cell rule was declared before outcomes: total counts at least 1000, INS counts at least 10, INS above GCG, SST and PPY. Primary contrast declared in advance: 18 hour interleukin 1 beta plus interferon gamma against untreated, paired by preparation, 3 pairs. Beta cells per primary sample ranged from 269 to 2547. SLC2A2 was present at baseline, detected in 7.8 to 10.9 percent of untreated beta cells, so this is a measured result, not an absence artefact. Cytokine response positive controls rose hard, GBP1 by 5.03, GBP2 by 3.87, GBP5 by 5.15 and STAT1 by 3.30 log2 units, so the treatment plainly registered.

Primary result, mean paired difference on log2 CPM scale. SLC2A2 plus 0.809, pair differences plus 0.181, plus 0.635 and plus 1.612, paired t p 0.195 at three pairs. HNF1A minus 0.348. PDX1 minus 0.359. MAFA minus 1.193. NKX6-1 minus 0.332. INS plus 0.455. The gap between SLC2A2 and the secondary median was 1.157 log2 units. Every part of the sparing criterion declared before outcomes was met: SLC2A2 above minus 0.25, gap at least 0.50, MAFA and NKX6-1 each falling at least 0.25. The separate selective rise bar was also met on size and direction, at least plus 0.5 with all three pairs positive, but three pairs and p 0.195 mean the size carries wide uncertainty and no selective raiser claim is made from cytokine exposure, which is a stressor, not a candidate treatment.

Secondary contrasts, same pairing. Six hour combined cytokines: SLC2A2 plus 0.811, MAFA minus 1.143, NKX6-1 minus 1.274, gap 1.562. Six hour interferon gamma alone: SLC2A2 plus 0.869, gap 1.336, positive controls up 2.79 to 4.15. Six hour interleukin 1 beta alone: SLC2A2 plus 0.198, gap 0.655, positive controls weak. Eighteen hour combined plus NMMA: SLC2A2 plus 1.016, gap 1.679. NMMA alone: SLC2A2 plus 0.342, gap 0.247, identity genes flat, so NMMA alone does not explain the pattern. Eighteen hour interleukin 1 beta alone had only two pairs: SLC2A2 plus 0.148, gap 0.371.

Sensitivity checks, labelled post hoc. The direction and the gap survived every beta cell rule tried and both normalisations. Loose rule SLC2A2 plus 0.843, gap 1.137. Strict INS rule plus 0.574, gap 1.201. INS fraction rule plus 0.623, gap 1.230. All cells with no beta selection plus 0.828, gap 1.076. Per beta cell mean counts instead of CPM plus 0.653, gap 1.242. The third preparation always carried the largest rise, so donor variability is real and the mean should not be read as a fixed size.

Independent recomputation from the extracted cell level counts matched all 98 compared values exactly, maximum difference zero, criterion verdict identical.

Meaning. SLC2A2 behaves unlike the identity programme under inflammatory stress in human beta cells: identity falls, the gate rises. That strengthens the case that SLC2A2 is regulated on its own track and is worth the laboratory protection test already published, with harmine and forskolin as programme comparators. It does not show the rise is protective rather than a stress response, and cytokine exposure is not a therapy lead. The decisive test remains perturbation in the laboratory with insulin secretion as the endpoint and the kill criterion already stated.

## 2. Reserve early miRNA test, GSE259327

Dataset: plasma miRNA raw counts, diagnostic cohort 203 with pancreatic cancer 121 and controls 82, prediagnostic PLCO cohort 96 with pre diagnosis cases 48 and controls 48. The published three miRNA signature, let-7i-5p, miR-130a-3p and miR-221-3p, was fixed from the paper before outcomes. Model coefficients are not deposited, so the declared score was the mean of the three log2 CPM values z scored within cohort. GEO metadata merges healthy and pancreatitis controls and carries no stage, lead time, diabetes or CA19-9 fields, and the workbooks carry none either, so those splits could not run and were not guessed. This deposit is the derivation cohort for the diagnostic claim and the same PLCO set as the published validation, so nothing here is outside validation.

Diagnostic cohort: signature AUC 0.874824, p 1.38e-19. Individual miRNAs: let-7i-5p AUC 0.900726, miR-130a-3p AUC 0.812538, miR-221-3p AUC 0.890244. That clears the declared strong reproduction bar of 0.85 against merged controls, below the published 0.974 against healthy controls alone with fitted model coefficients, which this transparent score does not attempt to reproduce.

Prediagnostic PLCO cohort: signature AUC 0.578125, p 0.188, Holm adjusted p 0.502. Individual miRNAs: let-7i-5p AUC 0.529080, miR-130a-3p AUC 0.582031, miR-221-3p AUC 0.601997, none significant after Holm correction. The declared bar, AUC at least 0.65 with Holm p below 0.05, was missed. The published lead time trajectory, AUC 0.702 at twelve months rising to 0.757 at three months, rests on time to diagnosis subsets that the deposit does not label, so it can neither be reproduced nor refuted from the deposited data. Across all 48 prediagnostic cases as deposited, separation is weak.

Sensitivity, labelled post hoc: using miRNA row sum instead of deposited total counts as the CPM denominator changed almost nothing, diagnostic signature AUC 0.8718, PLCO signature AUC 0.575955. Independent recomputation by explicit pairwise counting matched every AUC exactly, maximum difference zero.

Meaning. Diagnosed cancer separation is real in this deposit. Prediagnostic separation across the whole deposited cohort is not established. This joins wave 2: strong single marker or small signature separation before diagnosis is not present in the public matrices as deposited, and timing fields needed to test lead time claims are missing from the deposit. The prospective validation design already published remains the decisive step.

## What this wave changes and what it does not

Changed: relative sparing of SLC2A2 under cytokine stress is now cell resolved inside beta cells, larger than the bulk signal, interferon driven, and robust to beta cell definition. SLC2A2 regulation on its own track apart from the identity programme gains a second independent line.

Not changed: no selective SLC2A2 raiser suitable as a treatment lead exists in the public record. No validated early detection improvement is claimed. Lives saved zero. Decisive steps remain laboratory and institutional: the beta cell protection test, the targeted identity protein assay in precursor tissue, and prospective early detection validation.

## Records

Design declarations written before outcomes, analysis code, sensitivity code, independent recomputation code and results sit in hidden_files/self_test3/ under beta and early. Beta matrices were streamed in range chunks from GEO because single connection downloads truncate near 15 megabytes in this environment; extracted cell level target counts are saved for recomputation. Free knowledge, CC BY 4.0. Allegiance to humanity.
