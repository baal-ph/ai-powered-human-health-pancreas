# PDC programme and biomarker wave: the identity programme cannot be scored at protein level in this cohort, the measured pieces rearrange rather than fall, and a ten protein secreted candidate panel separates precursor tissue from normal duct

Pancreas Mission, December 21, 2026. Free public sources only. No emails, no outreach, no applications, no signups, no spending. This report tests accompaniment in resected tissue. It does not establish cause, a blood test, a screening test, or a timeline in patients.

Record: `hidden_files/pdc_programme_wave/` in this goal workspace, with the design declared before any outcome in this wave was examined, code, full ranked results, sensitivities, and an independent check.

## Plain answer first

Two questions were asked of the large precursor protein cohort whose labels were rebuilt earlier today (Wang et al., Cancer Cell 2025, PDC000630: 76 normal duct, 62 noninvasive precursor, 11 invasive associated precursor aliquots).

First, does the whole pancreatic identity programme fall at protein level before cancer, the way it falls in established tumours? The honest answer is that this cohort cannot score the programme as the mission defines it, because most of its proteins are not in the measurement at all. Three of the seven identity transcription factors (NKX6-1, MAFA, NEUROD1) have no row in the matrix, and two more (FOXA2, HNF1A) are measured too sparsely in normal duct to enter a score under the declared floor. Only PDX1 and HNF4A pass. What the measured pieces do is rearrange, not fall together: HNF1A protein is higher in precursor tissue, FOXA2 is detected far more often in precursor tissue, HNF4A leans higher, PDX1 leans lower, and the sugar gate SLC2A2, already proven lower in this cohort, stands apart from its own programme. That matches the earlier RNA picture in precursor epithelium, where NEUROD1 and SLC2A2 were down and FOXA2 was up. The early event is a rearrangement with a narrow fall, not a programme wipe, and at protein level the programme score itself is untestable here rather than null. An unmeasured protein is never a null, and NEUROD1 protein in particular remains unmeasured in this cohort.

Second, which proteins best separate precursor tissue from normal duct, and could any plausibly be measured in blood or urine? The separation in tissue is very large: of 10,057 proteins passing the declared floor, 4,974 differ at corrected significance, 3,799 higher in precursor and 1,175 lower. That scale is itself a warning, because bulk precursor tissue and macrodissected normal duct differ in cell mixture as well as in cell state, and the strongest lower proteins are acinar digestive enzymes, which is composition speaking. Inside that, a ten protein panel of known secreted or shed proteins, each strongly higher in precursor tissue, already higher at low grade, and holding in site restricted checks, is named below as candidates for blood or urine assay development. Tissue separation is not a blood test. Nothing here shows these proteins reach blood at measurable levels, distinguish precursor lesions from pancreatitis or other disease, or find lesions early enough to matter. What would prove or kill the panel is stated at the end.

## Design, declared before outcomes

The full design is in `hidden_files/pdc_programme_wave/DESIGN.md`, written before any value in this wave was examined by group. In brief: the identity programme is the seven transcription factors from the precursor RNA wave (PDX1, NKX6-1, MAFA, NEUROD1, FOXA2, HNF1A, HNF4A), with GCK, SLC2A2 and ABCC8 as further named genes. A protein enters a score only if quantified in at least 30 percent of aliquots in each arm; the primary score needs at least 5 of 7 proteins passing and at least 5 quantified per aliquot, a reduced score needs at least 3 passing, and below that the programme score is declared untestable with per protein results reported instead. Tests are two sided Mann Whitney U on quantified log2 precursor area values with rank biserial effect sizes, Fisher exact on detection, and Benjamini Hochberg correction within each declared family. Biomarker mining covers every matrix row passing a floor of at least 10 quantified aliquots in each arm, corrected across all proteins tested. Sensitivities: IPMN only, low grade only, high grade only, sites contributing both arms, and the two largest sites separately where floors allow.

## Question 1: programme level identity at protein level

