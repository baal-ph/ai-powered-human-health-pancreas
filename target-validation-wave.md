# Target validation wave: are SLC2A2 and ABCC8 credible intervention targets?

Pancreas Mission, Workstream 3 of the overnight push, December 16, 2026. Research planning only. Exploratory throughout. Public sources only: web literature, and free public databases and atlases named in the text (OMIM via secondary sources, ClinVar and gnomAD via secondary sources, GTEx, the Human Protein Atlas, PubMed and PMC). No emails, no outreach, no signups, no spending, nothing behind a paywall or an application. There are no cure claims, no efficacy claims, no treatment recommendations, and no dosages for any person anywhere in this document. Every wet lab step below is a proposal for a qualified laboratory, never an instruction to any person.

Mission facts are cited to mission files. Web facts are cited to the source by name.

## The question, restated plainly

Both genes are lower inside pancreatic tumour ductal cells themselves, cell to same cell, not only lower because tumour tissue holds different cells (mission file: single-cell-wave-studies.md). SLC2A2: median difference minus 4.29 log2 CPM, adjusted p 2.5e-7. ABCC8: minus 2.95, adjusted p 1.2e-5. This wave asks the next question: does restoring or modulating either gene plausibly matter, and what does human biology say about the safety of pushing either gene up or down?

A lower expression inside tumour cells is an observation. It is not, by itself, a target. A target needs three more things: evidence that changing the gene changes the disease, a direction of change that the evidence actually points to, and a human safety map showing the change can be made without unacceptable on target harm elsewhere. This document grades both genes against those three tests.

## Gene 1: SLC2A2, encoding GLUT2

### What the mission holds

* Lower inside tumour ductal cells, confirmed across three datasets under the mission convergence rule (single-cell-wave-studies.md).
* Tumour survival association NULL, and thoroughly null: pooled HR 0.94, p 0.156, and the falsification wave found no subtype, stroma adjusted, or within subtype survival effect in the only cohort that can speak to it (grid-wave-studies.md; falsification-wave-studies.md). The survival question for SLC2A2 is closed on current data.
* In diabetic islets, lower expression tracks higher HbA1c: Spearman rho minus 0.571 raw, composition adjusted partial rho minus 0.342, p 0.0025 (grid-wave-studies.md). This is the strongest adjusted diabetes association in the mission.
* Bulk atlas effects survive the primary composition adjustment on both disease sides, but the cancer side residual does not survive adding a stromal score (composition-confound-study.md).
* The within beta cell test is UNPROVEN, not refuted: direction lower in every small islet dataset tested, but the pooled primary analysis was arithmetically incapable of confirming any gene at the donor numbers available (single-cell-wave-studies.md). A 48 donor atlas test is running tonight in a parallel workstream. The beta cell direction is therefore PENDING, and nothing in this document treats it as settled.
* Human islet abundance is low: in the one directly comparable RNA sequencing set on disk, SLC2A2 sits at roughly one fifth of SLC2A1 in control islets and under one tenth in diabetic islets (composition-confound-study.md). Any beta cell mechanism story has to carry that.

### Human genetics: what complete GLUT2 loss does to a person

This is the safety ceiling for any idea that inhibits GLUT2, and a strong steer on where GLUT2 actually matters in humans.

