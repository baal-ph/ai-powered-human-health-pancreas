# Pan cancer identity wave: does losing tissue identity accompany cancer in general?

Pancreas Mission, December 18, 2026. All data free and public. No outreach, no applications, nothing spent.

## The question

Brody's hypothesis, in his words: if we can figure out the mechanisms behind a cell losing its identity, study it, understand it, detect it before it happens or even outright prevent it, we may just solve cancer for all organs. The pancreas waves of this mission found that pancreatic tumours lose pieces of the pancreatic identity programme (the clearest single gene is SLC2A2, the GLUT2 glucose transporter). This wave tests the general part of the claim: across the other cancer types in The Cancer Genome Atlas (TCGA), do tumours also score lower than their tissue of origin on that tissue's own identity programme?

One framing rule governs everything below: this wave tests whether identity loss is a general accompaniment of cancer in public bulk data. It cannot establish cause in any cancer type, and nothing in it should be read as a cause claim or a cure claim.

## The design, declared before the tests ran

The full design, with its dated amendments, is in `hidden_files/pancancer_wave/DESIGN.md`. In brief:

- One expression source for every type: the UCSC Xena GDC hub per cohort STAR TPM matrices, values already on the log2(TPM + 1) scale (see the anchor section for how this was verified). Clinical stage and survival come from the open GDC API.
- A cancer type is tested when its matrix holds at least 30 primary tumour samples and at least 10 solid tissue normal samples, one sample per case per arm. Pancreatic cancer (PAAD) is computed as the anchor row regardless, because TCGA holds only 4 pancreatic normals, and is reported separately from the headline counts.
- Each type's identity set is built from GTEx v8: GTEx tissues are collapsed into organ groups (a group's value for a gene is the maximum across its member tissues), and a gene belongs to a group's identity set when its group median is at least 5 TPM and at least 4 times the highest group median in any other group. The rule is applied uniformly to every type. Three types (mesothelioma, thymoma, uveal melanoma) have no GTEx tissue of origin at all and were declared untestable in advance.
- A sample's identity score is the mean of its per gene z scores across the identity set, standardised within the type across tumours and normals together. A gene that is constant across a cohort contributes a z of 0, since it cannot distinguish any sample from any other.
- Three test families, each corrected across types by the Benjamini Hochberg method: (a) identity score in tumours versus normals (Mann Whitney U, with the rank biserial effect size); (b) identity score against pathological stage, stages I to IV (Spearman); (c) identity score against overall survival (Cox model, hazard ratio per one standard deviation of score). Family (b) requires at least 30 staged tumours; family (c) requires at least 20 deaths. Survival is built from GDC fields (death with days to death as the event, otherwise censored at the last recorded follow up day, taking the maximum across diagnoses and follow up records); this is a standard approximation of the TCGA survival endpoint, not the curated TCGA CDR file itself.

## What could be tested

Of the 33 TCGA cancer types, 13 were tested and PAAD was computed as the anchor. The 19 untestable types, each with its reason:

- No GTEx tissue of origin exists (declared in advance): mesothelioma (MESO), thymoma (THYM), uveal melanoma (UVM).
- The uniform identity set rule returned too few genes (floor is 10 measured genes): bladder cancer BLCA (4 genes, despite 406 tumours and 19 normals), breast cancer BRCA (0 genes, despite 1,095 tumours and 113 normals; under the uniform rule no gene is both strongly expressed in breast and at least 4 times higher there than in every other organ group), uterine cancer UCEC (2 genes, despite 545 tumours and 35 normals).
- Too few normal samples in the expression matrix: bile duct cancer CHOL (35 tumours, 9 normals), glioblastoma GBM (156 tumours, 5 normals).
- Too few or no solid normal samples in the GDC file counts, so no matrix was taken: adrenal cancer ACC (79 tumours, 0 normals), cervical cancer CESC (304 tumours, 3 normals), lymphoma DLBC (48 tumours, 0 normals), leukaemia LAML (151 blood samples, no solid tissue normal arm exists), lower grade glioma LGG (516 tumours, 0 normals), ovarian cancer OV (426 tumours, 0 normals), paraganglioma PCPG (179 tumours, 3 normals), sarcoma SARC (259 tumours, 2 normals), skin melanoma SKCM (103 primary tumours, 1 normal; most of its samples are metastatic), testicular cancer TGCT (150 tumours, 0 normals), uterine carcinosarcoma UCS (57 tumours, 0 normals).

