# Early Detection Solution Package: a Triage Protocol for New Onset Diabetes After Age 50

Pancreas Mission, Workstream 2 of the overnight push, December 16, 2026

## The one rule for reading this package

This package combines three ingredients that were each measured on their own, in different populations, and were never measured together. Every figure that combines them is a calculation under stated assumptions. Every combined figure in this document is labelled modelled, not measured. Nothing here is a diagnosis, a treatment recommendation, or a claim that this pathway has been shown to work in patients. It is a triage design with honest arithmetic, built so a prospective study can test it.

## What the three ingredients are, as measured

1. ENDPAC, the Sharma 2018 score. It scores new onset diabetes using age at onset, weight change, and glucose change. A total of 3 or higher is the high risk band and 0 or lower is the low band. The scoring code used here is the verified implementation at files/endpac_benchmark.py, with benchmark provenance in hidden_files/benchmark/. External validations found an area under the curve of 0.72 and 0.75. The 0.87 figure sometimes quoted is internal, rests on 16 cancer events, and is never used as the bar in this package. In the large validation, cancer was present in about 2.0 percent of the high risk group against 0.7 percent overall in new onset diabetes. In the original report, cancer prevalence inside the high band was 3.6 percent.
2. The urinary panel of Debernardi and coauthors: creatinine, LYVE1, REG1B, and TFF1, studied in 590 patients of whom 199 had pancreatic cancer, an enriched case control design. Panel area under the curve 0.866 (interval 0.835 to 0.895) for cancer against all non cancer. Sensitivity 0.633 at 90 percent specificity, 0.513 at 95 percent specificity, and 0.241 at 99 percent specificity. Age matched area under the curve was 0.822 on the main comparison and 0.733 against benign disease alone. The markers add plus 0.150 area under the curve over age and sex alone. Early stage sensitivity is unestimable in that dataset: 16 stage I cases in total, and 0 of 3 stage IA cases detected. At 1 percent prevalence, about 9 percent of positives at the 95 percent specificity operating point would be true cancers in the panel study own worked example.
3. The Czech national count: all 2,547 pancreatic cancer cases diagnosed in Czechia in 2022. New onset diabetes within 3 years before diagnosis appeared in 319 cases, 12.52 percent under the broad diabetes definition and 11.07 percent under the narrow one. The window curve under the broad definition runs 7.22 percent at 1 year, 12.52 percent at 3 years, and 17.51 percent at 5 years. The first year carries about 58 percent of the 3 year signal. Ages 60 to 74 hold the highest share, 14.40 percent at 3 years, and ages 60 and over carry over 85 percent of the new onset cases. This deposit counts cancer cases only. It has no denominator of people with new onset diabetes, so it gives a capture ceiling and never a predictive value.

## The stepwise protocol

### Step 0. Eligibility

Input: a person with new onset diabetes, meaning a first diabetes diagnosis or first qualifying glucose result with no diabetes in the prior record, using the mission protocol definition in the early detection package.

Rule: age 50 or older at onset, and inside the 3 year window after onset, with effort front loaded into year 1.

Measured basis: the ENDPAC population was age 50 and over. The Czech curve shows the signal is front loaded, with about 58 percent of the 3 year signal in year 1, and concentrated at ages 60 to 74, though eligibility here stays at 50 and over to match ENDPAC.

Assumption load at this step: low. The Czech shares come from one country and one year, and using them for any other population is an extrapolation.

What this step decides: who enters scoring at all. Everyone else follows ordinary diabetes care under their own clinician. This package gives no advice to any individual.

### Step 1. ENDPAC scoring

Input: age at onset, glucose one year before onset, glucose at onset, and weight change, scored by files/endpac_benchmark.py exactly as published.

Rule: a total of 3 or higher puts the person in the high band and on to Step 2. Scores of 1 and 2 are intermediate and scores of 0 or lower are low; in this protocol only the high band advances, and that choice is part of what the worked numbers price.

Measured basis: external area under the curve 0.72 to 0.75, and the large validation enrichment of 2.0 percent cancer prevalence in the high band against 0.7 percent overall, a ratio of 2.857.