* Biallelic loss of function in SLC2A2 causes Fanconi Bickel syndrome, also called glycogen storage disease type XI (OMIM 227810). Sources: Monarch Initiative disease mechanism page for Fanconi Bickel syndrome; Orphanet Journal of Rare Diseases review of glycogen storage diseases with liver involvement; Genes 2021 genotype phenotype correlation paper (PMC8622088).
* The phenotype, from those sources: hepatorenal glycogen accumulation with hepatomegaly, a generalised proximal renal tubulopathy (the renal Fanconi syndrome: glucosuria, phosphaturia, aminoaciduria, bicarbonate wasting), fasting hypoglycaemia with impaired hepatic glucose release, postprandial hyperglycaemia and galactose intolerance, rickets, and severe growth failure, presenting in infancy. Dysglycaemia in the syndrome can include transient neonatal diabetes and later frank diabetes in some patients (Orphanet review).
* Reading: complete GLUT2 loss is survivable but seriously morbid, and the damage lands in liver, kidney, and intestine first. The beta cell is not the organ that fails loudest. That is the ceiling: any systemic GLUT2 inhibition strong enough to matter in a tumour would be walking toward a Fanconi Bickel like picture in liver and kidney, and there is no therapeutic window argument available from human genetics.
* Heterozygous and common variant effects are small and glycaemic, not catastrophic. The common intronic variant rs8192675 is associated with fasting glucose in large cohorts (reported effect about 0.09 mmol per litre, p 8e-11, in roughly 29,900 participants) and modifies glycaemic response to metformin in pharmacogenetic studies (MetGen Consortium work, summarised in Diabetologia 2019 and in the GWAS summary sources retrieved for this wave). Direction of the type 2 diabetes association at this locus is inconsistent across large analyses. Reading: one working copy of GLUT2, or modest expression shifts, move glucose traits modestly. There is no human evidence that modest GLUT2 reduction causes diabetes on its own, and no evidence that modest GLUT2 increase protects against it.
* Gain of function: no naturally occurring human gain of function phenotype for SLC2A2 was found. Engineered GLUT2 mutants with gain of function behaviour exist only as laboratory constructs in expression systems, where they altered insulin secretion and beta cell differentiation readouts in rodent embryonic pancreas culture (Journal of Biological Chemistry 2013, PMC3829421). That is cell and organ culture evidence, not a human phenotype, and it does not establish that raising GLUT2 in an adult human tissue does anything useful or safe.

### Tissue breadth: where else GLUT2 lives

Source: Human Protein Atlas, SLC2A2 tissue page. RNA tissue specificity is group enriched for intestine and liver; protein shows selective membranous expression in hepatocytes, small intestine and duodenum, and renal tubules. GTEx based values retrieved through the Expression Atlas summary put liver far above everything else (median about 101 TPM), with small intestine terminal ileum about 5.6, kidney cortex about 4.9, and whole pancreas under 1 TPM.

Reading: GLUT2 is a liver, gut, and kidney protein that also appears at low level in pancreatic islets. Any systemic modulator aimed at the pancreas would hit the liver hardest. Tumour selective delivery would be a precondition for any GLUT2 directed idea, not a refinement.

### Known modulators

* There is no approved drug whose target is GLUT2, and no selective GLUT2 pharmacology in clinical use. GLUT2 remains, in practical terms, undrugged.
* Research grade only: a 2021 Scientific Reports study used in silico screening and yeast and oocyte expression systems to identify eleven new GLUT2 inhibitors, nine of them GLUT2 selective, all tool compounds with no development programme attached. Older flavonoids (quercetin, phloretin and relatives) inhibit GLUT2 weakly and non selectively, hitting other GLUT family members as well (Scientific Reports 2021, s41598-021-93063-5).
* Every one of those compounds is an inhibitor. There is no GLUT2 activator, expression restorer, or positive modulator in the public literature at any grade. A restoration hypothesis for SLC2A2 therefore has no pharmacological starting point at all; it would begin from gene expression technology, not from a compound.
* Oncology programmes: no GLUT2 directed oncology programme was found in the public literature. The glucose transporter oncology literature in pancreatic cancer is about GLUT1, not GLUT2 (see H2 below).

### Published pancreatic cancer biology beyond this mission

* PDAC tumours characteristically raise GLUT1 (SLC2A1), not GLUT2. High GLUT1 expression associates with worse survival in resected pancreatic adenocarcinoma (Pancreas 2016, PMC4912950, multivariate HR 2.54) and with grade, size, and chemoradiotherapy response in other cohorts (PubMed 29404819).
* A 2023 Cell Reports Medicine study classified PDAC organoids into high glucose metabolism and high lipid metabolism types; the high glucose type, marked by high GLUT1 and low ALDOB, was more chemoresistant, and inhibiting GLUT1 or G6PD improved chemotherapy response in those models. Evidence level: human organoids and mouse models, no human trial.
* Reading: the published metabolic story of PDAC is a transporter switch, away from the differentiated ductal programme (which includes GLUT2) and toward GLUT1 driven glycolysis. SLC2A2 loss inside tumour ductal cells fits that picture as part of the identity loss the single cell wave also saw in NKX6-1, PDX1, and GCK (single-cell-wave-studies.md). It fits at least as well as a marker of what the cells stopped being as it does as a lever.

