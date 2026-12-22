# Candidate panel fluid wave: in public blood data the panel is mostly unmeasured, and the one protein measured everywhere does not rise

Pancreas Mission, December 22, 2026. Free public sources only. No emails, no outreach, no applications, no signups, no spending. Complete paper: DOI 10.5281/zenodo.25516379. This report makes no diagnostic claim.

## Plain answer first

The ten proteins that separate precancer tissue from normal duct were checked in every usable public blood dataset we could obtain with the right comparison groups. The verdict is harsh and simple. In ordinary serum proteomics, nine of the ten proteins are not measured at all. The tenth, LGALS3BP, the strongest tissue candidate, is measured everywhere and does not rise in cancer, precancer, or against pancreatitis. It is flat against chronic pancreatitis and leans lower in precancer and cancer than in healthy controls, opposite the predicted direction. In the extracellular vesicle fraction of plasma, a few more panel proteins appear sporadically, none separates cancer from chronic pancreatitis, and the one strong signal, MUC5AC higher in cancer than healthy among quantified values, comes with a detection pattern that contradicts a clean reading and zero detection in precancer and pancreatitis samples.

By the kill criterion declared before outcomes were examined, the panel as a fluid panel is killed in its current form: no first rank protein is measured and higher in cancer than chronic pancreatitis at corrected significance with a meaningful effect in any pancreatitis controlled dataset, and none separates precancer from healthy in the predicted direction. That kill is mostly a measurement kill, not proof the proteins never reach blood. Untargeted serum proteomics after abundant protein depletion simply does not reach nine of them. A targeted assay could still find them. But anyone proposing that assay now carries the burden: the free public record gives the panel no fluid support, and its best candidate is flat to backwards where measured.

## Design, declared before outcomes

Full design: `hidden_files/fluid_wave/DESIGN.md`, written before any fluid value was examined by group. Panel LGALS3BP, REG4, SERPINB5, TFF1, MSLN first rank, CEACAM5, TIMP1, MUC5AC, LAMB3, AGR2, all higher in precursor tissue. Predicted higher in cancer and precancer than healthy and, critically, than chronic pancreatitis. Datasets declared in priority order: PXD005144 serum cancer vs chronic pancreatitis; eLife circulating extracellular vesicle plasma resource, PDAC, chronic pancreatitis, IPMN, healthy; PXD009139 serum IPMN grades, carcinoma, healthy. Coverage first, unmeasured is not a null, testable only if quantified in at least 5 per arm, two sided Mann Whitney U, rank biserial effect, Benjamini Hochberg across tested proteins per comparison with sensitivity across all ten. Kill criterion operationalised in the design from the tissue wave: undetectable or undiscriminating in fluid kills the panel.

## Dataset 1: serum cancer vs chronic pancreatitis, PXD005144

Saraswat et al., Cancer Medicine 2017. TOP12 depleted serum, 653 proteins, 22 pancreatic cancer patients vs 12 chronic pancreatitis patients analysed, patient as unit, median of triplicates. Coverage: 1 of 10 panel proteins measured. LGALS3BP quantified in every patient, rank biserial minus 0.008, median log2 difference minus 0.18, p 0.986, corrected q 0.986, sensitivity q across all ten 1.0. Flat, wrong direction. REG4, SERPINB5, TFF1, MSLN, CEACAM5, TIMP1, MUC5AC, LAMB3, AGR2 absent from protein and peptide matrices after alias and accession search. Cancer group all resectable M0, mostly T3; pancreatitis group younger, median age 54 vs 63. Diabetes, jaundice, bilirubin absent from public records. No new onset diabetes group. Early stage sensitivity unestimable from public labels.

## Dataset 2: extracellular vesicle plasma, eLife resource

EVtrap isolated vesicles from plasma, 124 discovery samples: PDAC 93, chronic pancreatitis 12, IPMN 8, healthy 11. This is the vesicle fraction, not whole plasma, and is never pooled with serum here. Coverage: LGALS3BP quantified nearly everywhere; SERPINB5, CEACAM5, MUC5AC sporadic; MSLN row present with zero quantified values; REG4, TFF1, TIMP1, LAMB3, AGR2 absent.

Cancer vs chronic pancreatitis, the primary comparison: only LGALS3BP testable, rank biserial plus 0.221, p 0.216, q 0.216, not significant. SERPINB5 detected 19 of 93 cancer vs 1 of 12 pancreatitis, CEACAM5 23 of 93 vs 1 of 12, MUC5AC 53 of 93 vs 0 of 12, all below the testable floor in the pancreatitis arm, detection differences descriptive only. Cancer vs healthy: LGALS3BP flat, rank biserial plus 0.101, p 0.590. MUC5AC among quantified values much higher in cancer, median log2 difference plus 5.00, rank biserial plus 0.762, q 0.00030, but detection is 53 of 93 cancer, 10 of 11 healthy at low values, 0 of 12 pancreatitis, 0 of 8 IPMN. A quantified values test ignores nondetects by design; that detection pattern, precancer below healthy, contradicts the predicted direction and cannot be resolved from the public matrix. IPMN vs healthy and IPMN vs pancreatitis: only LGALS3BP testable, leaning lower in IPMN, not significant. Stage per sample absent, early stage sensitivity unestimable. Healthy group younger, IPMN mostly female, diabetes and jaundice absent, all tests unadjusted.