Assumption load at this step: material, and stated in full in the ledger below. The large validation in the record reports band prevalences and area under the curve but no sensitivity at the threshold of 3, so the share of cancers the high band captures is not a measured number in the record. This package parametrises it. The central worked tables assume an ENDPAC sensitivity of 0.50 at the threshold, labelled as an assumption everywhere it is used, with 0.30 and 0.70 shown as a range. Given the measured enrichment ratio of 2.857, an assumed sensitivity of 0.50 implies a high band share of 17.5 percent of entrants and an implied specificity near 0.83 at low prevalence, which sits close to the 85 percent specificity of the small original report. That closeness is a coherence check only, across different cohorts, and is not validation.

### Step 2. Urinary panel, applied inside the high band only

Input: a urine sample from each person in the ENDPAC high band, tested with the four marker panel.

Rule: two operating points are priced separately and never blended. Rule (a) uses the 95 percent specificity point, sensitivity 0.513. Rule (b) uses the 90 percent specificity point, sensitivity 0.633. A positive panel result advances the person to Step 3.

Measured basis: the sensitivities and specificities above, measured in the Debernardi enriched case control against all non cancer.

Assumption load at this step: the highest in the package. The panel was never measured in an ENDPAC stratified cohort, never measured in people with new onset diabetes as a screening population, and its samples were diagnostic rather than prediagnostic. This package assumes its sensitivity and specificity carry over unchanged into the high band, and assumes its errors are independent of ENDPAC errors given disease status. Both assumptions are unverified. Section 5 below is devoted to what happens if the independence assumption fails.

### Step 3. Imaging referral for double positives

Input: people positive at both Step 1 and Step 2.

Rule: referral for pancreatic imaging, such as MRI or endoscopic ultrasound, under a clinician judgement in a real service. This package specifies the referral rule and its arithmetic only. It does not recommend imaging for any person.

Measured basis: none for the combined pathway. No study in the record imaged double positives and counted outcomes.

Assumption load: every number attached to this step is modelled, not measured.

People who are ENDPAC high but panel negative, and everyone below the high band, stay in ordinary follow up in this design. The arithmetic below shows what that costs in missed cancers, plainly: under the central assumption the pathway finds about a quarter to a third of the cancers present in the new onset route, modelled, not measured. It is a concentration tool, not a net that catches most cases.

## Worked numbers

Method in one paragraph. Start with 10,000 people entering at Step 0. Fix a prevalence of pancreatic cancer within 3 years for that population at one of three stated values: 0.7 percent (the overall rate in the large ENDPAC validation), 1 percent (a round planning value, also the prevalence in the panel study own worked example), and 3.6 percent (the cancer prevalence inside the original report high band, used here as a high prevalence stress case for the whole entering population, which is a deliberate overstatement scenario and is labelled as such). Apply the measured enrichment ratio of 2.857 to get the modelled prevalence inside the high band at each overall prevalence. Apply the assumed ENDPAC sensitivity of 0.50 to get cancers and non cancers inside the band. Apply the measured panel sensitivity and false positive rate inside the band. Count who reaches imaging, cancers found, false positives, false positives per true case, and the number needed to image per cancer found, which is the count of imaged people divided by cancers found. All counts are expected values, so fractions of a person appear before rounding. Every figure in the Step 2 rows and every combined figure is modelled, not measured. The Step 1 rows use the measured enrichment ratio together with the assumed ENDPAC sensitivity, so their counts are also modelled, not measured, except the within band prevalence itself at 0.7 percent overall, which restates the large validation.

### Step 1 alone, for comparison: imaging everyone in the ENDPAC high band

Per 10,000 entrants, central assumption ENDPAC sensitivity 0.50, implied high band 1,750 people at every prevalence in this table because the band share follows from the assumed sensitivity and the fixed enrichment ratio. Modelled, not measured, except as noted above.

| Overall prevalence | Cancers entering | Imaged | Cancers found | False positives | False positives per true case | Number needed to image | Within band prevalence |
|---|---|---|---|---|---|---|---|
| 0.7 percent | 70 | 1,750 | 35.0 | 1,715 | 49.0 | 50.0 | 2.00 percent |
| 1 percent | 100 | 1,750 | 50.0 | 1,700 | 34.0 | 35.0 | 2.86 percent |
| 3.6 percent | 360 | 1,750 | 180.0 | 1,570 | 8.72 | 9.72 | 10.29 percent |

### Rule (a): ENDPAC high band, then panel at 95 percent specificity, sensitivity 0.513

Per 10,000 entrants. Panel tested: 1,750 at each prevalence. All Step 2 figures modelled, not measured.