## Gene 2: ABCC8, encoding SUR1

### What the mission holds

* Lower inside tumour ductal cells, confirmed (single-cell-wave-studies.md). This revived a claim whose bulk cancer tissue effect had died under composition adjustment (falsification-wave-studies.md).
* Higher tumour expression associates with better survival: pooled HR 0.893, confidence interval 0.824 to 0.968, p 0.0057, q 0.034, I squared 0 percent across ten cohorts (grid-wave-studies.md). Weakened under falsification: the direction survives every leave one cohort out removal, but significance leans on TCGA PAAD; without it, p 0.068 (falsification-wave-studies.md).
* Its bulk diabetes effect is about two thirds composition: unadjusted islet g minus 1.105 attenuates by 67.4 percent under beta cell score adjustment, leaving a smaller residual (adjusted g minus 0.360, p 0.039). Its adjusted HbA1c association is null and robustly null across four composition score constructions (falsification-wave-studies.md).
* Inside beta cells, ABCC8 is NOT lower on current evidence: direction inconsistent across datasets, higher in one at cell level (single-cell-wave-studies.md). Composition remains a live explanation on the islet side.
* The SUR1 drug line gives NO support: in the LINCS reversal screen, glyburide (the same compound as glibenclamide), tolbutamide, gliclazide, tolazamide, glipizide, glimepiride, and the channel opener diazoxide all ranked nowhere in either the cancer or the diabetes signature, every corrected q equal to 1.0; repaglinide and nateglinide are absent from the libraries entirely (falsification-wave-studies.md, SUR1 drug line section).

### Human genetics: the bidirectional Mendelian map

ABCC8 has the cleanest bidirectional human safety and efficacy map of any gene in this mission, because both directions of channel dysfunction cause named human diseases. Sources: Diabetes 2025 commentary on ABCC8 missense variants (American Diabetes Association); Journal of Biological Chemistry work on SUR1 mutations causing opposite insulin secretion defects; PMC review on ATP sensitive potassium channels in hyperinsulinism and type 2 diabetes (PMC8893938); PMC review of monogenic hyperinsulinaemic hypoglycaemia (PMC3573904).

The channel, plainly: SUR1 is the regulatory subunit of the ATP sensitive potassium channel (KATP), built with the Kir6.2 pore (encoded by KCNJ11). When the channel is open, the beta cell is quiet and releases little insulin. When it closes, the cell depolarises and releases insulin.

* Loss of channel function (less SUR1 activity, or channels that never reach the cell surface) causes congenital hyperinsulinism: insulin released despite low blood glucose, with severe neonatal hypoglycaemia and risk of brain injury.
* Gain of channel function (channels that stay open, insensitive to ATP) causes neonatal diabetes: insulin cannot be released despite high blood glucose. This is the sulfonylurea responsive form of neonatal diabetes, because sulfonylureas bind SUR1 and force the channel closed, bypassing the broken ATP signal; many patients with KATP channel neonatal diabetes have transferred from insulin injections to oral sulfonylureas in the published precision medicine literature (PMC12840165). This is stated as a fact about that genetic disease, not as a recommendation for anyone.
* Severity and drug response in congenital hyperinsulinism are genotype structured (PMC3573904; Karger, Hormone Research in Paediatrics, focal and diffuse hyperinsulinism report):
  * Recessive loss of function, both copies: diffuse disease, all beta cells abnormal, typically UNRESPONSIVE to diazoxide (the channel opener has no working channel to open), and historically often requiring near total pancreatectomy.
  * Dominant loss of function: diffuse disease, split into diazoxide responsive and diazoxide unresponsive subtypes by how much channel function remains.
  * Focal disease: a paternally inherited recessive variant plus somatic loss of the maternal 11p15 region in one beta cell clone; the lesion is confined to one spot and limited resection can cure it, while the rest of the pancreas is normal.
  * Diazoxide responsive congenital hyperinsulinism more often comes from other genes or from milder dominant variants with residual channel function.
