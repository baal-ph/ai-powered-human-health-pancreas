"""ENDPAC benchmark implementation for the Pancreas Mission.

Scoring follows Sharma and coauthors, Gastroenterology, 2018, as reproduced
in open access summaries of the published table.

Total score equals A plus B plus C.
A is the change in blood glucose category from one year before diabetes
onset to diabetes onset.
B is the weight change score, where weight change is weight at onset
minus weight one year before onset, in kilograms.
C is the age score at diabetes onset.

A score of 3 or higher is the published high risk threshold.
A score of 0 or lower is the published low risk band.
Scores of 1 and 2 are the intermediate band.

This module is a research benchmark. It is not medical advice and it does
not diagnose any person.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class EndpacResult:
    glucose_score: int
    weight_score: int
    age_score: int
    total: int
    band: str


def glucose_category(glucose_mg_dl: float) -> int:
    """Return the published glucose category for a fasting glucose value."""
    if glucose_mg_dl < 100:
        return 1
    if glucose_mg_dl < 110:
        return 2
    if glucose_mg_dl < 126:
        return 3
    if glucose_mg_dl <= 160:
        return 4
    return 5


def weight_score(weight_change_kg: float) -> int:
    """Return the published weight score.

    The published table is written to one decimal place, so the change is
    rounded to one decimal place before the bands are applied.
    """
    change = round(weight_change_kg, 1)
    if change <= -6.0:
        return 6
    if change <= -4.0:
        return 4
    if change <= -2.0:
        return 2
    if change <= 1.9:
        return 0
    if change <= 3.9:
        return -2
    if change <= 5.9:
        return -4
    return -6


def age_score(age_at_onset: float) -> int:
    """Return the published age score."""
    if age_at_onset <= 59:
        return -1
    if age_at_onset <= 69:
        return 0
    return 1


def endpac(
    age_at_onset: float,
    glucose_one_year_before_mg_dl: float,
    glucose_at_onset_mg_dl: float,
    weight_change_kg: float,
) -> EndpacResult:
    """Compute the ENDPAC score from its four raw inputs."""
    a = glucose_category(glucose_at_onset_mg_dl) - glucose_category(
        glucose_one_year_before_mg_dl
    )
    b = weight_score(weight_change_kg)
    c = age_score(age_at_onset)
    total = a + b + c
    if total >= 3:
        band = "high"
    elif total <= 0:
        band = "low"
    else:
        band = "intermediate"
    return EndpacResult(
        glucose_score=a,
        weight_score=b,
        age_score=c,
        total=total,
        band=band,
    )


def auc(scores, outcomes) -> float:
    """Area under the receiver operating curve by the rank method.

    Outcomes are 1 for pancreatic cancer within the follow up window and
    0 otherwise. Ties count as one half, which is the standard handling
    for a coarse points score like this one.
    """
    positives = [s for s, y in zip(scores, outcomes) if y == 1]
    negatives = [s for s, y in zip(scores, outcomes) if y == 0]
    if not positives or not negatives:
        raise ValueError("AUC needs at least one positive and one negative")
    wins = 0.0
    for p in positives:
        for n in negatives:
            if p > n:
                wins += 1.0
            elif p == n:
                wins += 0.5
    return wins / (len(positives) * len(negatives))


def threshold_metrics(scores, outcomes, threshold: int = 3) -> dict:
    """Sensitivity, specificity, and predictive values at a threshold."""
    tp = sum(1 for s, y in zip(scores, outcomes) if s >= threshold and y == 1)
    fp = sum(1 for s, y in zip(scores, outcomes) if s >= threshold and y == 0)
    fn = sum(1 for s, y in zip(scores, outcomes) if s < threshold and y == 1)
    tn = sum(1 for s, y in zip(scores, outcomes) if s < threshold and y == 0)

    def ratio(num, den):
        return num / den if den else None

    return {
        "threshold": threshold,
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
        "true_negatives": tn,
        "sensitivity": ratio(tp, tp + fn),
        "specificity": ratio(tn, tn + fp),
        "positive_predictive_value": ratio(tp, tp + fp),
        "negative_predictive_value": ratio(tn, tn + fn),
        "flagged_share": ratio(tp + fp, tp + fp + fn + tn),
    }


def band_prevalence(scores, outcomes) -> dict:
    """Cancer prevalence inside each published band. This is calibration
    in its plainest form: what share of each band actually had cancer."""
    bands = {"low": [], "intermediate": [], "high": []}
    for s, y in zip(scores, outcomes):
        if s >= 3:
            bands["high"].append(y)
        elif s <= 0:
            bands["low"].append(y)
        else:
            bands["intermediate"].append(y)
    result = {}
    for name, ys in bands.items():
        result[name] = {
            "count": len(ys),
            "cancers": sum(ys),
            "prevalence": (sum(ys) / len(ys)) if ys else None,
        }
    return result
