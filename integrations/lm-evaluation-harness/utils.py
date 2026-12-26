"""Utilities for the benchtruthai lm-evaluation-harness tasks (PREPARED, not submitted).

Referenced from the task YAMLs via lm-eval's `!function` loader when this
directory is placed inside the harness task tree. The match rule is the
audit paper's, implemented inline so the harness task has no dependency
on the benchtruthai package:

    |predicted - optimum| <= max(1e-3, 1e-4 * |optimum|)

(agreement with benchtruthai.scoring.matches on six value pairs is
covered by test_utils_match_rule_agrees_with_package in the benchtruthai
test suite).
"""

from __future__ import annotations

import re

ABS_TOL = 1e-3
REL_TOL = 1e-4

_NUMBER = re.compile(r"[-+]?(?:\d[\d,]*\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def _matches(predicted, optimum) -> bool:
    """The paper match rule, implemented inline (see module docstring)."""
    if predicted is None or optimum is None:
        return False
    return abs(predicted - optimum) <= max(ABS_TOL, REL_TOL * abs(optimum))


def extract_answer(text: str | None) -> float | None:
    """Last number in the model's generation, or None.

    The tasks instruct the model to end with 'Final answer: <value>';
    taking the last number in the output is the standard brittle but
    transparent extraction for objective value tasks.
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


def doc_to_text(doc) -> str:
    """Render one dataset row as the task prompt (lm-eval hook)."""
    return (
        "Solve the following optimization problem. Give the optimal "
        "objective value as the final line in the form "
        "'Final answer: <value>'.\n\n" + doc["problem_text"]
    )


def doc_to_target(doc) -> str:
    """The target string: the audited optimum (lm-eval hook)."""
    return str(doc["audited_optimum"])


def process_results(doc, results):
    """Score the first result against both ground truths (lm-eval hook)."""
    predicted = extract_answer(results[0]) if results else None
    return {
        "optimum_match_audited": 1.0 if _matches(predicted, doc["audited_optimum"]) else 0.0,
        "optimum_match_shipped": 1.0 if _matches(predicted, doc["shipped_optimum"]) else 0.0,
    }