* Reading for target purposes: human genetics proves, in people, that pushing SUR1 channel activity down causes uncontrolled insulin secretion and hypoglycaemia, and pushing it up causes insulin failure and diabetes. Both directions are disease. The tolerated band between them is the normal physiological range, and there is no human genetic evidence of a safe, beneficial supranormal or subnormal SUR1 state. Any SUR1 modulator inherits a narrow window with hypoglycaemia on one side and hyperglycaemia on the other, in every patient, tumour or not.

### Tissue breadth: where else SUR1 lives

Source: Human Protein Atlas, ABCC8 page. RNA tissue specificity is group enriched for brain, pancreas, and pituitary gland (nTPM values retrieved: pituitary about 23 to 34, brain about 22 to 24, pancreas about 13 to 31 depending on dataset version). Single cell data show the highest expression in pancreatic islet cells, with substantial expression in adrenal medulla cells, pituitary cell types, retinal bipolar cells, and brain neurons; skeletal muscle expression is low, and the muscle and vascular KATP channels mainly use the sister subunit SUR2, encoded by ABCC9, not SUR1.

Reading: SUR1 is narrower than GLUT2, concentrated in islets, brain, and pituitary. That cuts both ways. The on target risk outside the pancreas is neurological and endocrine rather than hepatic and renal, and the beta cell on target risk, hypoglycaemia from blockade or insulin failure from activation, is the dominant one and is proven in humans, not theoretical.

### Known modulators, with direction stated correctly

* Blockers (close the channel, raise insulin secretion): the sulfonylureas, including glyburide (glibenclamide), glipizide, glimepiride, gliclazide, tolbutamide, and tolazamide; and the glinides repaglinide and nateglinide, which also act at SUR1. These are approved diabetes medicines. Their direction is channel CLOSURE.
* Opener (opens the channel, suppresses insulin secretion): diazoxide, an approved medicine for hyperinsulinaemic hypoglycaemia. Its direction is channel OPENING, opposite to the sulfonylureas.
* SUR1 selective agents beyond these classes: none in clinical use. The pharmacology that exists is old, systemic, and aimed squarely at the beta cell, which is exactly the tissue a pancreatic tumour intervention would need to spare.
* Oncology programmes: no SUR1 directed programme in pancreatic cancer was found. In other cancers the published direction is the opposite of the mission survival signal: SUR1 is reported ELEVATED in non small cell lung carcinoma and in HPV positive cervical cancer cells, where silencing SUR1 or blocking it with glibenclamide suppressed growth in cell and mouse xenograft work (Molecular Cancer Therapeutics 2019; Oncogene 2023). A Frontiers in Pharmacology omics and pharmacovigilance analysis likewise reports ABCC8 downregulated across cancers generally, with a favourable prognostic association, while the proliferative KATP story in its animal models belongs to SUR2 subunits (Frontiers in Pharmacology 2023, 10.3389/fphar.2023.1115543). Evidence level for all of this: cell lines, xenografts, and database analyses. No human oncology trial of a SUR1 agent exists in any cancer.

## The ranked hypothesis table

Ranking rule used here: strength and independence of supporting evidence first, then whether a decisive test is cheap, then whether human biology leaves any safe room to act. All five hypotheses are exploratory.

| Rank | Hypothesis | Verdict in one line |
|---|---|---|
| 1 | H4: SLC2A2 protection or restoration in beta cells for diabetes | Strongest mission evidence of any hypothesis here, but the decisive fact is pending tonight and the low human beta cell abundance may move the real compartment to the liver |
| 2 | H2: exploit SLC2A2 loss metabolically in PDAC | The only tumour hypothesis with published functional support, and it works by targeting what replaced GLUT2, not GLUT2 itself |
| 3 | H1: restore SLC2A2 expression in tumour ductal cells | A real within cell loss with no survival link, no compound, and a plausible backfire route |
| 4 | H3: SUR1 activation or blockade as a tumour lever | Survival points one way, the drug line points nowhere, and human genetics fences both directions with disease |
| 5 | H5: withaferin A or the Hsp90 axis as the down arm restoration route | Contradicted as stated by the mission own screen; survives only reframed as an up arm suppression lead that is not about either gene |

