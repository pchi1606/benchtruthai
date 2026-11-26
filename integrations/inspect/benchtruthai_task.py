"""Inspect (inspect_ai) tasks for benchtruthai: PREPARED, not submitted.

An Inspect AI (UK AISI) integration for the benchtruthai dataset
as corrected by the audit: each sample presents one instance's problem text, the model
answers with an optimal objective value, and scoring reports accuracy
against BOTH ground truths the audit distinguishes, the benchmark's
shipped optimum and the optimum audited with a solver, plus the number of
verdict flips between them.

Unlike the lm-evaluation-harness tasks in the sibling directory (which
implement the match rule inline again because harness tasks cannot depend
on this package), this module imports `benchtruthai` and uses
`benchtruthai.matches` for the match rule for each sample (via
`score_record`). `benchtruthai.score_predictions` is not imported or
called in this module; it is named only as available downstream for
aggregating a run's log. The match rule is the audit paper's:

    |predicted - optimum| <= max(1e-3, 1e-4 * |optimum|)

Scored runs use the release's dev split by default: it is the only
split whose audited optima are public. Audited optima on the test split are
withheld under sha256 commitments, so on the test split only the
shipped ground truth can be scored (pass ``split="test"`` to the task
to get scoring against the shipped truth only).

This file is a prepared contribution kept in this repository. Nothing
here has been submitted to Inspect Evals or anywhere else; see
README.md in this directory.

Requires: the `benchtruthai` package (this repository) and, for the
Inspect task definitions, `inspect_ai`. The pure helpers in this
module (prompt building, answer extraction, the scoring of each sample
core, and the sample specs) import and run without `inspect_ai`
installed; only the `@task` definitions need it.
"""

from __future__ import annotations

import re

from benchtruthai import Record, load_records, matches

# ---------------------------------------------------------------------------
# Pure helpers (no inspect_ai dependency)
# ---------------------------------------------------------------------------

PROMPT_PREFIX = (
    "Solve the following optimization problem. Give the optimal "
    "objective value as the final line in the form "
    "'Final answer: <value>'.\n\n"
)

_NUMBER = re.compile(r"[-+]?\d[\d,]*\.?\d*(?:[eE][-+]?\d+)?")


def build_prompt(problem_text: str) -> str:
    """The task prompt for one instance (same wording as the lm-eval tasks)."""
    return PROMPT_PREFIX + problem_text


def extract_answer(text: str | None) -> float | None:
    """Last number in the model's generation, or None.

    The prompt instructs the model to end with 'Final answer: <value>';
    taking the last number in the output is the standard brittle but
    transparent extraction for tasks scored on an objective value (same semantics as
    the lm-evaluation-harness integration's extractor; agreement is
    covered by the benchtruthai test suite).
    """
    if not text:
        return None
    nums = _NUMBER.findall(text.replace(",", ""))
    if not nums:
        return None
    try:
        return float(nums[-1])
    except ValueError:
        return None


def score_record(record: Record, completion: str | None) -> dict:
    """Scoring core for each sample, wrapping `benchtruthai.matches`.

    Returns the extracted prediction, the two verdicts (``audited`` is
    None where the audited optimum is withheld, i.e. the test split),
    and whether the two verdicts differ (a flip).
    """
    predicted = extract_answer(completion)
    shipped_ok = matches(predicted, record.shipped_optimum)
    audited_ok = (
        matches(predicted, record.audited_optimum)
        if record.audited_optimum is not None
        else None
    )
    return {
        "uid": record.uid,
        "predicted": predicted,
        "shipped_correct": shipped_ok,
        "audited_correct": audited_ok,
        "flip": audited_ok is not None and shipped_ok != audited_ok,
    }


def sample_specs(
    family: str | None = None, split: str = "dev"
) -> list[dict]:
    """Sample specs for the task, as plain dicts (no framework needed).

    Each spec carries the prompt as `input`, the audited optimum as the
    `target` string on the dev split (the shipped optimum on the test
    split, where the audited optimum is withheld), and both optima in
    `metadata` so the scorer can score against both ground truths.
    """
    specs = []
    for rec in load_records(family=family, split=split):
        target_value = (
            rec.audited_optimum if rec.audited_optimum is not None else rec.shipped_optimum
        )
        specs.append(
            {
                "id": rec.uid,
                "input": build_prompt(rec.problem_text),
                "target": "" if target_value is None else repr(target_value),
                "metadata": {
                    "uid": rec.uid,
                    "family": rec.family,
                    "split": rec.split,
                    "shipped_optimum": rec.shipped_optimum,
                    "audited_optimum": rec.audited_optimum,
                },
            }
        )
    return specs


