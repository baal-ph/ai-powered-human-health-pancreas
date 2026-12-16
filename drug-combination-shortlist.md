# Drug Combination Shortlist: PRISM Single Agents and Predicted Pairs in Pancreatic Cancer Cell Lines

Pancreas Mission, Study A second wave. Stage one only: a shortlist a laboratory could test. This is hypothesis generation, never treatment advice. No cure is claimed anywhere in this document, and no accuracy is promised for any prediction in it.

## What data was used

All data are free and open, downloaded directly from the DepMap figshare deposits (the DepMap portal itself answers programmatic requests with a human verification page, so its own figshare release files were used). Full release names, file names, download URLs, sizes and checksums are in hidden_files/drug_combo_study/PROVENANCE.md.

- DepMap Public 24Q4 (figshare, CC BY 4.0), file Model.csv: cell line lineage metadata. It lists 68 pancreas lineage models in total.
- PRISM Repurposing Public 24Q2 (figshare), file Repurposing_Public_24Q2_Extended_Primary_Data_Matrix.csv: the primary screen. 6790 compounds, each tested at a single 2.5 micromolar dose across 919 cell lines. The response metric is LFC, the log2 fold change in viability versus control. More negative LFC means stronger killing. An LFC of minus 1 means viability at half of control.
- PRISM Repurposing 19Q4 secondary screen files were also downloaded (eight point dose response, about 1,482 compounds) and are held for later dose response checking. They were NOT used in this ranking, which is primary screen only.

Pancreatic lines actually in the primary screen: **44** of the 68 pancreas lineage models in DepMap 24Q4 had PRISM primary data. The other 875 lines with data are the non pancreatic comparison set. The exact pancreatic line list is in results/pancreatic_lines.csv. All 6790 compounds were scored.

## Method in plain language

Single agents: for each compound we took the median LFC across the pancreatic lines and the median LFC across all other lines. Selectivity is the non pancreatic median minus the pancreatic median, so a positive selectivity means the compound kills pancreatic lines more than it kills other cancer lines. We also counted responding pancreatic lines, meaning lines with LFC below minus 1.

Pairs: PRISM is a single agent screen. No pair in this document was ever measured together, so every pair score is a prediction, never a measured synergy result. The prediction uses Bliss independence, a standard null model: convert each single agent LFC to a viability fraction (2 to the power of LFC, capped at 1), multiply the two fractions, and convert back to a predicted combined LFC. Pairs were built only from top selective single agents that were also active in pancreatic lines and not broadly lethal on their own (non pancreatic median LFC above minus 1). A pair also had to show complementary coverage: the correlation of the two compounds per line responses across pancreatic lines had to be below 0.30, so the pair tends to cover lines the other member misses. Finally, each pair was penalised for predicted killing across non pancreatic lines: if the predicted combined non pancreatic median LFC went below minus 0.75, the excess was added back to the pair score, pushing it down the ranking. That penalty is a general killing proxy only. PRISM contains no normal tissue, so it is not a normal tissue toxicity measurement, and this document does not treat it as one.

Coverage means the share of the 44 pancreatic lines whose predicted combined LFC is below minus 1 (missing data for a line counts as not covered).

## Top single agents

| Rank | Compound | Mechanism (from compound list) | Median LFC, pancreatic | Median LFC, other lines | Selectivity | Pancreatic lines scored | Responding (LFC below minus 1) |
|---|---|---|---|---|---|---|---|
| 1 | PRLX-93936 | VOLTAGE-DEPENDENT ANION SELECTIVE CHANNEL PROTEIN INHIBITOR | -6.362 | -4.930 | 1.432 | 42 | 41 |
| 2 | AZD-0364 |  | -3.218 | -2.028 | 1.190 | 42 | 41 |
| 3 | ELACESTRANT | ESTROGEN RECEPTOR DEGRADER | -5.696 | -4.564 | 1.132 | 42 | 40 |
| 4 | TAK-733 | MEK INHIBITOR | -1.810 | -0.736 | 1.074 | 35 | 22 |
| 5 | CC-90003 | MAP KINASE INHIBITOR | -2.428 | -1.375 | 1.054 | 42 | 39 |
| 6 | TRAMETINIB | MEK INHIBITOR | -1.457 | -0.474 | 0.983 | 36 | 25 |
| 7 | MEK162 | MEK INHIBITOR | -0.925 | -0.035 | 0.890 | 33 | 14 |
| 8 | COBIMETINIB | MEK INHIBITOR | -1.642 | -0.811 | 0.831 | 35 | 24 |
| 9 | AZD8330 | MEK INHIBITOR | -1.633 | -0.814 | 0.819 | 36 | 25 |
| 10 | PD-0325901 | MEK INHIBITOR | -1.101 | -0.286 | 0.814 | 35 | 19 |
| 11 | BMS-214662 | FARNESYLTRANSFERASE INHIBITOR | -8.308 | -7.518 | 0.790 | 42 | 42 |
| 12 | BELIZATINIB | RECEPTOR TYROSINE PROTEIN KINASE INHIBITOR | -1.430 | -0.652 | 0.778 | 42 | 29 |
| 13 | PD-318088 | MEK INHIBITOR | -0.936 | -0.183 | 0.753 | 36 | 17 |
| 14 | RO-4987655 | MEK INHIBITOR | -1.070 | -0.405 | 0.665 | 36 | 18 |
| 15 | PD-184352 | MEK INHIBITOR | -1.113 | -0.455 | 0.658 | 33 | 17 |

