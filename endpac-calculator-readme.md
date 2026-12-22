# Free ENDPAC calculator

BAAL STUDIOS (Pancreas Mission), December 22, 2026. Free knowledge for humanity, CC BY 4.0. Allegiance to humanity, results and life saving measures as free as possible.

`endpac-calculator.html` is one self contained file. No paywall, no signup, no tracking, no network calls, no JavaScript libraries. It works offline once loaded and reads on a phone in large type. Nothing typed into it leaves the device.

## Scoring source

Point assignments follow the verified ENDPAC implementation in the mission record, checked element by element against the Sharma and coauthors 2018 supplement. Glucose categories, weight bands, age bands, and the high band threshold of 3 or higher are reproduced exactly. The pack worked example, age 72, glucose 95 rising to 180 mg per dL, weight change minus 7.0 kg, gives glucose 4, weight 6, age 1, total 11, high band, in both the verified code and this calculator.

## Honest gaps kept honest

The published score gives no category for a prior blood glucose at or above 126 mg per dL. The calculator declines that case plainly and invents no value. An onset value below 126 mg per dL also gets no score, because ENDPAC onset is defined at that threshold.

Unit choice, decided from the source: the supplement formula takes HbA1c in percent and converts to estimated average glucose, 28.7 times HbA1c percent minus 46.7. The calculator therefore accepts HbA1c in percent through that supplement formula, and HbA1c in mmol per mol through the standard conversion to percent first, percent equals 0.09148 times mmol per mol plus 2.152, labelled as standard conversion on the page and in every result. Fasting glucose in mmol per L uses the standard conversion times 18.016. Weight in pounds uses the standard conversion times 0.45359237. Every conversion used is printed with the result.

## Honest framing printed on the page

Outside validation area under the curve 0.72 to 0.75, internal 0.87 never used as the bar. One in eight ceiling, about 875 of 1,000 pancreatic cancers outside the new onset diabetes route. Not a diagnosis. High score means talk to a doctor about imaging. Low score does not rule out cancer. Complete paper at https://zenodo.org/records/25516379, DOI 10.5281/zenodo.25516379. AI assistance stated. No cure claimed.

## Verification

Calculator logic was run under Node against hand computed cases and cross checked against the verified Python implementation. Pack worked example matched exactly, total 11 high. Low band case total minus 6, intermediate case total 2. Age edges 59, 60, 70 gave minus 1, 0, plus 1. Weight edges minus 6, minus 2, plus 2, plus 6 kg gave plus 6, plus 2, minus 2, minus 6. Glucose category edges 100, 109, 110 prior and 126, 160, 161 onset matched the verified categories. Prior glucose 126 declined as unscored. Onset glucose 125 declined below threshold. Unit routes tested: mmol per L, HbA1c percent, HbA1c mmol per mol, and pounds, each printing its conversion.

Not published or posted anywhere. Release waits on Brody yes on final wording and destination.
