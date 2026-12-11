"""Reverify the cleaned release's headline numbers from the shipped data.

This is the reproduction package verifier, ported to run against
the bundled release. It checks the numbers of the released 109
instance dataset on the current record basis, after the Dec 2026
team replies. The paper basis counts are separate and are not
checked here. The 18 ComplexOR instances are only in the extension
audit and are not released.
"""

from __future__ import annotations

from collections import Counter

from .bands import wilson_interval
from .data import load_records

EXPECTED = {
    "total": 109,
    "material_errors": 18,
    "families": {  # family: (errors, n, rate, wilson_lo, wilson_hi)
        "nl4opt": (11, 40, 0.275, 0.161, 0.428),
        "mamo": (1, 35, 0.029, 0.005, 0.145),
        "industryor": (6, 34, 0.176, 0.083, 0.335),
    },
    "error_classes": {"WRONG_GT": 17, "INPUT_TEXT_CONTRADICTION": 1},
    "root_causes": {
        "undocumented_integrality": 10,
        "unclassified_wrong_gt": 7,
        "float_truncation": 1,
    },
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
    mat = [r for r in recs if r.verdict == "material_error"]
    check("material errors", len(mat), EXPECTED["material_errors"])
    check_close("overall error rate", len(mat) / len(recs), 18 / 109)
    lo, hi = wilson_interval(18, 109)
    check_close("overall Wilson CI lower", lo, 0.107)
    check_close("overall Wilson CI upper", hi, 0.246)

    fam_tot = Counter(r.family for r in recs)
    fam_err = Counter(r.family for r in mat)
    for fam, (k, n, rate, lo_e, hi_e) in EXPECTED["families"].items():
        check(f"{fam} total", fam_tot[fam], n)
        check(f"{fam} material errors", fam_err[fam], k)
        check_close(f"{fam} error rate", fam_err[fam] / fam_tot[fam], rate)
        lo, hi = wilson_interval(k, n)
        check_close(f"{fam} Wilson CI lower", lo, lo_e)
        check_close(f"{fam} Wilson CI upper", hi, hi_e)

    ec = Counter(r.error_class for r in mat)
    for cls, want in EXPECTED["error_classes"].items():
        check(f"error class {cls}", ec[cls], want)
    rc = Counter(r.root_cause_category for r in mat)
    for cause, want in EXPECTED["root_causes"].items():
        check(f"root cause {cause}", rc[cause], want)

    # Withholding contract, as verified by the checks below: audited
    # optima are public on the dev split (77 records) and absent on
    # the test split (0 records). The published sha256 commitments
    # are present in the release data; this check does not itself
    # verify them.
    sp = Counter(r.split for r in recs)
    check("dev split", sp["dev"], EXPECTED["dev"])
    check("test split", sp["test"], EXPECTED["test"])
    check(
        "dev optima public",
        sum(1 for r in recs if r.split == "dev" and r.audited_optimum is not None),
        77,
    )
    check(
        "test optima withheld",
        sum(1 for r in recs if r.split == "test" and r.audited_optimum is not None),
        0,
    )
    check(
        "canary present on all records",
        sum(1 for r in recs if "SHOULD NEVER APPEAR IN TRAINING CORPORA" in r.canary),
        109,
    )
    return passes, failures
