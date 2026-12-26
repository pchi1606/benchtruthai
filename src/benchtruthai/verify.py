"""Reverify the cleaned release headline numbers from the shipped data.

Ported from the reproduction package verifier
(github.com/pchi1606/benchmark-ground-truth-audit) to run against
the bundled release. It checks the released 109 instance dataset,
the subset of the paper audit of 127 instances that ships here;
the 18 ComplexOR instances are in the extension audit only and
are not released. Composite means 5 core confirmed errors plus
1 disputed reading plus 7 silent integrality cases, where the
text does not say whether the variables must be whole numbers;
those cases are unresolved and are not confirmed errors.
Dec 25, 2026 reclassification (dataset v1.0.5): six NL4Opt
records moved core to silent, industryor-11 held up to
specification gap; composite 13 and strict-text 35
(13 + 21 specification gaps + 1 withdrawn).
"""

from __future__ import annotations

from collections import Counter

from .bands import wilson_interval
from .data import load_records

EXPECTED = {
    "total": 109,
    "composite_flags": 13,  # 5 core + 1 disputed + 7 silent integrality cases (whole numbers unstated)
    "confirmed_errors": 5,
    "strict_text_sensitivity": 35,  # 13 composite + 21 specification gaps + 1 withdrawn
    # (composite, total, composite rate, CI lo, CI hi, confirmed errors)
    "families": {
        "nl4opt": (11, 40, 0.275, 0.161, 0.428, 4),
        "mamo": (1, 35, 0.0286, 0.005, 0.145, 1),
        "industryor": (1, 34, 0.0294, 0.005, 0.149, 0),
    },
    "error_classes": {"WRONG_GT": 4, "INPUT_TEXT_CONTRADICTION": 1},
    "root_causes": {
        "undocumented_integrality": 10,
        "conflicting_inputs": 1,
        "float_truncation": 1,
        "fixed_charge_reading": 1,
    },
    "verdicts": {"material_error": 5, "adjudication_dependent": 8,
                 "specification_gap": 21, "withdrawn": 1, "clean": 74},
    "dev": 77,
    "test": 32,
}

TOL = 1e-3


def run_checks() -> tuple[list[str], list[str]]:
    """Return (pass lines, failure lines)."""
    passes: list[str] = []
    failures: list[str] = []

    def check(name: str, got, want) -> None:
        """Record a check for exact equality."""
        if got == want:
            passes.append(f"PASS {name}: {got}")
        else:
            failures.append(f"FAIL {name}: got {got}, want {want}")

    def check_close(name: str, got: float, want: float) -> None:
        """Record a float check within TOL."""
        if abs(got - want) <= TOL:
            passes.append(f"PASS {name}: {got:.4f}")
        else:
            failures.append(f"FAIL {name}: got {got:.4f}, want {want:.4f}")

    recs = load_records()
    check("total records", len(recs), EXPECTED["total"])
    composite = [r for r in recs if r.verdict in ("material_error", "adjudication_dependent")]
    check("composite flags", len(composite), EXPECTED["composite_flags"])
    check("confirmed errors", sum(1 for r in recs if r.verdict == "material_error"), EXPECTED["confirmed_errors"])
    strict = len(composite) + sum(
        1 for r in recs if r.verdict in ("specification_gap", "withdrawn")
    )
    check("strict-text sensitivity", strict, EXPECTED["strict_text_sensitivity"])
    for verdict, want in EXPECTED["verdicts"].items():
        check(f"verdict {verdict}", sum(1 for r in recs if r.verdict == verdict), want)
    check_close("overall composite rate", len(composite) / len(recs), EXPECTED["composite_flags"] / EXPECTED["total"])
    lo, hi = wilson_interval(len(composite), len(recs))
    check_close("overall Wilson CI lower", lo, 0.071)
    check_close("overall Wilson CI upper", hi, 0.193)

    fam_tot = Counter(r.family for r in recs)
    fam_err = Counter(r.family for r in composite)
    fam_confirmed = Counter(
        r.family for r in recs if r.verdict == "material_error"
    )
    for fam, (k, n, rate, lo_e, hi_e, confirmed) in EXPECTED["families"].items():
        check(f"{fam} total", fam_tot[fam], n)
        check(f"{fam} composite flags", fam_err[fam], k)
        check(f"{fam} confirmed errors", fam_confirmed[fam], confirmed)
        check_close(f"{fam} composite rate", fam_err[fam] / fam_tot[fam], rate)
        lo, hi = wilson_interval(fam_err[fam], fam_tot[fam])
        check_close(f"{fam} Wilson CI lower", lo, lo_e)
        check_close(f"{fam} Wilson CI upper", hi, hi_e)

    ec = Counter(r.error_class for r in recs if r.verdict == "material_error")
    for cls, want in EXPECTED["error_classes"].items():
        check(f"error class {cls}", ec[cls], want)
    rc = Counter(r.root_cause_category for r in composite)
    for cause, want in EXPECTED["root_causes"].items():
        check(f"root cause {cause}", rc[cause], want)

    # Withholding contract, as verified by the checks below: audited
    # optima are public on the dev split (EXPECTED dev records) and absent on
    # the test split (0 records). The published sha256 commitments
    # are present in the release data; this check does not itself
    # verify them.
    sp = Counter(r.split for r in recs)
    check("dev split", sp["dev"], EXPECTED["dev"])
    check("test split", sp["test"], EXPECTED["test"])
    check(
        "dev optima public",
        sum(1 for r in recs if r.split == "dev" and r.audited_optimum is not None),
        EXPECTED["dev"],
    )
    check(
        "test optima withheld",
        sum(1 for r in recs if r.split == "test" and r.audited_optimum is not None),
        0,
    )
    check(
        "canary present on all records",
        sum(1 for r in recs if "SHOULD NEVER APPEAR IN TRAINING CORPORA" in r.canary),
        EXPECTED["total"],
    )
    return passes, failures
