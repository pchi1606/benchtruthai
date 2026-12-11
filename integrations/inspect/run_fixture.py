"""Run the canned fixture through the Inspect integration's scoring path.

No model and no `inspect_ai` install required: this exercises the same
extraction (`extract_answer`) and per sample scoring core
(`score_record`, wrapping `benchtruthai.matches`) that the Inspect
scorer calls, and cross checks the aggregate against the package's own
report over the whole set (`benchtruthai.score_predictions`); the expected
numbers are computed by the package, not written as constants here beyond the
asserted persona split.

Fixture: the 28 NL4Opt dev records, with canned completions for the
audit paper's two solver personas, one answering the audited optimum
for every instance, one answering the shipped optimum. On this subset
the package's scorer reports 20/28 vs 28/28 (shipped vs audited ground
truth) for the audited persona, the mirror image for the shipped
persona, and 8 verdict flips either way: the effect of the label
corrections on scores, on the publicly checkable dev split. (The
personas are the paper's demonstration of that effect, not a
validation of this scorer; see the bundle README's evidence statement.)

Usage: python run_fixture.py
Exit code 0 iff the integration's aggregates match the package's.
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "src"))

from benchtruthai import load_records, score_predictions  # noqa: E402

from benchtruthai_task import extract_answer, score_record  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
FIXTURE = HERE / "fixture_outputs.jsonl"

# The paper's Table 2 split, restricted to the 28 public NL4Opt dev
# records (asserted in the bundle's own test suite as well).
EXPECTED = {
    "audited": {"shipped_correct": 20, "cleaned_correct": 28, "flips": 8},
    "shipped": {"shipped_correct": 28, "cleaned_correct": 20, "flips": 8},
}


def main() -> int:
    """Run the fixture check and return 0 only when aggregates match."""
    records = load_records(family="nl4opt", split="dev")
    by_uid = {r.uid: r for r in records}

    canned: dict[str, dict[str, str]] = {}
    for line in FIXTURE.read_text(encoding="utf-8").splitlines():
        if line.strip():
            entry = json.loads(line)
            canned.setdefault(entry["persona"], {})[entry["uid"]] = entry["output"]

    ok = True
    for persona in ("audited", "shipped"):
        outputs = canned[persona]
        assert set(outputs) == set(by_uid), f"{persona} fixture does not cover the subset"

        predictions = {uid: extract_answer(text) for uid, text in outputs.items()}
        report = score_predictions(predictions, records)

        core = [score_record(by_uid[uid], outputs[uid]) for uid in sorted(outputs)]
        core_shipped = sum(c["shipped_correct"] for c in core)
        core_audited = sum(1 for c in core if c["audited_correct"])
        core_flips = sum(c["flip"] for c in core)
        core_agrees = (
            core_shipped == report.shipped_correct
            and core_audited == report.cleaned_correct
            and core_flips == len(report.flips)
        )

        exp = EXPECTED[persona]
        expected_ok = (
            report.shipped_correct == exp["shipped_correct"]
            and report.cleaned_correct == exp["cleaned_correct"]
            and len(report.flips) == exp["flips"]
        )

        print(f"--- persona: {persona} ---")
        print(report.summary())
        print(
            f"integration core aggregate: shipped {core_shipped}, "
            f"audited {core_audited}, flips {core_flips} "
            f"({'agrees with package' if core_agrees else 'DISAGREES WITH PACKAGE'})"
        )
        print("expected persona split:", "OK" if expected_ok else "MISMATCH")
        ok = ok and core_agrees and expected_ok

    print("FIXTURE:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
