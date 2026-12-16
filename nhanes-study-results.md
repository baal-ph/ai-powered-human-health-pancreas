# NHANES Study Results

Pancreas Mission, third wave, Workstream 1. A real analysis of free CDC NHANES data, run 15 December 2026.
No cure claims, no accuracy claims, no ENDPAC validation claim. Nulls and power failures are stated plainly.

## What ran

Five NHANES cycles were downloaded directly from CDC (XPT files, free, no registration) and pooled: 2011 to 2012, 2013 to 2014, 2015 to 2016, 2017 to 2018, and August 2021 to August 2023. Total pooled N = 51,089 people (9,756; 10,175; 9,971; 9,254; and 11,933 per cycle). Files used per cycle: demographics, diabetes questionnaire, medical conditions, weight history, smoking, body measures, glycohemoglobin, fasting glucose, and prescription medications (the prescription files were downloaded and counted, 90,121 medication records in total; the medication results below use the diabetes questionnaire insulin and pill items, which harmonised cleanly). The 2017 to March 2020 pre pandemic file was not used, to keep harmonisation clean. Full download list, URLs, sizes and checksums: hidden_files/nhanes_study/PROVENANCE.md. Code: hidden_files/nhanes_study/code/ (download.py, analysis.py, mortality.py). Machine readable results: hidden_files/nhanes_study/results/summary.json and mortality_summary.json.

