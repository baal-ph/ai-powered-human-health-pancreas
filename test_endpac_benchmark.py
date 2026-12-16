"""Tests for the ENDPAC benchmark, plus a synthetic pipeline check.

The synthetic cohort exists only to prove the scoring and metrics code
runs end to end. It is generated data with a built in signal, so its
numbers say nothing about real patients and must never be quoted as
performance.
"""

import random

from endpac_benchmark import (
    age_score,
    auc,
    band_prevalence,
    endpac,
    glucose_category,
    threshold_metrics,
    weight_score,
)


def test_glucose_categories():
    assert glucose_category(99) == 1
    assert glucose_category(100) == 2
    assert glucose_category(109) == 2
    assert glucose_category(110) == 3
    assert glucose_category(125) == 3
    assert glucose_category(126) == 4
    assert glucose_category(160) == 4
    assert glucose_category(161) == 5


def test_weight_scores():
    assert weight_score(-6.0) == 6
    assert weight_score(-8.5) == 6
    assert weight_score(-5.9) == 4
    assert weight_score(-4.0) == 4
    assert weight_score(-3.9) == 2
    assert weight_score(-2.0) == 2
    assert weight_score(-1.9) == 0
    assert weight_score(0.0) == 0
    assert weight_score(1.9) == 0
    assert weight_score(2.0) == -2
    assert weight_score(3.9) == -2
    assert weight_score(4.0) == -4
    assert weight_score(5.9) == -4
    assert weight_score(6.0) == -6


def test_age_scores():
    assert age_score(50) == -1
    assert age_score(59) == -1
    assert age_score(60) == 0
    assert age_score(69) == 0
    assert age_score(70) == 1
    assert age_score(85) == 1


def test_worked_examples():
    # Older onset, glucose jumps two categories, heavy weight loss.
    r = endpac(72, 95, 180, -7.0)
    assert (r.glucose_score, r.weight_score, r.age_score) == (4, 6, 1)
    assert r.total == 11 and r.band == "high"

    # Younger onset, glucose rises one category, weight gained.
    r = endpac(54, 115, 140, 5.0)
    assert (r.glucose_score, r.weight_score, r.age_score) == (1, -4, -1)
    assert r.total == -4 and r.band == "low"

    # Middle case landing in the intermediate band.
    r = endpac(65, 105, 150, -1.0)
    assert (r.glucose_score, r.weight_score, r.age_score) == (2, 0, 0)
    assert r.total == 2 and r.band == "intermediate"

    # Exactly at the published high risk threshold.
    r = endpac(70, 118, 145, 0.5)
    assert r.total == 2 and r.band == "intermediate"
    r = endpac(70, 105, 145, 0.5)
    assert r.total == 3 and r.band == "high"


def test_metrics_on_known_values():
    scores = [5, 4, 3, 2, 1, 0, -1, -2]
    outcomes = [1, 1, 0, 1, 0, 0, 0, 0]
    m = threshold_metrics(scores, outcomes, threshold=3)
    assert m["true_positives"] == 2
    assert m["false_positives"] == 1
    assert m["false_negatives"] == 1
    assert m["true_negatives"] == 4
    assert abs(m["sensitivity"] - 2 / 3) < 1e-9
    assert abs(m["specificity"] - 4 / 5) < 1e-9
    assert abs(m["positive_predictive_value"] - 2 / 3) < 1e-9

    bands = band_prevalence(scores, outcomes)
    assert bands["high"]["count"] == 3 and bands["high"]["cancers"] == 2
    assert bands["low"]["count"] == 3 and bands["low"]["cancers"] == 0

    # Perfect separation gives an AUC of exactly 1.
    assert auc([3, 4, 0, 1], [1, 1, 0, 0]) == 1.0
    # A constant score gives an AUC of exactly one half.
    assert auc([2, 2, 2, 2], [1, 1, 0, 0]) == 0.5


def synthetic_pipeline_check(n=20000, seed=222):
    """Run the full scoring and metrics path on generated data.

    Cancer cases are generated older, with more weight loss and a bigger
    glucose jump, roughly in the direction the literature reports. This
    checks the plumbing only.
    """
    rng = random.Random(seed)
    scores = []
    outcomes = []
    for _ in range(n):
        cancer = 1 if rng.random() < 0.01 else 0
        if cancer:
            age = rng.gauss(68, 8)
            glucose_before = rng.gauss(104, 12)
            glucose_at = rng.gauss(175, 35)
            weight_change = rng.gauss(-3.5, 3.5)
        else:
            age = rng.gauss(63, 9)
            glucose_before = rng.gauss(108, 11)
            glucose_at = rng.gauss(150, 28)
            weight_change = rng.gauss(0.5, 3.0)
        age = max(50, min(95, age))
        result = endpac(age, glucose_before, glucose_at, weight_change)
        scores.append(result.total)
        outcomes.append(cancer)
    return {
        "n": n,
        "cancers": sum(outcomes),
        "auc": auc(scores, outcomes),
        "threshold_3": threshold_metrics(scores, outcomes, threshold=3),
        "bands": band_prevalence(scores, outcomes),
    }


if __name__ == "__main__":
    test_glucose_categories()
    test_weight_scores()
    test_age_scores()
    test_worked_examples()
    test_metrics_on_known_values()
    print("All ENDPAC unit tests passed.")
    summary = synthetic_pipeline_check()
    print("Synthetic pipeline check, generated data only, not evidence:")
    print(summary)