## Dataset 3: serum IPMN grades vs healthy, PXD009139

Saraswat et al. 2019, top 12 depleted serum, 436 proteins, healthy 11, IPMN low grade 13, high grade 10, carcinoma group 21. No pancreatitis arm. Group labels for patient samples are not in the public record; they were reconstructed by matching published group fold changes across 414 proteins with LGALS3BP excluded from the objective, converging to one assignment from eight starts, held out agreement strong, and the excluded LGALS3BP fold changes reproduced closely. Labels are reconstructed with strong validation, not source provided, and results carry that caveat. Coverage again 1 of 10: LGALS3BP only, TIMP1 one low score peptide row with zero quantitation ions. LGALS3BP lower in disease in every comparison, none significant: IPMN any grade rank biserial minus 0.289, p 0.185; low grade minus 0.399, p 0.105; high grade minus 0.145, p 0.597; carcinoma minus 0.134, p 0.552. Direction opposite prediction throughout.

## New onset diabetes and urine: searched, no free matrix

No public quantified fluid proteomics matrix with a new onset diabetes group and these proteins was found. The Liverpool deep proteomics work with PDAC, pancreatitis, and new onset diabetes groups exists as a conference abstract with no public matrix. The CPDPC new onset diabetes cohort assayed CEA and TIMP1 among six markers by targeted assay; published sensitivities at a 1 percent one year risk threshold were CEA 33.3 percent and TIMP1 8.3 percent, data held through EDRN, no free matrix. UK Biobank Olink requires application and is excluded by the free no application rule. No public urine proteomics matrix with pancreatitis controls was found. Search record: `hidden_files/fluid_wave/SEARCH-NOTES.md`.

## Per protein verdict

- LGALS3BP: measured in all three datasets, flat vs pancreatitis, flat to lower vs healthy, lower in precancer. Fails as a fluid marker in this record despite being the strongest tissue candidate.
- REG4: unmeasured in every fluid matrix obtained. No fluid evidence either way.
- SERPINB5: unmeasured in serum; sporadic vesicle detection leaning cancer, untestable against pancreatitis. No usable fluid evidence.
- TFF1: unmeasured everywhere obtained.
- MSLN: unmeasured in serum; vesicle row with zero quantified values. No fluid evidence.
- CEACAM5: unmeasured in serum matrices; sporadic vesicle detection; targeted assay sensitivity 33.3 percent in new onset diabetes cohort published elsewhere. Weak.
- TIMP1: unmeasured in matrices; targeted assay sensitivity 8.3 percent in new onset diabetes cohort. Weak, and inflammation specificity risk stands.
- MUC5AC: unmeasured in serum; vesicle signal cancer vs healthy strong among quantified values but detection pattern contradictory and absent in precancer. Not a precancer fluid signal in this record.
- LAMB3: unmeasured everywhere obtained.
- AGR2: unmeasured everywhere obtained.

## Kill criterion and bottom line

Declared kill criterion: met. No first rank protein clears corrected q below 0.05 with rank biserial at least 0.3 for cancer vs chronic pancreatitis in either pancreatitis controlled dataset, and none separates IPMN from healthy in the predicted direction. The panel is killed as a fluid panel on current public evidence. Precisely what died: the idea that these tissue candidates already show up discriminating in public blood data. What did not die: the tissue result itself, and the possibility that targeted assays with lower detection limits find REG4, SERPINB5, TFF1, or MSLN in fluid. That experiment now starts from zero fluid support, with LGALS3BP carrying negative evidence, and should be proposed that honestly or not at all.

Confounders across datasets: age and sex imbalance, stage mix mostly advanced or resectable T3, diabetes and jaundice largely unrecorded, depletion and vesicle isolation methods differ, storage years long in PXD009139. All tests unadjusted because per sample covariates are absent. Nothing here is a diagnostic claim, a screening claim, or a timeline claim.

## Independent check

A second analyst recomputed coverage and every headline test from the matrices and labels alone, without reading primary code or results first. PXD005144 and eLife EV numbers agreed exactly, including LGALS3BP cancer vs pancreatitis U 131, rank biserial minus 0.008, p 0.986, and MUC5AC vesicle cancer vs healthy rank biserial plus 0.762, q 0.00030. One methods inconsistency was caught in PXD009139: primary used subject mean of triplicates there while PXD005144 used patient median, and the design declared neither for PXD009139. Checker median aggregation gives LGALS3BP IPMN any vs healthy rank biserial minus 0.304, p 0.162, and carcinoma vs healthy minus 0.143, p 0.526, against primary mean values minus 0.289, p 0.185 and minus 0.134, p 0.552. Mean aggregation reproduces primary exactly; direction and verdict identical under both. Full record: `hidden_files/fluid_wave/check/CHECK_REPORT.md`.

Records: `hidden_files/fluid_wave/` with design, search notes, per dataset matrices, labels, code, results, and check.