# ---------------------------------------------------------------------------
# Inspect wiring (defined only when inspect_ai is installed)
# ---------------------------------------------------------------------------

try:
    from inspect_ai import Task, task
    from inspect_ai.dataset import MemoryDataset, Sample
    from inspect_ai.scorer import Metric, Score, metric, scorer
    from inspect_ai.solver import generate

    INSPECT_AVAILABLE = True
except ImportError:  # pragma: no cover - exercised only without inspect_ai
    INSPECT_AVAILABLE = False


if INSPECT_AVAILABLE:
    _RECORDS_BY_UID = {r.uid: r for r in load_records()}

    def _key_mean(scores: list, key: str) -> float:
        """Mean of score.value[key] over scores whose value is a dict carrying key."""
        vals = [
            s.value[key]
            for s in scores
            if isinstance(s.value, dict) and key in s.value
        ]
        return sum(vals) / len(vals) if vals else 0.0

    @metric
    def audited_accuracy() -> Metric:
        """Mean correctness against the audited truth over samples that have one (dev)."""

        def compute(scores: list) -> float:
            """Aggregate the score dicts of the samples (see _key_mean)."""
            return _key_mean(scores, "audited")

        return compute

    @metric
    def shipped_accuracy() -> Metric:
        """Mean correctness against the shipped truth over all scored samples."""

        def compute(scores: list) -> float:
            """Aggregate the score dicts of the samples (see _key_mean)."""
            return _key_mean(scores, "shipped")

        return compute

    @metric
    def flip_count() -> Metric:
        """Number of samples whose verdict differs between the two truths."""

        def compute(scores: list) -> int:
            """Count samples whose two verdicts differ (see score_record)."""
            return sum(
                1
                for s in scores
                if isinstance(s.value, dict)
                and "audited" in s.value
                and s.value["audited"] != s.value["shipped"]
            )

        return compute

    @scorer(metrics=[audited_accuracy(), shipped_accuracy(), flip_count()])
    def benchtruthai_scorer():
        """Score a completion against both ground truths via the package.

        The verdicts for each sample come from `score_record`, which wraps
        `benchtruthai.matches`; the score value is the dict
        {"audited": 0/1, "shipped": 0/1} (the "audited" entry is
        omitted on the test split, where the audited optimum is
        withheld), and the extracted prediction + uid ride in the
        score metadata so a run's log can be aggregated again with
        `benchtruthai.score_predictions`.
        """

        async def score(state, target):
            """Score one sample's completion against both ground truths."""
            uid = state.metadata["uid"]
            record = _RECORDS_BY_UID[uid]
            result = score_record(record, state.output.completion)
            value = {"shipped": 1.0 if result["shipped_correct"] else 0.0}
            if result["audited_correct"] is not None:
                value["audited"] = 1.0 if result["audited_correct"] else 0.0
            return Score(
                value=value,
                answer=(
                    "" if result["predicted"] is None else repr(result["predicted"])
                ),
                explanation=(
                    f"predicted={result['predicted']!r} "
                    f"shipped_optimum={record.shipped_optimum!r} "
                    f"audited_optimum={record.audited_optimum!r} "
                    f"flip={result['flip']}"
                ),
                metadata={"uid": uid, "predicted": result["predicted"]},
            )

        return score

    def _build_task(family: str | None, split: str, name: str) -> Task:
        """Assemble the Inspect Task from sample_specs for one family/split."""
        samples = [
            Sample(
                input=spec["input"],
                target=spec["target"],
                id=spec["id"],
                metadata=spec["metadata"],
            )
            for spec in sample_specs(family=family, split=split)
        ]
        return Task(
            name=name,
            dataset=MemoryDataset(samples),
            solver=generate(),
            scorer=benchtruthai_scorer(),
        )

    @task
    def benchtruthai(family: str | None = None, split: str = "dev") -> Task:
        """All released families (or one, via `family`), dev split by default."""
        return _build_task(family, split, "benchtruthai")

    @task
    def benchtruthai_nl4opt(split: str = "dev") -> Task:
        """Task restricted to the NL4Opt family."""
        return _build_task("nl4opt", split, "benchtruthai_nl4opt")

    @task
    def benchtruthai_mamo(split: str = "dev") -> Task:
        """Task restricted to the MAMO family."""
        return _build_task("mamo", split, "benchtruthai_mamo")

    @task
    def benchtruthai_industryor(split: str = "dev") -> Task:
        """Task restricted to the IndustryOR family."""
        return _build_task("industryor", split, "benchtruthai_industryor")