Definitions. Diagnosed diabetes: DIQ010 = yes. Measured diabetes: HbA1c at or above 6.5 percent, or fasting glucose at or above 126 mg/dL in the fasting subsample. Combined diabetes: either. Age at diagnosis is DID040 (the task brief said DIQ040; the actual variable in every cycle codebook is DID040). Diabetes duration = age at exam minus age at diagnosis. Weight 1 year ago is WHD050 and weight 10 years ago is WHD110 in the CDC codebooks (the brief's WHQ030 and WHQ050 names do not hold those weights in these cycles; WHD110 is absent from the 2021 to 2023 weight history file, so the 10 year change uses the four earlier cycles only). Weight change = measured current weight (BMXWT, converted to pounds) minus the self reported past weight. Smoking: SMQ020 (ever) and SMQ040 (current). Medications: DIQ050 (insulin), DIQ070 (pills).

Weights. Population estimates use the examination weight (WTMEC2YR, present under that name in all five cycles), divided by 5 for the five pooled cycle units (divided by 4 for the 2011 to 2018 mortality pool). Fasting glucose means use the fasting subsample weight WTSAF2YR divided by the number of cycles, restricted to the fasting subsample. Standard errors use Taylor linearisation over strata (cycle plus SDMVSTRA) and PSU (SDMVPSU). Both weighted estimates and raw counts are reported.

Pooled context: among adults 20 and older (raw n = 30,426), weighted diagnosed diabetes prevalence was 10.8 percent (SE 0.28) and combined diabetes 13.9 percent (SE 0.32). Raw counts: 4,275 diagnosed and 5,471 combined diabetes cases in the full pooled sample, all ages.

## (a) Recent onset versus long standing diabetes, adults 50 and older

This is a cross sectional characterisation only. It is NOT a test of the ENDPAC hypothesis, which needs weight and glucose trajectories measured before a cancer outcome; NHANES measures everything once, at the exam.

Among adults 50 and older with diagnosed diabetes and a usable duration (raw n = 3,477; a further 69 had diagnosed diabetes but no usable age at diagnosis): recent onset, duration 3 years or less, n = 639; duration 4 to 10 years, n = 1,034; long standing, duration over 10 years, n = 1,804. Sensitivity cut, duration 1 year or less: n = 292.

Survey weighted means (SE) and percentages, recent (3 years or less) versus long standing (over 10 years):

| Measure | Recent onset (n = 639) | Long standing (n = 1,804) |
|---|---|---|
| Mean duration, years | 1.6 (0.07) | 21.8 (0.46) |
| Age, years | 62.7 (0.49) | 67.4 (0.31) |
| Female | 47.7 percent | 48.0 percent |
| Current weight, kg | 93.1 (1.71) | 90.0 (0.78) |
| BMI | 33.1 (0.48) | 32.6 (0.29) |
| Weight change past year, lb | minus 4.7 (1.16), n = 575 | minus 3.7 (0.95), n = 1,571 |
| Weight change past 10 years, lb | plus 10.6 (2.39), n = 457 | minus 4.1 (1.93), n = 1,148 |
| HbA1c, percent | 6.89 (0.09) | 7.41 (0.05) |
| Fasting glucose, mg/dL (fasting weights) | 146.7 (4.11), n = 297 | 158.4 (3.32), n = 809 |
| Insulin use | 9.2 percent | 40.9 percent |
| Diabetes pill use | 73.8 percent | 71.9 percent |
| Ever smoked | 49.2 percent | 50.4 percent |
| Current smoker | 14.8 percent | 11.9 percent |

The middle group (duration 4 to 10 years, n = 1,034) sat between them on most measures: HbA1c 7.44 percent, fasting glucose 160.9 mg/dL, insulin use 20.4 percent, weight change past 10 years plus 2.6 lb, past year minus 4.0 lb.

The 1 year or less sensitivity group (n = 292) looked like a sharper version of the recent group: HbA1c 6.64 percent, fasting glucose 132.1 mg/dL, insulin use 6.9 percent, weight change past 10 years plus 16.7 lb, past year minus 4.7 lb.

Plain reading: in this cross sectional snapshot, people whose diabetes was diagnosed recently are younger, heavier, gained substantial weight over the prior decade (about plus 11 lb weighted, plus 17 lb for the 1 year group), have lower HbA1c and fasting glucose, and rarely use insulin yet. People with long standing diabetes have, on average, lost weight relative to 10 years ago and use insulin far more. Both groups report similar small average weight loss over the past year. None of this orders events in time for any individual, and none of it tests whether recent onset diabetes flags pancreatic cancer.

## (b) Self reported pancreatic cancer: the exact count

Code verified from the cycle codebooks: in MCQ230A to MCQ230D, code 29 is pancreas (pancreatic). The brief's historical code 28 is, in every one of these five cycle codebooks, ovary (ovarian). Counting code 28 would have returned 75 ovarian cancer cases, all in women; that error was caught and corrected before reporting.

Exact count, code 29 in any of MCQ230A to D, pooled across all five cycles: 15 people, out of 51,089 respondents. By cycle: 2011 to 2012: 4; 2013 to 2014: 3; 2015 to 2016: 3; 2017 to 2018: 1; 2021 to 2023: 4. Of the 15: 14 were aged 50 or older; 4 had diagnosed diabetes; 7 met the combined diabetes definition. For scale, 3,341 respondents reported any cancer history.

Statement, plainly: no cancer linked analysis is powered here. Fifteen self reported survivors, of whom 4 have diagnosed diabetes, cannot support any comparison, model, or early detection claim. At the observed rate of about 3 cases per cycle, reaching even 100 cases would take roughly 33 cycles in total, about 66 years of NHANES. Survey data of this design cannot do this job; it would need a longitudinal clinical or registry cohort with diabetes onset dates and later cancer diagnoses, which no free download holds.

## (c) Mortality, public use linked mortality files, 2011 to 2018

The public use linked mortality files (follow up through 31 December 2019) matched cleanly by SEQN for all four 2011 to 2018 cycles, so this part ran. Analysis set: adults 20 and older eligible for mortality follow up (ELIGSTAT = 1), raw n = 22,528, of whom 1,512 had died by the end of follow up (raw count). Weights: examination weight divided by 4. Follow up time is the public file's PERMTH_EXM (person months from exam), which NCHS perturbs for selected records; weighted mean follow up was about 58 months in the no diabetes group and about 50 months in the long standing group, so the proportions below are crude proportions dead over differing follow up windows, not rates and not age adjusted. The diabetes groups differ in age (weighted mean age 46.0 years with no diabetes, 55.7 recent onset, 63.8 long standing), so these gaps largely reflect age and follow up, and no causal reading is offered.

Weighted all cause mortality proportions (SE), adults 20 and older:

| Group | Raw n | Raw deaths | Weighted percent dead |
|---|---|---|---|
| No diabetes | 18,446 | 966 | 3.9 percent (0.23) |
| Recent onset diabetes (duration 3 years or less) | 683 | 61 | 7.0 percent (1.06) |
| Diabetes, duration 4 to 10 years | 978 | 97 | 9.1 percent (1.26) |
| Diabetes, measured only or duration missing | 988 | 105 | 10.1 percent (1.41) |
| Long standing diabetes (duration over 10 years) | 1,433 | 283 | 17.0 percent (1.19) |
| Any diabetes | 4,082 | 546 | 11.6 percent (0.57) |
| Diabetes without recent onset (aggregate of the three non recent diabetes rows) | 3,399 | 485 | 12.6 percent (0.67) |

Broad cause of death (the public file's UCOD_LEADING categories only), weighted shares among all 1,512 decedents: diseases of heart 24.2 percent; malignant neoplasms (all cancers combined) 24.6 percent; all other causes 32.1 percent; chronic lower respiratory diseases 4.8 percent; cerebrovascular diseases 3.5 percent; diabetes mellitus 3.3 percent; accidents 3.2 percent; kidney diseases 1.5 percent; Alzheimer disease 1.6 percent; influenza and pneumonia 1.2 percent. Among decedents with diabetes, the diabetes mellitus category share was higher (about 10.6 percent in the long standing group, 16.2 percent in the 4 to 10 year group) and the malignant neoplasm share lower (15.8 percent long standing, 15.3 percent recent onset) than in decedents without diabetes (27.5 percent malignant neoplasms, 0.2 percent diabetes). These are broad, perturbed public categories.

Nothing pancreatic specific is claimed from mortality, and none can be: UCOD_LEADING has no pancreatic category, malignant neoplasms is all cancers lumped together, and NCHS perturbed cause and timing in the public file.

## Limitations, honestly

Cross sectional: NHANES measures each person once. Duration is arithmetic from a recalled age at diagnosis, not an observed onset date. Weight history is self reported recall (WHD050, WHD110), subject to recall error, and is compared against a measured current weight, which mixes measurement modes. The 10 year weight item is missing from the 2021 to 2023 file, so 10 year changes rest on four cycles. Cancer history is self reported and captures survivors only; pancreatic cancer kills quickly, so the 15 cases are an unrepresentative survivor residue, not incident cases. The fasting glucose numbers rest on the fasting subsample (for example n = 297 recent onset, n = 809 long standing in part (a)). The 2021 to 2023 cycle spans the pandemic period and a longer field period than the two year cycles; it was pooled as one cycle unit for weights, which is an approximation. Mortality follow up and cause in the public files are perturbed by NCHS, follow up windows differ by cycle and group, and the mortality comparisons are not age adjusted. Prescription medication files were downloaded and counted but not analysed drug by drug; medication results rest on the diabetes questionnaire items. A small group with diagnosed diabetes but missing duration (n = 69 in part (a), older, mean age 71.1) is reported in the machine readable results but not interpreted.

## Bottom line

NHANES can characterise diabetes duration groups at population scale, and it did: recent onset diabetes in adults 50 and older comes with a decade of weight gain behind it, lower HbA1c, and little insulin use, against weight loss and heavy insulin use in long standing disease. NHANES cannot connect that picture to pancreatic cancer: exactly 15 self reported pancreatic cancer survivors in 51,089 people, 4 of them with diagnosed diabetes. That is the honest result, and it is a power failure for the cancer question, stated proudly and plainly.