Coverage decides this question before any test runs:

| Protein | In matrix | Normal duct quantified | Precursor quantified | Passes score floor |
| --- | --- | ---: | ---: | --- |
| PDX1 | yes | 43 of 76 (56.6 percent) | 34 of 62 (54.8 percent) | yes |
| NKX6-1 | no row | unmeasured | unmeasured | no |
| MAFA | no row | unmeasured | unmeasured | no |
| NEUROD1 | no row | unmeasured | unmeasured | no |
| FOXA2 | yes | 6 of 76 (7.9 percent) | 22 of 62 (35.5 percent) | no |
| HNF1A | yes | 22 of 76 (28.9 percent) | 29 of 62 (46.8 percent) | no |
| HNF4A | yes | 42 of 76 (55.3 percent) | 42 of 62 (67.7 percent) | yes |
| GCK | no row | unmeasured | unmeasured | no |
| SLC2A2 | yes | 49 of 76 (64.5 percent) | 26 of 62 (41.9 percent) | named gene |
| ABCC8 | yes | 33 of 76 (43.4 percent) | 41 of 62 (66.1 percent) | named gene |

An alias search of the matrix gene list found no variant row that could be NKX6-1 (only NKX6-2), MAFA (only other MAF family rows), NEUROD1 (no NEUROD row at all) or GCK (only GCKR, a different gene). With 2 of 7 programme proteins passing the coverage floor, the declared verdict tier is untestable: no programme score, full or reduced, is computed, and no score null is claimed.

Per protein results, precursor versus normal duct, quantified values, correction across the six named genes actually tested:

- HNF1A is higher in precursor tissue: median difference plus 1.75 log2 units, rank biserial plus 0.508, corrected q 0.0064, and detected more often (46.8 against 28.9 percent, Fisher p 0.035). The rise is concentrated at high grade (rank biserial plus 0.647) and holds in the both arm site restriction (plus 0.700), though normal duct quantification there is thin.
- FOXA2 is detected far more often in precursor tissue (35.5 against 7.9 percent, Fisher p 8.4e-05), with quantified values leaning higher (rank biserial plus 0.379, corrected q 0.28, on only 6 quantified normal aliquots, so the abundance test is weak and the detection gap carries the signal).
- HNF4A leans higher overall (rank biserial plus 0.152, q 0.28), clearly higher at high grade (plus 0.438) and flat to lower at low grade (minus 0.108).
- PDX1 leans lower pooled (rank biserial minus 0.170, q 0.28), and the lean strengthens when site mix is controlled: minus 0.436 in both arm sites (p 0.0067), minus 0.711 at JHU and minus 0.550 at Kadai, the two sites large enough to test alone. Site mix dilutes PDX1 in the pooled test because one site contributed normal ducts only and another lesions only. This is a sensitivity result, not a corrected headline, and it is reported as such.
- ABCC8 is flat (rank biserial minus 0.002, q 0.99) despite higher detection in precursor tissue, a clean protein level null in this comparison.
- SLC2A2 is not retested as a headline; its proven fall in this cohort (median difference minus 1.27 log2 units) is the context the programme pieces sit in.

Read together: of the four programme proteins measured at all, three lean or rise toward precursor tissue and one leans down, while the sugar gate falls hard. Whatever is happening before cancer in this tissue, it is not the coordinated programme fall seen in established tumours. It is the same rearrangement the RNA wave found in precursor epithelium, now visible in the proteins that bulk measurement can reach, with the transcription factors most central to the programme (NKX6-1, MAFA, NEUROD1) simply absent from the measurement. A targeted protein assay that can measure those three in precursor tissue is the experiment this result calls for; until it exists, programme level identity before cancer is an open question at protein level, fenced on the measured side to rearrangement rather than fall.

## Question 2: early detection candidate mining