| Overall prevalence | Imaged | Cancers found | False positives | False positives per true case | Number needed to image | Positive predictive value |
|---|---|---|---|---|---|---|
| 0.7 percent | 103.7 | 18.0 | 85.8 | 4.78 | 5.78 | 17.3 percent |
| 1 percent | 110.7 | 25.7 | 85.0 | 3.31 | 4.31 | 23.2 percent |
| 3.6 percent | 170.8 | 92.3 | 78.5 | 0.85 | 1.85 | 54.1 percent |

Modelled combined sensitivity within the new onset route under rule (a): 0.50 times 0.513 equals 0.2565, about 26 of every 100 cancers present in the route found, and about 74 missed by the pathway, most of them at Step 1. Modelled, not measured.

### Rule (b): ENDPAC high band, then panel at 90 percent specificity, sensitivity 0.633

Per 10,000 entrants. Panel tested: 1,750 at each prevalence. All Step 2 figures modelled, not measured.

| Overall prevalence | Imaged | Cancers found | False positives | False positives per true case | Number needed to image | Positive predictive value |
|---|---|---|---|---|---|---|
| 0.7 percent | 193.7 | 22.2 | 171.5 | 7.74 | 8.74 | 11.4 percent |
| 1 percent | 201.6 | 31.7 | 170.0 | 5.37 | 6.37 | 15.7 percent |
| 3.6 percent | 270.9 | 113.9 | 157.0 | 1.38 | 2.38 | 42.1 percent |

Modelled combined sensitivity within the new onset route under rule (b): 0.50 times 0.633 equals 0.3165, about 32 of every 100 cancers present in the route found. Modelled, not measured.

Reading the two rules against each other, at 1 percent prevalence, modelled, not measured: rule (b) finds about 6 more cancers per 10,000 entrants than rule (a), 31.7 against 25.7, at the cost of about 91 more imaging referrals, 201.6 against 110.7, and a worse false positive load per true case, 5.37 against 3.31. Rule (a) is the conservative imaging rule. Rule (b) is the higher capture rule. Neither dominates; the choice is a capacity and values choice for a real service, not a choice this package makes.

### How the assumed ENDPAC sensitivity moves the answer

At 1 percent prevalence the ratios do not move at all when the assumed ENDPAC sensitivity changes, because the within band prevalence is fixed by the measured enrichment ratio. Only the counts scale, in direct proportion. Modelled, not measured.

| Assumed ENDPAC sensitivity | Implied high band share | Rule (a) imaged | Rule (a) found | Rule (b) imaged | Rule (b) found |
|---|---|---|---|---|---|
| 0.30, assumption | 10.5 percent | 66.4 | 15.4 | 121.0 | 19.0 |
| 0.50, central assumption | 17.5 percent | 110.7 | 25.7 | 201.6 | 31.7 |
| 0.70, assumption | 24.5 percent | 154.9 | 35.9 | 282.3 | 44.3 |

False positives per true case and number needed to image are identical in all three rows within each rule: 3.31 and 4.31 for rule (a), 5.37 and 6.37 for rule (b), at 1 percent prevalence. Modelled, not measured. This is the honest shape of the uncertainty: the efficiency of the pathway per cancer found is set by measured quantities, and the total yield is set by an unmeasured one.

### The Czech ceiling: capture against all pancreatic cancers

The tables above count only cancers inside the new onset diabetes route. The Czech national count bounds that route itself: at most 12.52 percent of all pancreatic cancers, broad definition, or 11.07 percent narrow, had new onset diabetes within 3 years before diagnosis. The other roughly 88 percent sit outside this route entirely and no version of this protocol can reach them.

Applying the ceiling to the modelled within route capture, modelled, not measured: under rule (a), 0.1252 times 0.2565 equals 0.0321, about 32 cancers found per 1,000 pancreatic cancers in the whole population. Under rule (b), 0.1252 times 0.3165 equals 0.0396, about 40 per 1,000. On the narrow definition the figures are about 28 per 1,000 under rule (a) and about 35 per 1,000 under rule (b). Even a perfect test inside this route, with no losses at any step, could reach at most 125 per 1,000 under the broad definition. That ceiling is measured, Czechia 2022; the capture figures under it are modelled, not measured.

## The independence assumption, and what correlated errors would do