### H4 (Rank 1): SLC2A2 protection or restoration in beta cells for diabetes. PENDING tonight atlas result

Supporting evidence:
* The composition adjusted HbA1c association is the mission strongest diabetes line: lower islet SLC2A2 tracks higher HbA1c at partial rho minus 0.342, p 0.0025, after beta cell composition is accounted for (grid-wave-studies.md).
* The bulk islet effect survives the primary composition adjustment (adjusted g minus 0.67, p 0.0021) and the identity only score sensitivity, and does not depend on any one dataset (composition-confound-study.md).
* Direction inside beta cells is lower in every small dataset tested (single-cell-wave-studies.md).
* Human genetics is permissive rather than supportive: common SLC2A2 variation moves fasting glucose and metformin response modestly, and biallelic loss produces dysglycaemia among its features, so GLUT2 dosage and glucose control are connected in humans (Diabetologia 2019; Orphanet review).

Contradicting evidence:
* The within beta cell test has never confirmed: at available donor numbers it could not have, and the sensitivity pool still did not survive correction (single-cell-wave-studies.md).
* Human beta cells express little GLUT2 next to GLUT1 and GLUT3, in the mission own data and in the published literature (composition-confound-study.md; Journal of Biological Chemistry 2013). If GLUT2 is a minor transporter in human beta cells, restoring it there may change little, and the HbA1c association may be carried by hepatic GLUT2 biology or by beta cell identity loss, with SLC2A2 as the readout rather than the cause.
* No restorer compound exists (Scientific Reports 2021). Restoration would need expression level intervention, not a medicine that exists.

Kill criterion: the 48 donor atlas test returns a within beta cell effect that is null with an interval excluding the pooled small dataset estimate (about g minus 0.96), or points in the higher direction. Either result ends the beta cell version of this hypothesis; the HbA1c association would then be read as composition or identity readout, and any remaining SLC2A2 diabetes interest moves to the liver, which is a different hypothesis needing its own brief.

Cheapest decisive next experiment: the atlas test already running tonight is the decisive step and costs nothing further. If it confirms, the next cheapest public data step is a colocalisation check between the SLC2A2 HbA1c and fasting glucose GWAS signals and SLC2A2 expression quantitative trait loci in islet versus liver in public GTEx and GWAS Catalog data, which separates the beta cell compartment from the liver compartment for free. The cheapest wet lab step, as a proposal for a qualified laboratory, is SLC2A2 knockdown and add back in a human beta cell line or stem cell derived islets with glucose stimulated insulin secretion as the readout.

### H2 (Rank 2): exploit SLC2A2 loss metabolically, the glucose dependence angle

Supporting evidence:
* The loss is real inside the tumour cells (single-cell-wave-studies.md), and the published PDAC literature shows the compensating transporter, GLUT1, is raised, prognostic, and functionally important: GLUT1 high tumours and organoids are more chemoresistant, and GLUT1 inhibition improved chemotherapy response in organoid and mouse models (Cell Reports Medicine 2023; Pancreas 2016, PMC4912950).
* This hypothesis does not require restoring anything. It requires the tumour to be dependent on what it switched to, which is a standard, testable synthetic dependency claim.

Contradicting evidence:
* Nothing yet ties the dependency to SLC2A2 loss specifically. GLUT1 dependence in PDAC may track subtype, hypoxia, or KRAS biology rather than GLUT2 status, in which case SLC2A2 is a passenger marker and this hypothesis collapses into a generic GLUT1 hypothesis that owes the mission nothing.
* SLC2A2 survival is null (grid-wave-studies.md), so SLC2A2 low patients do not obviously fare worse, which a strong metabolic vulnerability story might have predicted.
* Gene specific CRISPR dependency scores for SLC2A1, SLC2A2, and SLC2A3 in pancreatic lines were NOT retrieved in this wave (DepMap portal values are not exposed to text search), so the single most relevant public dataset is cited here as an experiment to run, not as evidence in hand. That gap is stated plainly.