## Result family (a): tumours versus normals

Thirteen types tested. Eleven show significant identity loss (corrected q below 0.05, tumour median below normal median). One shows significant identity gain. One is null.

| Type | Tumours | Normals | Median score, tumour | Median score, normal | Effect (rank biserial) | Corrected q |
|---|---|---|---|---|---|---|
| COAD (colon) | 458 | 41 | minus 0.082 | 0.933 | minus 0.920 | 4.1e-22 |
| ESCA (oesophageal) | 184 | 13 | minus 0.135 | minus 0.680 | plus 0.376 (gain) | 0.026 |
| HNSC (head and neck) | 520 | 44 | minus 0.253 | 0.221 | minus 0.558 | 1.2e-09 |
| KICH (kidney chromophobe) | 66 | 25 | minus 0.348 | 1.074 | minus 0.999 | 4.0e-13 |
| KIRC (kidney clear cell) | 533 | 72 | minus 0.166 | 1.336 | minus 0.981 | 1.6e-40 |
| KIRP (kidney papillary) | 290 | 32 | minus 0.142 | 1.549 | minus 1.000 | 3.1e-20 |
| LIHC (liver) | 371 | 50 | 0.067 | 0.563 | minus 0.845 | 6.6e-22 |
| LUAD (lung adeno) | 516 | 59 | minus 0.122 | 1.400 | minus 0.992 | 5.1e-35 |
| LUSC (lung squamous) | 501 | 51 | minus 0.250 | 1.967 | minus 0.996 | 4.0e-31 |
| PRAD (prostate) | 497 | 52 | 0.115 | 0.053 | plus 0.147 | 0.082 (null) |
| READ (rectal) | 166 | 10 | minus 0.066 | 1.371 | minus 0.980 | 2.7e-07 |
| STAD (stomach) | 412 | 36 | minus 0.207 | 1.117 | minus 0.342 | 0.00079 |
| THCA (thyroid) | 505 | 59 | minus 0.138 | 1.039 | minus 0.841 | 1.2e-25 |

The losses are not marginal. In the three kidney types, the lung types, the colon and rectal types and thyroid, the typical tumour scores far below the typical normal, with effect sizes between minus 0.84 and minus 1.00 (minus 1.00 would be complete separation). The exceptions matter as much: oesophageal cancer scores significantly higher in tumours than in its normals under this rule (its normal arm is small, 13 samples, and the type mixes two histologies), and prostate cancer shows no significant difference either way.

## Result family (b): identity score against stage

Twelve types tested (prostate excluded: only 3 of its tumours carry a usable stage on the declared scale). Six show the identity score falling significantly as stage rises: KIRC (rho minus 0.278, q 9.0e-10), LIHC (rho minus 0.284, q 4.4e-07), THCA (rho minus 0.170, q 0.00053), LUSC (rho minus 0.155, q 0.0015), KIRP (rho minus 0.187, q 0.0062), LUAD (rho minus 0.129, q 0.0074). One shows a small significant rise: COAD (rho plus 0.105, q 0.046). Five are null: ESCA, HNSC, KICH, READ, STAD.

## Result family (c): identity score against survival

Ten types tested (KICH with 9 deaths, PRAD with 10 and THCA with 16 fall under the 20 death floor). In five types a higher identity score goes with a significantly lower hazard of death, which is the direction the identity loss reading predicts: KIRC (hazard ratio 0.570 per standard deviation, q 1.2e-12), KIRP (0.681, q 0.0046), LUAD (0.764, q 0.0017), HNSC (0.794, q 0.017), LIHC (0.812, q 0.0052). In one type the significant association runs the other way: LUSC (hazard ratio 1.169, q 0.037), where higher identity scores go with worse survival even though its tumours score far below its normals in family (a). Four are null: COAD, ESCA, READ, STAD.