The largest unverified assumption in this package is that the urinary panel behaves inside the ENDPAC high band exactly as it behaved in the Debernardi case control, with errors independent of ENDPAC errors given disease status. There are concrete reasons to doubt it. ENDPAC flags people for weight loss and rising glucose. Benign pancreatic disease causes weight loss and glucose disturbance too, and benign disease is exactly the comparison against which the panel performs worst, area under the curve 0.733 age matched against benign disease alone against 0.822 against all non cancer. If the non cancers concentrated in the high band are disproportionately people with benign pancreatic disease, the panel false positive rate inside the band will be higher than the case control rate used here, and every false positive count in this package is then an underestimate. The cancers may also differ: cancers that produce a strong ENDPAC signal may be more advanced, and the panel sensitivity by stage is unestimable for early stage disease, so the panel sensitivity inside the band could run higher or lower than 0.513 or 0.633 with no data in the record to settle it.

Scenario table at 1 percent prevalence under rule (a), per 10,000 entrants, varying only what happens inside the band. Every row modelled, not measured.

| Scenario | Imaged | Cancers found | False positives per true case | Number needed to image | Positive predictive value |
|---|---|---|---|---|---|
| Base, independence assumed | 110.7 | 25.7 | 3.31 | 4.31 | 23.2 percent |
| Panel false positive rate inside band 1.5 times base, 7.5 percent | 153.2 | 25.7 | 4.97 | 5.97 | 16.7 percent |
| Panel false positive rate inside band double base, 10 percent | 195.7 | 25.7 | 6.63 | 7.63 | 13.1 percent |
| Panel sensitivity inside band 0.40 instead of 0.513 | 105.0 | 20.0 | 4.25 | 5.25 | 19.0 percent |

The lesson of the scenarios, modelled, not measured: correlated false positives inflate the imaging load roughly in proportion and erode predictive value, but they do not explode it at these operating points, because the high band is already small. The deeper risk is the other direction of transport failure, that prediagnostic panel sensitivity is far below the diagnostic sensitivity measured by Debernardi, in which case cancers found falls in direct proportion and no table here survives. Only prediagnostic samples in a new onset cohort can settle that, which is what the validation study below is for.

## Sample size for prospective validation

All inputs that are assumptions are labelled. All resulting sizes are modelled, not measured, planning figures.

### Precision for sensitivity and for positive predictive value

Formula, normal approximation for a proportion: the count needed equals z squared times p times (1 minus p), divided by d squared, with z equal to 1.96 for 95 percent confidence and d equal to 0.05 for a plus or minus 5 point interval.

Sensitivity. The quantity to estimate is the combined pathway sensitivity within the new onset route, modelled at 0.2565 under rule (a) and 0.3165 under rule (b), both modelled, not measured, and both resting on the assumed ENDPAC sensitivity of 0.50.

1. Rule (a): cancers needed equals 3.8416 times 0.2565 times 0.7435, divided by 0.0025, which is 294 cancers. At 1 percent prevalence that is a cohort of 29,400 people with new onset diabetes followed for 3 years, using the conservative rounding convention described in the recomputation note. With 10 percent loss to follow up allowed on top, about 32,700.
2. Rule (b): cancers needed equals 333. Cohort at 1 percent prevalence: 33,300, or about 37,000 with 10 percent loss allowed.
3. Conservative check at the maximum variance point, sensitivity 0.50: cancers needed equals 385, cohort 38,500 at 1 percent prevalence. A study sized at 38,500 covers the sensitivity precision target for any true sensitivity, under the stated approximation.

Positive predictive value. The quantity is the share of imaged double positives who have cancer, modelled at 23.2 percent under rule (a) and 15.7 percent under rule (b) at 1 percent prevalence, both modelled, not measured.

1. Rule (a): imaged people needed equals 274. At the modelled imaging rate of about 111 per 10,000 entrants, that is a cohort of about 24,800.
2. Rule (b): imaged people needed equals 204. At the modelled imaging rate of about 202 per 10,000 entrants, that is a cohort of about 10,100.

The governing requirement is the larger of the two for each rule. Sensitivity governs for both rules: about 29,400 entrants for rule (a) and about 33,300 for rule (b), uninflated, at 1 percent prevalence. At 0.7 percent prevalence the same cancer counts require cohorts about 1.43 times larger, about 42,000 and about 47,600. A single cohort of about 38,500 entrants at 1 percent prevalence, followed for the full 3 year window, covers both rules at the stated precision under every assumption above. That is the headline validation size this package proposes, and it is a planning figure, modelled, not measured.