Read the top of this table with care. The clearest pattern is real and biologically coherent: MEK inhibitors (TAK-733, trametinib, MEK162, cobimetinib, AZD8330, PD-0325901 and others) fill much of the top 20, which fits pancreatic cancer's near universal KRAS driven MAPK pathway dependence. The three compounds above them (PRLX-93936, AZD-0364, elacestrant) show extreme LFC values in pancreatic lines but also strongly negative medians in all other lines (minus 4.93, minus 2.03 and minus 4.56), so their selectivity is relative, sitting on top of broad, heavy killing. They were excluded from the pair pool by the broad lethality filter for exactly that reason. BMS-214662 (median minus 8.31 pancreatic, minus 7.52 elsewhere) is the same warning in stronger form.

## Ranked pair shortlist (predicted, never measured)

Selectivity shown as first compound / second compound. Rank score is the predicted pancreatic median LFC plus the general killing penalty, so more negative ranks higher.

| Rank | Pair | Single agent selectivity | Predicted median LFC, pancreatic | Coverage of pancreatic lines | Predicted median LFC, other lines | Penalty | Rank score | Natural product flag |
|---|---|---|---|---|---|---|---|---|
| 1 | COBIMETINIB + BELIZATINIB | 0.831 / 0.778 | -3.637 | 70.5% | -1.570 | 0.820 | -2.817 | no |
| 2 | TAK-733 + BELIZATINIB | 1.074 / 0.778 | -3.534 | 68.2% | -1.531 | 0.781 | -2.753 | no |
| 3 | PD-0325901 + BELIZATINIB | 0.814 / 0.778 | -3.084 | 68.2% | -1.173 | 0.423 | -2.661 | no |
| 4 | AZD8330 + BELIZATINIB | 0.819 / 0.778 | -3.402 | 72.7% | -1.696 | 0.946 | -2.456 | no |
| 5 | BELIZATINIB + AS-703026 | 0.778 / 0.642 | -3.147 | 70.5% | -1.509 | 0.759 | -2.388 | no |
| 6 | TAK-733 + BMS-986142 | 1.074 / 0.260 | -2.984 | 63.6% | -1.396 | 0.646 | -2.339 | no |
| 7 | COBIMETINIB + LY3214996 | 0.831 / 0.429 | -3.243 | 61.4% | -1.668 | 0.918 | -2.325 | no |
| 8 | TAK-733 + MRTX1133 | 1.074 / 0.284 | -2.612 | 59.1% | -1.040 | 0.290 | -2.322 | no |
| 9 | BELIZATINIB + PELITINIB | 0.778 / 0.387 | -2.886 | 63.6% | -1.336 | 0.586 | -2.301 | no |
| 10 | BELIZATINIB + RO-4987655 | 0.778 / 0.665 | -2.740 | 65.9% | -1.197 | 0.447 | -2.293 | no |
| 11 | COBIMETINIB + MRTX1133 | 0.831 / 0.284 | -2.721 | 63.6% | -1.193 | 0.443 | -2.278 | no |
| 12 | COBIMETINIB + SR-1078 | 0.831 / 0.282 | -2.777 | 61.4% | -1.256 | 0.506 | -2.271 | no |
| 13 | PD-0325901 + BMS-986142 | 0.814 / 0.260 | -2.472 | 65.9% | -0.967 | 0.217 | -2.255 | no |
| 14 | TAK-733 + PCI-29732 | 1.074 / 0.377 | -2.829 | 65.9% | -1.325 | 0.575 | -2.254 | no |
| 15 | TRAMETINIB + RAF709 | 0.983 / 0.363 | -2.585 | 63.6% | -1.090 | 0.340 | -2.245 | no |
| 16 | RO-4987655 + BMS-986142 | 0.665 / 0.260 | -2.516 | 63.6% | -1.026 | 0.276 | -2.240 | no |
| 17 | TAK-733 + GDC-0077 | 1.074 / 0.443 | -2.657 | 61.4% | -1.170 | 0.420 | -2.237 | no |
| 18 | TRAMETINIB + BMS-986142 | 0.983 / 0.260 | -2.532 | 65.9% | -1.051 | 0.301 | -2.230 | no |
| 19 | AZD8330 + PCI-29732 | 0.819 / 0.377 | -2.825 | 68.2% | -1.367 | 0.617 | -2.208 | no |
| 20 | TAK-733 + MPS1-IN-1 | 1.074 / 0.269 | -2.670 | 61.4% | -1.215 | 0.465 | -2.205 | no |