## The pancreas anchor check: PASS

The same pipeline recomputed pancreatic cancer as the anchor row, against two conditions declared in advance. First, the pipeline's PAAD tumour SLC2A2 median on the mission's transform had to reproduce the mission's held value from its own earlier per sample STAR pull. It does, exactly: 1.4386528245691461 against the held 1.4386528245691461, over the same 178 tumours. Second, the PAAD identity score had to run lower in tumours than in the 4 normals. It does: median minus 0.316 in tumours against 0.171 in normals. The anchor passes.

The anchor earned its keep during the run: an earlier pass of this pipeline applied a wrong value conversion and produced an SLC2A2 median of 1.8913, which failed the anchor. Direct comparison against the mission's held per case value for one case (TCGA-2J-AAB1: Xena value 3.1611298669898273, held log2(TPM + 1) value 3.16113, held TPM 7.9453) proved the Xena values are already log2(TPM + 1), the conversion was removed, and every number in this report comes from the corrected run. The correction is recorded as a dated amendment in the design file.

Where does the pancreatic result sit? Inside the general pattern in direction: pancreatic tumours score lower on the pancreatic identity set than pancreatic normals, like 11 of the 13 tested types. Its own tumour versus normal test cannot reach significance with only 4 normals (p 0.756), so the anchor supports consistency, not independent proof. Its stage row is null (rho plus 0.128, p 0.092) and its survival row is null (hazard ratio 1.113, p 0.304), which matches what this mission already found for pancreatic identity genes in its own pooled survival analyses, and matches the null survival rows in 4 of the 10 tested types.

## The named genes: what falls, per type

For inspectability, the five identity genes with the largest tumour minus normal median drop per type (log2(TPM + 1) medians), plus the single largest riser. Full table in `hidden_files/pancancer_wave/results/top_identity_genes.csv`.

- COAD: falling MS4A12 (minus 7.29), SLC26A3 (minus 5.92), NXPE4 (minus 3.86), HAND1 (minus 2.66), NXPE1 (minus 2.56); top riser NOX1 (plus 0.67).
- ESCA: falling CRNN (minus 1.85), KRT4 (minus 1.16), ADH7 (minus 1.00), ALDH3A1 (minus 0.81), KRT24 (minus 0.71); top riser S100A2 (plus 5.80).
- HNSC: falling CRISP3 (minus 6.99), LTF (minus 5.27), STATH (minus 4.32), BPIFB1 (minus 3.03), ZG16B (minus 3.02); top riser PRR4 (plus 0.12).
- KICH: falling UMOD (minus 13.06), AQP2 (minus 10.84), SLC12A1 (minus 9.44), CYS1 (minus 8.42), KCNJ1 (minus 7.71); top riser LINC01187 (plus 3.04).
- KIRC: falling UMOD (minus 12.61), AQP2 (minus 10.53), SLC12A1 (minus 9.16), FXYD4 (minus 8.78), KCNJ1 (minus 7.71); top riser RP5-1021I20.2 (plus 1.95).
- KIRP: falling UMOD (minus 12.32), AQP2 (minus 10.24), FXYD4 (minus 8.92), SLC12A1 (minus 8.58), KCNJ1 (minus 7.88); top riser NUS1P2 (plus 2.75).
- LIHC: falling CYP1A2 (minus 7.19), HAMP (minus 6.21), CYP3A4 (minus 5.01), HSD17B13 (minus 4.54), GDF2 (minus 4.22); top riser APOC2 (plus 1.21).
- LUAD: falling SFTPC (minus 7.45), AGER (minus 6.77), SCGB1A1 (minus 6.05), SLC6A4 (minus 5.95), FCN3 (minus 5.06); top riser SFTA2 (minus 0.38, the least falling gene in its set).
- LUSC: falling SFTPC (minus 10.48), AGER (minus 7.71), SFTPA1 (minus 7.03), SFTPA2 (minus 6.60), SCGB1A1 (minus 6.48); top riser EGFL6 (minus 0.35, the least falling gene in its set).
- PAAD (anchor): falling REG1B (minus 4.59), CPA2 (minus 3.98), CTRB1 (minus 3.86), CTRB2 (minus 3.84), CTRC (minus 3.45); top riser PRSS3 (plus 1.66). The falling five are digestive enzyme genes of the acinar pancreas, consistent with this mission's earlier finding that the pancreatic tumour signal is dominated by loss of the differentiated pancreatic programme.
- PRAD: falling AC005336.5 (minus 2.55), LLNLF-158E9.1 (minus 2.06), MSMB (minus 1.95), PCAT4 (minus 1.92), TGM4 (minus 1.69); top riser RPL7P16 (plus 3.02).
- READ: falling MS4A12 (minus 7.14), HAND1 (minus 5.24), SLC26A3 (minus 5.07), MAB21L2 (minus 3.99), NXPE4 (minus 3.19); top riser NOX1 (plus 0.67).
- STAD: falling GKN1 (minus 10.12), GKN2 (minus 9.08), LIPF (minus 6.62), PGA3 (minus 5.26), PGC (minus 5.26); top riser PGA4 (minus 0.09, the least falling gene in its set).
- THCA: falling TPO (minus 5.02), PKHD1L1 (minus 4.78), AC141930.3 (minus 4.53), SLC5A8 (minus 4.21), AC068138.1 (minus 4.06); top riser LCN12 (plus 0.87).

