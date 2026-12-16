# ENDPAC Benchmark Built and Tested

Pancreas Mission, early detection lane
Built December 14, 2026

## What was built

The early detection package said the benchmark comes first, before any new model, and that the benchmark code and a synthetic data pipeline test were free to build now. That step is done.

1. `endpac_benchmark.py` implements the published ENDPAC scoring exactly: glucose category change plus weight change score plus age score, with a total of 3 or higher as the high risk band and 0 or lower as the low risk band.
2. The same file carries the evaluation code the proof standard requires: area under the curve, sensitivity, specificity, positive and negative predictive value at the threshold of 3, the share of people flagged, and cancer prevalence inside each band.
3. `test_endpac_benchmark.py` holds unit tests for every scoring band boundary, worked examples including a case landing exactly on the threshold of 3, metric checks on known values, and a synthetic cohort run that exercises the full path from raw inputs to final metrics.

## Verification

All unit tests pass. The synthetic run scored 20,000 generated people and produced ordered bands, with prevalence rising from the low band through the intermediate band to the high band, which is the shape the plumbing must produce.

The synthetic numbers are not evidence about real patients. The generated cancer cases were built with a stronger signal than real cohorts show, so the synthetic area under the curve of 0.84 must never be quoted as performance. Real ENDPAC validations found 0.72 to 0.75, and that remains the honest bar.

## Why this matters for the mission

Any model we build now has to beat this exact implementation on held out data, with the same metrics reported the same way, or it does not count. The benchmark is frozen in code rather than described in prose, so nobody, including us, can quietly move the bar later.

## What is next, in order

1. Draft the data access applications and the research partner pitch from the package outline, ready to send once Brody approves the exact text and recipients.
2. Build the feature pipeline that turns cohort records into model inputs under the anti leakage rules in the protocol, tested on synthetic records shaped like the real fields.
3. Only after real data access lands: run ENDPAC unchanged on that data first, report its numbers, then develop candidate models against it.

Nothing in this step involved substances, so the natural sources first rule does not apply here. It governs intervention research when that lane opens.