Evidence based reasoning for the leading entries:

1. Cobimetinib plus belizatinib (rank score -2.817): a MEK inhibitor with selectivity 0.831 paired with a receptor tyrosine kinase inhibitor with selectivity 0.778; vertical plus upstream blockade of the same signalling axis, complementary per line responses (correlation 0.149), and the strongest predicted pancreatic killing in the set, covering 70.5 percent of pancreatic lines. Its weakness is the largest general killing penalty in the top five, so a lab should test it with that question first.
2. TAK-733 plus belizatinib (rank score -2.753): TAK-733 is the most selective MEK inhibitor in the screen (selectivity 1.074); the same axis logic as rank 1 with a slightly cleaner predicted profile outside pancreatic lines.
3. PD-0325901 plus belizatinib (rank score -2.661): the same pairing pattern with the smallest penalty of the belizatinib pairs, predicted non pancreatic median -1.173, making it arguably the cleanest first test of the three.
4. AZD8330 plus belizatinib (rank score -2.456): highest coverage in the top five at 72.7 percent, but also a heavy penalty, so coverage and general killing pull in opposite directions.
5. Belizatinib plus AS-703026 (rank score -2.388): another MEK plus tyrosine kinase inhibitor pairing, with the highest allowed response correlation in the set (0.257), so its complementarity claim is the weakest of the five.
6. The non belizatinib entries diversify the list in useful ways: TAK-733 plus MRTX1133 (rank 8) pairs the top MEK inhibitor with MRTX1133, whose compound list annotation is blank in this release, at a low penalty; TAK-733 plus GDC-0077 (rank 17) pairs MEK with PI3K inhibition, the classic parallel pathway combination; and the BTK inhibitor pairs (BMS-986142 or PCI-29732 with a MEK inhibitor, ranks 6, 13, 14, 16, 18, 19) are unexpected, rest on low response correlations, and should be treated as the most speculative entries on the list.

A structural warning about the whole list: belizatinib appears in six of the top ten pairs and MEK inhibitors appear in nearly every pair. That concentration means the shortlist is really testing one hypothesis (MAPK axis blockade plus a second hit) twenty ways, not twenty independent hypotheses. A lab with limited capacity should test one or two belizatinib pairs, one MRTX1133 pair, the MEK plus PI3K pair, and one BTK pair, rather than working down the list in order.

## Natural product flags

Compounds were flagged by matching names against a curated list of well known natural products and direct natural product derivatives. No pair in the top 20 contains a flagged compound: the honest result is that the natural product flag list is empty for this shortlist. Among single agents, curcumin is flagged and appears in the top 100 by selectivity, but it did not enter the pair candidate pool. The flag list is name based and not exhaustive, so absence of a flag is not proof a compound has no natural origin. Because no shortlisted pair is flagged, the mission's natural sources first rule does not change the framing of any pair here; if later work promotes a flagged compound, that rule would govern how it is framed.

## Limitations, stated plainly

- Cell lines are not patients. These are cancer cells grown in dishes, with no immune system, no tumour microenvironment, no diabetes history and no person attached. Nothing here is treatment advice.
- PRISM is a single agent screen, so synergy was never measured. Every pair score is a Bliss independence prediction from single agent data. Bliss assumes the two compounds act independently; where they share a pathway, and many pairs here deliberately do, that assumption is shaky and real combined effects can be weaker or stronger.
- The toxicity penalty is a general killing proxy built from other cancer cell lines. It is not normal tissue toxicity. PRISM has no normal tissue data, and a pair that looks clean here could still be toxic in a body, and the reverse is also possible.
- Dose and pharmacology are absent. The primary screen is one dose (2.5 micromolar) at one time point. There is no information here about achievable blood levels, drug interactions, metabolism or scheduling. The downloaded secondary screen dose response files are the next check for any pair a lab takes forward.
- The screen covers 44 pancreatic lines, a subset of pancreatic cancer diversity, and pooled screening can produce artefacts; the extreme LFC values at the top of the single agent table are a visible example and were handled by exclusion from pairing, not by trust.
- Selectivity here means selective versus other cancer lines, not selective for cancer over healthy tissue, and not selective for any patient subgroup. KRAS and other mutation stratification was not part of this stage.
- The natural product flagging is name matching against a curated list and will miss compounds.

## Files

- Ranked shortlist table: hidden_files/drug_combo_study/results/drug-combination-shortlist.csv (also ranked_pairs.csv)
- All single agent scores: hidden_files/drug_combo_study/results/single_agents_all.csv
- Pancreatic line list: hidden_files/drug_combo_study/results/pancreatic_lines.csv
- Code: hidden_files/drug_combo_study/scripts/run_analysis.py
- Provenance, releases, URLs and checksums: hidden_files/drug_combo_study/PROVENANCE.md

Generated from DepMap Public 24Q4 and PRISM Repurposing Public 24Q2 open data (CC BY 4.0 figshare deposits), December 2026.