Kill criterion: in public DepMap and CCLE data, SLC2A2 low pancreatic cancer cell lines are no more dependent on SLC2A1 (or on glycolysis genes generally) than SLC2A2 high lines, with the comparison powered across the available pancreatic line panel. No differential dependency, no synthetic lethality claim.

Cheapest decisive next experiment: a desk query of the public DepMap and CCLE releases: pancreatic lines split by SLC2A2 expression, compared on SLC2A1, SLC2A3, and glycolysis gene dependency scores. Free, public, and decisive for the differential claim. The cheapest wet lab step, as a proposal for a qualified laboratory, is GLUT1 inhibition or knockdown in paired PDAC lines chosen for high versus low SLC2A2, with growth and chemotherapy sensitivity readouts.

### H1 (Rank 3): restore SLC2A2 expression in tumour ductal cells

Supporting evidence:
* The within cell loss is the largest single cell effect in the mission (minus 4.29 log2 CPM) and arrives with the other identity genes NKX6-1, PDX1, and GCK (single-cell-wave-studies.md), so restoration is, in form, a redifferentiation hypothesis, and redifferentiation is a legitimate oncology idea in principle.

Contradicting evidence:
* Survival is null in every form tested, pooled, subtype, stroma adjusted, and within subtype (falsification-wave-studies.md). A gene whose restoration would help patients would be expected, weakly at least, to show some survival gradient. There is none.
* GLUT2 is a bidirectional, low affinity glucose transporter. Restoring it in a tumour cell could as plausibly raise glucose flux into the cell as suppress growth. The direction of benefit is assumed, not shown, and the published PDAC metabolism literature points at glucose uptake as something tumours want more of, not less (Cell Reports Medicine 2023).
* No compound restores GLUT2, no activator exists, and GLUT2 is most abundant in liver, gut, and kidney (Human Protein Atlas), so systemic expression manipulation has the worst tissue breadth problem of any hypothesis here.

Kill criterion: either of two results. First, forced SLC2A2 reexpression in PDAC models increases growth, glucose uptake coupled growth, or invasion in a qualified laboratory test. Second, the cheaper desk version: in public data, SLC2A2 expression inside malignant cells shows no association with differentiation state or with any favourable tumour feature once subtype is accounted for, leaving the loss as pure identity readout with no functional gradient to exploit.

Cheapest decisive next experiment: desk first. In the mission own single cell tumour data and in public PDAC single cell atlases, test whether SLC2A2 low malignant cells differ from SLC2A2 retaining malignant cells in proliferation and differentiation programmes. The cheapest wet lab step, as a proposal for a qualified laboratory, is inducible SLC2A2 reexpression in a low expressing PDAC line with growth, glucose flux, and differentiation marker readouts.

### H3 (Rank 4): SUR1 activation or blockade as a tumour lever

The direction question, answered first, because this hypothesis fails on it. The survival data say tumours with MORE ABCC8 expression do better (HR 0.893 per standard deviation, grid-wave-studies.md). If expression maps to function at all, the survival data point toward preserving or increasing SUR1 presence, and against blockade. But the drug line supports neither direction: every sulfonylurea (blockers) and diazoxide (the opener) ranked nowhere in either LINCS signature, all corrected q 1.0 (falsification-wave-studies.md). And expression is not channel activity: a tumour ductal cell is not a beta cell, its channel partners and ATP coupling are unverified, and ABCC8 transcript level says nothing direct about open probability.

Supporting evidence:
* The survival association itself: unanimous direction across ten cohorts, zero heterogeneity, surviving correction (grid-wave-studies.md).
* ABCC8 is lower inside tumour ductal cells, so the survival signal is not purely a bulk composition artefact of the tumour samples (single-cell-wave-studies.md).
* SUR1 is genuinely druggable, with approved agents in both directions, which neither other hypothesis here can say.

