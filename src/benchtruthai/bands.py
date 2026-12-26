"""Composite flag rates and analytic sensitivity bands.

The bands computed here are a sensitivity (bounds) analysis, not
corrected scores: they bound how far a published accuracy could move
under an audited composite flag rate; no method is scored again.

From the audit paper (Section 5.3): each wrong ground truth can flip at most
one instance's verdict, so for any published accuracy A on a benchmark
whose ground-truth error rate is e,

    |text-faithful accuracy - A| <= e

The central band is A ± e at the point estimate; the conservative band
is A ± e_hi, where e_hi is the upper bound of the Wilson 95% interval
on e. Bands are clipped to [0, 100]. They are nominal/illustrative, not
inferential, exactly as the paper states. Interpreting a band as a
bound on an accuracy measured on a different evaluation set than the
audited slice requires assuming the audited composite flag rate applies to
that set; the audit does not establish that assumption.
"""

from __future__ import annotations

import math

from .data import Record, load_records


def wilson_interval(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson 95% score interval for k successes in n trials.

    Raises ValueError for counts outside 0 <= k <= n (previously a
    count out of range fell through to a math domain error from
    ``math.sqrt``). Endpoints are clamped to [0, 1]: the interval lies
    in that range mathematically, and the unclamped arithmetic can
    return a lower endpoint a few ulps below 0.0 (observed: -2e-17
    for k=0, n=10). Found by the 2026-11-22 release gate property
    tests; no result in range changes beyond that clamping.
    """
    if n < 0 or k < 0 or k > n:
        raise ValueError(f"wilson_interval needs 0 <= k <= n, got k={k}, n={n}")
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    # Wilson score interval in its standard form: the z^2 terms shrink
    # the center toward 1/2, and center and half width are computed on
    # the unnormalized scale, then divided by (1 + z^2 / n).
    denom = 1 + z * z / n
    center = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0.0, (center - half) / denom), min(1.0, (center + half) / denom))


def error_rates(records: list[Record] | None = None) -> dict[str, dict]:
    """Composite flag rates (core plus adjudication-dependent; confirmed errors are material_error only) per family and per slice over the full release.

    Rates are computed over all 109 records in this release (dev + test):
    verdicts are public for every record even though test optima are
    withheld. Keys: 'nl4opt', 'mamo', 'mamo-easy', 'mamo-complex',
    'industryor', 'all'.
    """
    if records is None:
        records = load_records()
    groups: dict[str, list[Record]] = {"all": list(records)}
    for r in records:
        groups.setdefault(r.family, []).append(r)
        if r.slice != r.family:
            groups.setdefault(r.slice, []).append(r)
    out: dict[str, dict] = {}
    for key, recs in sorted(groups.items()):
        k = sum(1 for r in recs if r.verdict in ("material_error", "adjudication_dependent"))  # composite
        n = len(recs)
        lo, hi = wilson_interval(k, n)
        out[key] = {"errors": k, "n": n, "rate": k / n, "wilson_lo": lo, "wilson_hi": hi}
    return out


def sensitivity_band(accuracy_pct: float, rate: float, wilson_hi: float) -> dict:
    """Central and conservative bands (percentage points) for a published accuracy."""

    def clip(lo: float, hi: float) -> tuple[float, float]:
        """Clip a band to the [0, 100] percentage point range."""
        return (max(0.0, lo), min(100.0, hi))

    # Both bands are A +/- 100e in percentage points: the central band
    # uses the point estimate of e; the conservative band uses e_hi,
    # the conservative sensitivity bound as defined in the module
    # docstring (the conservative band is A +/- e_hi; the
    # |A' - A| <= e bound belongs to the point estimate and the
    # central band).
    return {
        "published": accuracy_pct,
        "central": clip(accuracy_pct - 100 * rate, accuracy_pct + 100 * rate),
        "conservative": clip(accuracy_pct - 100 * wilson_hi, accuracy_pct + 100 * wilson_hi),
    }
