"""Scoring predictions against shipped vs audited ground truth.

Match rule (the audit paper's, fixed before auditing): a predicted
objective value matches a ground truth optimum when

    |predicted - optimum| <= max(1e-3, 1e-4 * |optimum|)

Scoring against the audited ("cleaned") ground truth is possible only
where audited optima are public: the 77 records on the dev split. Audited optima on the
test split are withheld under sha256 commitments, so cleaned scores
are reported on the dev split and shipped scores on whichever
records carry predictions.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .data import Record, load_records

ABS_TOL = 1e-3
REL_TOL = 1e-4

# Records whose flips are never counted as model errors in tallies.
# industryor-15 is scored against 168, with 134 also text consistent
# under the IndustryOR team reading, so a flip there states the
# scoring limitation and not a model error.
EXCLUDED_FROM_MODEL_ERROR_TALLY = ("industryor-15",)


def matches(predicted: float | None, optimum: float | None) -> bool:
    """Paper match rule. A missing prediction never matches a finite optimum."""
    if predicted is None or optimum is None:
        return False
    return abs(predicted - optimum) <= max(ABS_TOL, REL_TOL * abs(optimum))


@dataclass
class ScoreReport:
    """Counts and verdict flips from scoring one prediction set.

    The two accuracies are properties so that an empty denominator
    reports None (rendered "n/a") instead of dividing by zero.
    """

    n_predictions: int
    shipped_scored: int
    shipped_correct: int
    cleaned_scored: int  # records with a public audited optimum
    cleaned_correct: int
    flips: list[str] = field(default_factory=list)  # uids whose verdict changes
    excluded_flips: list[str] = field(default_factory=list)  # flips kept out of tallies

    @property
    def shipped_accuracy(self) -> float | None:
        """Correct / scored against the shipped ground truth (None if none)."""
        if not self.shipped_scored:
            return None
        return self.shipped_correct / self.shipped_scored

    @property
    def cleaned_accuracy(self) -> float | None:
        """Correct / scored against the audited ground truth (None if none)."""
        if not self.cleaned_scored:
            return None
        return self.cleaned_correct / self.cleaned_scored

    def summary(self) -> str:
        """A human readable summary over several lines (the CLI's score output)."""

        def pct(x: float | None) -> str:
            """Format an accuracy as a percentage, or "n/a" when undefined."""
            return "n/a" if x is None else f"{100 * x:.1f}%"

        lines = [
            f"predictions scored: {self.n_predictions}",
            f"against shipped ground truth: {self.shipped_correct}/{self.shipped_scored} "
            f"= {pct(self.shipped_accuracy)}",
            f"against audited ground truth (dev split, optima public): "
            f"{self.cleaned_correct}/{self.cleaned_scored} = {pct(self.cleaned_accuracy)}",
        ]
        if self.flips:
            lines.append(
                f"verdict flips between the two ground truths: {len(self.flips)} "
                f"({', '.join(self.flips)})"
            )
        if self.excluded_flips:
            lines.append(
                "excluded from the model error tally: "
                f"{', '.join(self.excluded_flips)} (scored against 168, "
                "with 134 also text consistent; not counted as a model error)"
            )
        return "\n".join(lines)


def score_predictions(
    predictions: dict[str, float | None],
    records: list[Record] | None = None,
) -> ScoreReport:
    """Score {uid: predicted optimum} against both ground truths.

    Uids not present in the release raise KeyError; silently ignoring a
    misspelled uid would inflate or deflate the score without a trace.
    """
    if records is None:
        records = load_records()
    by_uid = {r.uid: r for r in records}
    unknown = sorted(set(predictions) - set(by_uid))
    if unknown:
        raise KeyError(f"uids not in the release: {unknown}")

    shipped_scored = shipped_correct = 0
    cleaned_scored = cleaned_correct = 0
    flips: list[str] = []
    excluded_flips: list[str] = []
    for uid, pred in predictions.items():
        rec = by_uid[uid]
        # Every prediction is scored against the shipped optimum; the
        # audited optimum is scored only where it is public (dev split).
        s_ok = matches(pred, rec.shipped_optimum)
        shipped_scored += 1
        shipped_correct += int(s_ok)
        if rec.audited_optimum is not None:
            c_ok = matches(pred, rec.audited_optimum)
            cleaned_scored += 1
            cleaned_correct += int(c_ok)
            if s_ok != c_ok:
                # The two ground truths disagree on this verdict.
                if uid in EXCLUDED_FROM_MODEL_ERROR_TALLY:
                    excluded_flips.append(uid)
                else:
                    flips.append(uid)
    return ScoreReport(
        n_predictions=len(predictions),
        shipped_scored=shipped_scored,
        shipped_correct=shipped_correct,
        cleaned_scored=cleaned_scored,
        cleaned_correct=cleaned_correct,
        flips=sorted(flips),
        excluded_flips=sorted(excluded_flips),
    )