Universe and scale: 11,767 protein rows, 10,057 passing the floor of at least 10 quantified aliquots in each arm, 4,974 at corrected q below 0.05 (3,799 higher in precursor, 1,175 lower). Precursor aliquots also quantify more proteins overall (median 9,016 against 7,655 per aliquot), so detection gaps favouring precursor tissue must be read with that depth difference in mind. The strongest tissue signals overall are CAPN9 and CAPN8 (rank biserial plus 0.933 and plus 0.913), FAM83G (plus 0.886) and LGALS3BP (plus 0.858) on the higher side, and acinar enzymes such as CPA1, CPB1, PNLIP and CTRC on the lower side. The acinar pattern is the composition warning made concrete: normal duct samples carry acinar tissue that precursor samples largely lack, so part of every bulk difference here is cell mixture, not lesion biology. CAPN8, CAPN9 and the FAM83 proteins are intracellular and are therefore poor blood candidates however strong their tissue signal; they are named here so the panel choice below is auditable, and excluded from it on that ground.

The candidate panel, at most ten proteins, chosen from the ranked list favouring large effect, high detection where the protein is higher, known secreted or shed biology, and stability across the declared sensitivities. All ten are higher in precursor tissue, all ten are already higher at low grade, and all ten hold in the both arm site restriction. Effect is rank biserial, precursor versus normal; q is corrected across all 10,057 tested proteins.

| Protein | Effect | Median difference, log2 | Detection precursor / normal | q | Low grade effect | Both arm sites effect | Blood or urine plausibility |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| LGALS3BP | plus 0.858 | plus 1.67 | 100 / 100 percent | 3.3e-14 | plus 0.783 | plus 0.843 | Known secreted glycoprotein, present in blood; strongest all round candidate |
| REG4 | plus 0.832 | plus 4.34 | 88.7 / 23.7 percent | 1.6e-06 | plus 0.724 | plus 0.781 | Known secreted; near absent in normal duct, present in every high grade and invasive associated sample |
| SERPINB5 | plus 0.829 | plus 3.51 | 100 / 52.6 percent | 1.7e-10 | plus 0.810 | plus 0.853 | Secreted despite no signal peptide; extracellular maspin is measurable in fluids |
| LAMB3 | plus 0.813 | plus 2.57 | 100 / 73.7 percent | 8.8e-12 | plus 0.772 | plus 0.825 | Basement membrane protein; shed fragments plausible, blood evidence thinner, graded down |
| MUC5AC | plus 0.779 | plus 4.98 | 100 / 98.7 percent | 2.7e-12 | plus 0.761 | plus 0.761 | Secreted mucin; very large glycoprotein, assay development harder, graded down on that ground |
| TIMP1 | plus 0.774 | plus 1.99 | 100 / 97.4 percent | 3.5e-12 | plus 0.763 | plus 0.767 | Known secreted and blood measurable, but raised in inflammation generally, specificity risk |
| TFF1 | plus 0.712 | plus 3.83 | 90.3 / 44.7 percent | 2.8e-07 | plus 0.696 | plus 0.619 | Known secreted trefoil factor, present in body fluids |
| AGR2 | plus 0.704 | plus 3.18 | 100 / 100 percent | 1.2e-10 | plus 0.658 | plus 0.725 | Endoplasmic reticulum protein with reported secretion in cancer; plausibility uncertain, graded down |
| MSLN | plus 0.679 | plus 2.83 | 95.2 / 51.3 percent | 2.5e-07 | plus 0.787 | plus 0.764 | Shed mesothelin; soluble form has blood assay precedent |
| CEACAM5 | plus 0.642 | plus 2.90 | 91.9 / 39.5 percent | 8.7e-06 | plus 0.517 | plus 0.553 | Shed CEA; established blood marker family, weakest low grade effect in the panel |