The falling genes are recognisably the working machinery of each tissue: kidney tubule transporters, lung surfactant proteins, stomach digestive enzymes, liver metabolic enzymes, thyroid peroxidase. This is what a tissue identity programme should look like, and it is what the tumours have turned down.

## Honest limits

- Bulk expression mixes tumour cells with everything else in the sample. A lower identity score can mean the tumour cells lost identity, or that the sample holds fewer of the normal tissue's specialist cells, or both. The pancreas waves of this mission documented exactly this confound for SLC2A2 and ABCC8; it applies to every type here, and this wave does not separate the two.
- Two types break the pattern in instructive ways (oesophageal gain, lung squamous survival running backwards), and prostate shows nothing. A general accompaniment is not a universal law.
- The identity set rule is one declared rule, applied uniformly. Under it, breast and uterine cancers produce almost no qualifying genes, so this wave says nothing about them either way; a different declared rule could test them, at the cost of changing the question.
- Stage in TCGA is recorded unevenly across types, and the survival endpoint here is a field built approximation, as declared above.

## Cross check

Every headline number was independently recomputed from the raw downloaded files by a second analyst working from the design alone, without reading the primary analysis code: 666 comparisons, 662 in agreement, verdict that the primary results stand. The 4 disagreements were the BRCA sample count cells in the cohort table (a reporting artefact for a type skipped over its empty identity set); the true counts were filled in from the checker's count and change no result. The check record is at `hidden_files/pancancer_wave/check/CHECK-REPORT.md`.

## Bottom line

Across the cancer types that free public data can test, losing the tissue of origin's identity programme is the rule, not the exception: 11 of 13 types show it significantly against their own normals, in 6 of 12 it deepens with stage, and in 5 of 10 a higher remaining identity score goes with better survival. Pancreatic cancer sits inside that pattern. That supports the general half of Brody's hypothesis as an accompaniment worth mechanistic study. It does not show that identity loss causes any of these cancers, that detecting it early is possible in patients, or that preventing it would prevent cancer. Those remain laboratory and prospective cohort questions, the same frontier the rest of this mission has already reached.

## Files

- Design and amendments: `hidden_files/pancancer_wave/DESIGN.md`
- Code: `hidden_files/pancancer_wave/code/` (acquire.py, analysis.py, refresh_clinical.py)
- Data: `hidden_files/pancancer_wave/data/` (expression matrices, GTEx medians, GDC clinical and file counts)
- Results: `hidden_files/pancancer_wave/results/` (family_a_tumour_vs_normal.csv, family_b_stage.csv, family_c_survival.csv, top_identity_genes.csv, cohort_status.csv, identity_sets.json, per_sample_identity_scores.json, anchor_paad.json)
- Independent check: `hidden_files/pancancer_wave/check/CHECK-REPORT.md` with the checker's own code and comparison table