Contradicting evidence:
* The survival significance leans on one cohort: remove TCGA PAAD and p becomes 0.068 (falsification-wave-studies.md). Bulk ABCC8 in tumour samples also partly tracks residual normal pancreas and islet content, the exact confound the falsification wave flagged, and the cancer side bulk disease effect is dead under composition adjustment.
* The drug line is a clean null in both directions (falsification-wave-studies.md). The one pharmacological dataset the mission holds gives this hypothesis nothing.
* The other cancer literature runs the other way: where SUR1 is high in lung and cervical cancer cells, BLOCKADE is the anti proliferative move (Molecular Cancer Therapeutics 2019; Oncogene 2023). There is no consistent cross cancer direction for SUR1, which is what a passenger or context marker looks like.
* The human safety map is the worst here relative to the prize: Mendelian evidence proves channel blockade causes hyperinsulinism and hypoglycaemia when function falls far enough, and channel overactivation causes neonatal diabetes (Diabetes 2025 commentary; PMC8893938). A systemic SUR1 agent aimed at a tumour would be dosing the beta cell first.

Kill criterion: an independent pancreatic cancer survival cohort, or a pooled reanalysis with TCGA PAAD weight reduced, in which the ABCC8 survival association is null or reverses; or single cell evidence that the ABCC8 survival signal is carried by residual islet or normal ductal content of bulk samples rather than by malignant cells. The first is already halfway met (p 0.068 without TCGA), so this hypothesis is one ordinary replication failure from the end.

Cheapest decisive next experiment: desk only. A survival test of ABCC8 in any public pancreatic cohort not already in the mission pooling, plus a check of whether ABCC8 expression in bulk tumours correlates with islet content scores in the same samples. Both are free public data exercises. No wet lab step is justified until both desk tests pass, and the Mendelian safety map means any eventual laboratory proposal would need tumour restricted delivery as a design premise from the start.

### H5 (Rank 5): withaferin A or the Hsp90 axis as the down arm restoration route

Engaged honestly, as briefed: this hypothesis, as stated, is contradicted by the mission own screen.

Supporting evidence:
* Withaferin A ranks 13 of 3,921 compounds against the cancer signature at corrected q 1.07e-20 (leap-wave-studies.md), and it has animal level pancreatic cancer evidence as an Hsp90 targeting compound, with xenograft growth inhibition published (natural-sources-survey.md, citing Grover 2010).
* Hsp90 inhibitors as a class sit at the top of the same screen (NVP AUY922 rank 3, radicicol rank 9), so the axis, not only the one compound, scores (leap-wave-studies.md).

Contradicting evidence:
* The screen own cross check found that every one of the top 15 compounds, withaferin A included, reverses only the UP arm of the cancer signature and none significantly restores the DOWN arm (leap-wave-studies.md). SLC2A2 and ABCC8 sit in the down arm. Calling withaferin A a down arm restoration route is therefore false on the mission own numbers; it is an up arm suppressor.
* The diabetes signature screen is a clean null, so nothing here touches the diabetes side at all (leap-wave-studies.md).
* Withaferin A pancreatic evidence is animal level only, with no human cancer trial, and its source plant carries published liver injury case reports (natural-sources-survey.md).

Kill criterion: already met for the hypothesis as stated. The down arm overlap for withaferin A in the LINCS screen is not significant, which is the kill result, and it is in hand. The hypothesis is recorded as killed in its stated form, not merely ranked last.

What survives, reframed: an Hsp90 axis up arm suppression lead for PDAC, which is a real but crowded and toxic class story in oncology generally, owes nothing specific to SLC2A2 or ABCC8, and should be carried, if at all, as a separate lead with its own brief. Cheapest decisive next experiment for the reframed version: a desk check of whether any Hsp90 inhibitor in the full 211 compound corrected list shows a significant down arm overlap component anywhere in its score decomposition (leap wave result files), before any laboratory proposal is entertained.

## Plain verdict

Neither gene is a validated target today. Both are expression observations with very different amounts of road under them.

If one gene must be named the better target candidate today, it is SLC2A2, and only on the diabetes side, and only conditionally. It holds the mission only composition adjusted, direction consistent, within cell supported on the tumour side and HbA1c linked on the diabetes side evidence cluster, and its human genetics are permissive: partial GLUT2 reduction in people is a modest glycaemic trait, not a catastrophe, so the safety question for modest modulation is at least askable. Its tumour hypotheses are weak (survival null, restoration could backfire, no pharmacology), and its credible form is H4, protection of whatever GLUT2 function diabetic islets and liver still have, pending the atlas result.

