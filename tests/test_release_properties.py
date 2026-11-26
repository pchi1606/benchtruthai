"""Property tests (Hypothesis) for the benchtruthai release gate.

Invariants for the match rule, the Wilson interval, sensitivity
bands, and scoring reports, over generated inputs. Added by the
2026-11-22 framework for release testing (layer L2, based on properties
tests). The Wilson bounds invariant (0 <= lo <= p <= hi <= 1) is the
test that caught the excursion in floating point arithmetic below 0.0 before
the fix and the unhandled crash in the math domain on counts out of range.
"""
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from benchtruthai import (
    error_rates,
    load_records,
    matches,
    score_predictions,
    sensitivity_band,
    wilson_interval,
)

SETTINGS = settings(max_examples=80, deadline=None)
FINITE = st.floats(min_value=-1e6, max_value=1e6, allow_nan=False, allow_infinity=False)


@SETTINGS
@given(FINITE)
def test_matches_reflexive_for_finite_values(x):
    assert matches(x, x) is True


@SETTINGS
@given(FINITE, st.floats(min_value=0.0, max_value=0.99))
def test_matches_inside_tolerance(optimum, frac):
    tol = max(1e-3, 1e-4 * abs(optimum))
    assert matches(optimum + frac * tol, optimum) is True
    assert matches(optimum - frac * tol, optimum) is True


@SETTINGS
@given(FINITE, st.floats(min_value=1.05, max_value=10.0))
def test_matches_outside_tolerance(optimum, mult):
    tol = max(1e-3, 1e-4 * abs(optimum))
    assert matches(optimum + mult * tol, optimum) is False


@SETTINGS
@given(st.integers(min_value=0, max_value=500), st.integers(min_value=0, max_value=500))
def test_wilson_interval_bounds(k_extra, n):
    k = min(k_extra, n)
    lo, hi = wilson_interval(k, n)
    if n == 0:
        assert (lo, hi) == (0.0, 1.0)
    else:
        # The interval contains k/n mathematically; 1e-9 absorbs the
        # rounding in the last ulp, seen at the boundary (k == n gives an
        # upper endpoint of 1.0 - 1 ulp before clamping).
        assert 0.0 <= lo <= k / n + 1e-9
        assert k / n - 1e-9 <= hi <= 1.0


def test_wilson_interval_rejects_out_of_range_counts():
    with pytest.raises(ValueError):
        wilson_interval(5, 3)  # more successes than trials
    with pytest.raises(ValueError):
        wilson_interval(-1, 10)  # negative successes
    with pytest.raises(ValueError):
        wilson_interval(1, -10)  # negative trials


@SETTINGS
@given(
    st.floats(min_value=0.0, max_value=100.0),
    st.floats(min_value=0.0, max_value=1.0),
    st.floats(min_value=0.0, max_value=1.0),
)
def test_sensitivity_band_clipped_and_ordered(accuracy, rate, extra):
    # The caller passes wilson_hi, the Wilson upper bound on rate, so
    # wilson_hi >= rate always holds at real call sites.
    wilson_hi = rate + (1.0 - rate) * extra
    band = sensitivity_band(accuracy, rate, wilson_hi)
    for key in ("central", "conservative"):
        lo, hi = band[key]
        assert 0.0 <= lo <= hi <= 100.0
    assert band["conservative"][0] <= band["central"][0]
    assert band["conservative"][1] >= band["central"][1]
    assert band["published"] == accuracy


def test_scoring_and_rates_determinism():
    records = load_records(family="nl4opt", split="dev")
    preds = {r.uid: r.audited_optimum for r in records}
    first = score_predictions(preds, records)
    second = score_predictions(preds, records)
    assert first == second
    assert first.shipped_scored == first.n_predictions == len(preds)
    assert 0 <= first.shipped_correct <= first.shipped_scored
    assert error_rates() == error_rates()


def test_load_records_filters_partition_the_release():
    total = len(load_records())
    by_family = sum(len(load_records(family=f)) for f in ("nl4opt", "mamo", "industryor"))
    by_split = sum(len(load_records(split=s)) for s in ("dev", "test"))
    assert by_family == total == by_split == 109