### Power to show the pathway beats ENDPAC alone on area under the curve by 0.03

Question: size a paired study, both scores measured on the same cohort, to detect an area under the curve improvement of 0.03 over ENDPAC alone with 80 percent power at two sided alpha 0.05.

Inputs and their status. Baseline area under the curve 0.735: an assumption, chosen as the midpoint of the measured external validation range 0.72 to 0.75. Target 0.765: baseline plus the stated 0.03. Prevalence 1 percent, so controls outnumber cases 99 to 1. Correlation between the two area under the curve estimates on the same cohort: an assumption, shown at 0.40, 0.60, and 0.80, with 0.60 as the central planning value. Method: Hanley and McNeil variance for each area under the curve, combined for a paired difference as variance of the difference equals the sum of the two variances minus twice the correlation times the product of their standard errors, solved for the case count at which the standard error of the difference equals 0.03 divided by (1.96 plus 0.8416).

Results, modelled, not measured: at correlation 0.60, 563 cancers are needed, a cohort of 56,300 at 1 percent prevalence. At correlation 0.40, 844 cancers and 84,400 entrants. At correlation 0.80, 282 cancers and 28,200 entrants. The spread is the honest message: the required size depends more on the assumed correlation, which no data in the record measures, than on anything else. The precision target above, about 38,500 entrants and about 385 cancers, would suffice for the area under the curve comparison only if the true correlation is near 0.70 or higher. A study that must answer both questions under the central correlation assumption should plan on about 56,300 entrants. Modelled, not measured.

Two cautions on this calculation. First, the combined pathway as specified is a two step rule, not a single continuous score, so an area under the curve for the pathway requires defining a combined score, for example ENDPAC score plus panel result, before the comparison is meaningful. That definition must be fixed before data collection. Second, the Hanley and McNeil formula is an approximation that runs optimistic for coarse scores with many ties, as ENDPAC is. A DeLong based calculation on pilot data should replace it before any funding decision.

## Runnable path and worked example

Scoring entry point: files/endpac_benchmark.py in this goal folder. Run its tests with python3 test_endpac_benchmark.py in the same folder. Output when run for this package: All ENDPAC unit tests passed, followed by the synthetic pipeline check, which is generated data only and is not evidence.

Worked example patient, scored by actually running that code for this package. Inputs: age at onset 72, glucose one year before onset 95 mg per dL, glucose at onset 180 mg per dL, weight change minus 7.0 kg. Real output:

    EndpacResult(glucose_score=4, weight_score=6, age_score=1, total=11, band='high')

Reading it: glucose category rose from category 1 to category 5, a glucose score of 4. Weight loss of 7.0 kg scores 6. Age 72 scores 1. Total 11, well above the threshold of 3, band high, so this example patient would advance to Step 2 under the protocol. Two contrast cases from the same run: age 70, glucose 105 to 145, weight change plus 0.5 kg gives total 3 and band high, exactly on the threshold. Age 54, glucose 115 to 140, weight change plus 5.0 kg gives total minus 4 and band low.

Every worked table in this package regenerates from code in hidden_files/solution_package/: primary_calculations.py writes results_primary.json and results_primary.csv, scenarios.py writes results_scenarios.json, and check_calculations.py, written separately, writes results_check.json and recomputation_comparison.md.

## Independent recomputation

A second script, written separately from the primary script and using exact rational arithmetic and a different sample size search method, recomputed every worked number. Outcome: agreement on every table entry, every ratio, the Czech ceiling figures, and every area under the curve sample size. Four cohort size figures differed by less than 0.4 percent, all from one identified cause: the primary script rounds up once at the end, while the check script rounds the required cancer count up to a whole person before scaling to a cohort. The check convention is more conservative, its figures are the ones quoted as headline planning numbers above, and the difference is recorded in hidden_files/solution_package/DISCREPANCY_NOTE.md and in recomputation_comparison.md. Nothing was silently fixed in either script.

## Assumptions ledger

Measured, from the record:

1. ENDPAC threshold 3 or higher high, 0 or lower low, verified code.
2. ENDPAC external area under the curve 0.72 and 0.75; 0.87 internal on 16 events, not used.
3. Large validation: 2.0 percent cancer prevalence in the high band, 0.7 percent overall. Enrichment ratio 2.857 follows arithmetically.
4. Original report high band cancer prevalence 3.6 percent.
5. Panel sensitivity 0.513 at 95 percent specificity and 0.633 at 90 percent specificity, cancer against all non cancer, enriched case control, 590 patients and 199 cancers.
6. Panel area under the curve 0.866 overall, 0.822 age matched, 0.733 age matched against benign disease; markers add plus 0.150 over age and sex.
7. Czech counts: 2,547 cases, 12.52 percent broad and 11.07 percent narrow within 3 years, window curve, first year about 58 percent of the 3 year signal, ages 60 to 74 at 14.40 percent, ages 60 and over carrying over 85 percent of new onset cases. No denominator exists in that deposit.

Assumed, labelled, and load bearing:

1. ENDPAC sensitivity at the threshold: assumed 0.50 central, 0.30 to 0.70 range. Not in the record for the large validation. Implied high band share 17.5 percent and implied specificity near 0.83 follow from it and from the measured enrichment ratio.
2. Constant enrichment ratio: the modelled within band prevalence at 1 percent and at 3.6 percent overall prevalence assumes the ratio 2.857 holds at those prevalences. It is measured only at 0.7 percent overall.
3. Panel transport: panel sensitivity and specificity inside the ENDPAC high band equal the case control values. Unverified, and the panel was never measured in a new onset or an ENDPAC stratified cohort.
4. Independence: panel errors independent of ENDPAC errors given disease status. Flagged as the largest unverified assumption, with scenarios in Section 5.
5. Prediagnostic equivalence: panel performance on diagnostic samples is used as if it applied before diagnosis. The record contains no prediagnostic panel data at all.
6. Sample size inputs: anticipated combined sensitivities and predictive values from the modelled tables, baseline area under the curve 0.735 as the midpoint of a measured range, area under the curve correlation 0.40 to 0.80 with 0.60 central, normal approximations throughout, and 1 percent prevalence for cohort scaling.
7. The 3.6 percent overall prevalence table is a stress scenario, not a population estimate: 3.6 percent was measured as a within band prevalence, not as an overall new onset prevalence.

## Honest limitations

1. No combined figure in this package is measured. The pathway has never been run on any cohort. The tables are what the measured ingredients would imply if the stated assumptions held, and several assumptions are exactly the kind that fail in transport to a new population.
2. Early stage benefit is unknown twice over. Panel sensitivity for early stage cancer is unestimable in its dataset, 0 of 3 stage IA cases detected among 16 stage I cases in total, and the Czech deposit holds no stage data. Nothing here shows this pathway finds cancers earlier in stage, and nothing here shows earlier detection in this route saves lives. Those are prospective study questions.
3. The panel evidence is one collection, internally validated only, with diagnostic samples, spectrum bias visible inside it, and performance that falls against benign disease, which is the comparison a real service faces.
4. ENDPAC itself is modest: external area under the curve 0.72 to 0.75, and under the central assumption here it passes only half the route cancers to Step 2 before the panel removes about half to two thirds of the rest. The pathway concentrates imaging well, modelled at 4.31 to 6.37 imaged per cancer found at 1 percent prevalence against 35 for imaging the whole high band, modelled, not measured, and it does so by missing most cancers in the route. Both halves of that sentence must travel together.
5. The Czech ceiling caps the whole idea: at most about one cancer in eight sits in this route at all, Czechia 2022, broad definition. Against all pancreatic cancers the modelled capture of this pathway is about 32 to 40 per 1,000, modelled, not measured.
6. Costs, harms of imaging false positives beyond the count itself, capacity, and patient experience are not modelled here. A number needed to image of 4.31, modelled, not measured, is an efficiency figure, not a judgement that the imaging is worth it.
7. This package is research design and arithmetic. It is not medical advice, it recommends no test or treatment for any person, and it makes no cure claim of any kind.

## Files

1. This package: files/early-detection-solution-package.md
2. Scoring entry point: files/endpac_benchmark.py, tests at files/test_endpac_benchmark.py, benchmark provenance in hidden_files/benchmark/
3. Primary calculations: hidden_files/solution_package/primary_calculations.py, with results_primary.json and results_primary.csv
4. Correlated error scenarios: hidden_files/solution_package/scenarios.py, with results_scenarios.json
5. Independent recomputation: hidden_files/solution_package/check_calculations.py, with results_check.json, recomputation_comparison.md, and DISCREPANCY_NOTE.md