ABCC8 is the better instrumented gene and the worse target. Its pharmacology exists and is precisely mapped by human Mendelian disease in both directions, and that map is exactly the problem: both directions are disease states in people, its survival association is one cohort from losing significance, its drug line is empty in both directions, and the cross cancer literature cannot agree on a direction. SUR1 reads, today, as a prognostic marker worth one more cheap replication test, not as a lever.

The single result that would change this verdict: tonights 48 donor atlas test. If it confirms SLC2A2 lower inside diabetic beta cells at corrected significance, H4 becomes the first mission hypothesis with within cell, composition adjusted, and clinical trait (HbA1c) evidence stacked on one gene in one disease, and SLC2A2 pulls clearly ahead. If it returns a powered null, H4 dies, SLC2A2 falls back to a tumour identity marker with a null survival record, and the honest mission position becomes that neither gene is a target and ABCC8 survival replication is the only cheap test left worth running. On the ABCC8 side, the one result that could reopen it is an independent cohort survival replication that holds without TCGA PAAD; nothing cheaper can move it, because its problem is not missing mechanism, it is a fragile association boxed in by human genetics.

## Sources named in this document

Mission files: single-cell-wave-studies.md; falsification-wave-studies.md; grid-wave-studies.md; leap-wave-studies.md; natural-sources-survey.md; composition-confound-study.md. All in this goal files folder.

Web sources: Monarch Initiative, Fanconi Bickel syndrome disease mechanism page. Orphanet Journal of Rare Diseases, glycogen storage diseases with liver involvement review. Genes 2021, GLUT2 genotype phenotype correlation (PMC8622088). Diabetologia 2019, SLC2A2 rs8192675 and metformin response. Journal of Biological Chemistry 2013, SLC2A2 mutations and beta cell development (PMC3829421). Human Protein Atlas, SLC2A2 and ABCC8 gene pages (proteinatlas.org). Expression Atlas GTEx summary for SLC2A2 via ConductScience library. Scientific Reports 2021, GLUT2 selective inhibitors (s41598-021-93063-5). Pancreas 2016, GLUT1 expression and survival (PMC4912950). PubMed 29404819, GLUT1 in PDAC chemoradiotherapy. Cell Reports Medicine 2023, GLUT1 ALDOB G6PD axis in chemoresistant PDAC (PubMed 37597521). Diabetes 2025, ABCC8 missense variants commentary (American Diabetes Association). Journal of Biological Chemistry, SUR1 mutations causing opposite insulin secretion defects. PMC8893938, ATP sensitive potassium channels in hyperinsulinism and type 2 diabetes. PMC3573904, monogenic hyperinsulinaemic hypoglycaemia review. PMC12840165, neonatal diabetes precision medicine review. Karger, Hormone Research in Paediatrics, focal and diffuse hyperinsulinism. Molecular Cancer Therapeutics 2019, glibenclamide targets SUR1 in non small cell lung carcinoma. Oncogene 2023, KATP channel exploitation by HPV in cervical cancer. Frontiers in Pharmacology 2023, KATP channel subunits in cancers (10.3389/fphar.2023.1115543).

Not accessed, and what it leaves unverified: DepMap and CCLE gene specific CRISPR dependency scores for SLC2A1, SLC2A2, SLC2A3, and ABCC8 in pancreatic lines are not exposed to text search and the portal was not queried interactively in this wave; H2 therefore carries that query as its cheapest decisive experiment rather than as evidence. OMIM, ClinVar, and gnomAD were reached through the secondary sources above rather than through direct record pulls; the Fanconi Bickel and congenital hyperinsulinism phenotypes are multiply corroborated across those sources, but individual variant level classifications were not independently pulled. Open Targets and DrugBank public pages were not separately queried; the druggability statements rest on the Human Protein Atlas target classifications and the primary pharmacology literature cited.