Grades in words: LGALS3BP, REG4, SERPINB5, TFF1 and MSLN are the first rank, combining large low grade effects with credible routes to blood. CEACAM5 and TIMP1 are measurable tomorrow with existing assay families but carry the known specificity problems of their families. MUC5AC, LAMB3 and AGR2 are strong in tissue with harder or less certain fluid routes. Every panel protein also leans or rises further in the invasive associated arm (effects plus 0.50 to plus 0.96), which is consistent with a progression signal and equally consistent with more lesion tissue per sample; this design cannot separate those.

One exploratory number, labelled post hoc and not part of the declared design: a simple mean z score of the ten panel proteins separates precursor from normal duct tissue with area under the curve 0.94, and 0.92 at low grade alone. That figure is inflated by selection, because only 32 of 76 normal aliquots quantify at least 8 of the 10 panel proteins against 62 of 62 precursor aliquots, so detection itself does part of the separating. It is reported to size the tissue signal, not as a performance claim for any test.

## Honest limits

- Bulk composition confounds everything in question 2 and part of question 1. Precursor samples mix neoplastic epithelium, stroma and mucin; normal duct samples are macrodissected duct with acinar carryover, proven by the acinar enzyme pattern. A protein can separate these tissues perfectly and say nothing specific about precursor lesions in a person.
- Site mix differs between arms. One site contributed normal ducts only (KOCU, 17 aliquots) and one lesions only (MGH, 14 precursor aliquots). Panel effects hold in both arm sites and, where floors allow, inside JHU and Kadai separately, which argues against a pure site artefact; it does not remove composition confounding inside each site.
- Detection is differential. Precursor aliquots measure deeper overall, and several panel proteins are detected in every precursor aliquot but only half of normal aliquots. Abundance tests on quantified values and detection gaps are reported side by side throughout; neither alone is the whole signal.
- Normal ducts come from resection specimens, including ducts paired with lesions in the same pancreas. They are not healthy donor pancreas, and there is no pancreatitis, diabetes, or other disease control arm in this cohort, which is exactly the comparison a blood panel would have to survive.
- The invasive associated arm is 11 aliquots of precursor lesion tissue from cases with invasive carcinoma, not invasive cancer tissue. Its numbers are descriptive.
- Secretion grades rest on general protein knowledge, flagged where uncertain. No fluid was measured in this wave.

## What validation would require, and the bottom line

To turn this panel from tissue candidates into evidence about early detection, in order: first, targeted assays for the first rank proteins in blood or urine from people with known precursor lesions against matched controls including chronic pancreatitis and new onset diabetes, because those are the backgrounds a real test must beat; second, a prospective collection in a high risk group with imaging follow up, sized to estimate sensitivity at fixed high specificity, on the same discipline as the mission early detection pack; third, a head to head against the existing urinary panel and CA19-9 family markers, since a new panel that does not beat or add to those has no clinical route. A negative result at the first step, proteins undetectable or undiscriminating in fluid, kills the panel cleanly and cheaply, and that kill criterion should be declared before the first fluid sample is run.

Bottom line: at protein level in the largest precursor cohort in the public record, the pancreatic identity programme cannot be scored because its central transcription factors are not measured, and the pieces that are measured rearrange upward while the sugar gate falls, fencing the early event to a narrow fall inside a rearrangement rather than a programme wipe. Separately, precursor tissue carries a large, low grade present, site stable secreted protein signal, and ten named candidates with graded fluid plausibility are now on the record with their kill criterion stated. Neither result is a test, a treatment, or a breakthrough claim. Both are exact statements about what this tissue shows and what the next measurement must be.

## Independent check

A second analyst recomputed every headline number from the design, the raw matrix and the label mapping alone, without reading the primary code or results: programme protein coverage and the untestable tier, all six named gene tests with correction, the biomarker universe counts, and the top 20 ranked proteins. Every number agreed exactly, including 10,057 floor passing proteins, 4,974 at corrected q below 0.05, and the alias search confirming NKX6-1, MAFA, NEUROD1 and GCK are genuinely absent under the symbols and aliases searched. Full record: `hidden_files/pdc_programme_wave/check/CHECK_REPORT.md`.
