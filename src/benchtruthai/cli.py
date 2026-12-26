"""benchtruthai command line.

Subcommands:
  info      dataset summary (counts, composite flag rates)
  verify    recheck the release's headline numbers from the shipped data
  score     score a predictions file (JSONL: one {"uid", "predicted_optimum"}
            object per line) against shipped vs audited ground truth
  personas  the paper's solver persona demonstration, on the public dev split
  bands     analytic sensitivity bands for published accuracies (paper Section 5.3),
            a bounds analysis, not corrected scores;
            CSV input with method,benchmark,published_accuracy columns
"""

from __future__ import annotations

import argparse
import csv
import json
import sys

from . import __version__
from .bands import error_rates, sensitivity_band
from .data import DATASET_VERSION, load_records
from .scoring import score_predictions
from .verify import run_checks

# Rows of published accuracies name a benchmark slice; map it to a release group.
BENCHMARK_GROUPS = {
    "NL4Opt": "nl4opt",
    "MAMO": "mamo",
    "MAMO-Easy": "mamo-easy",
    "MAMO-Complex": "mamo-complex",
    "IndustryOR": "industryor",
}


def _fmt_band(band: tuple[float, float]) -> str:
    """Render a (lo, hi) band as "[lo, hi]" at one decimal."""
    return f"[{band[0]:.1f}, {band[1]:.1f}]"


def cmd_info(_args) -> int:
    """Print the dataset summary (counts and composite flag rates)."""
    rates = error_rates()
    print(f"benchtruthai {__version__}: cleaned release v{DATASET_VERSION} (109 instances)")
    print("December 2026 correction and Dec 25 reclassification:")
    print("composite 13/109 (5 core confirmed errors, 1 disputed")
    print("industryor-23, 7 silent integrality cases where the text")
    print("does not say whether the variables must be whole numbers);")
    print("21 specification gaps and 1 withdrawn outside the composite;")
    print("strict-text sensitivity 35 (13 composite + 21 specification")
    print("gaps + 1 withdrawn). IndustryOR:")
    print("0 confirmed errors, 1 disputed, 6 specification gaps, 1 withdrawn,")
    print("26 held up of 34. This package ships the 109-instance release")
    print("(ComplexOR extension instances are not redistributed).")
    print()
    for key in ("nl4opt", "mamo", "mamo-easy", "mamo-complex", "industryor", "all"):
        r = rates[key]
        print(
            f"{key:14s} {r['errors']:3d}/{r['n']:3d} composite flags "
            f"({100 * r['rate']:.1f}%, Wilson 95% CI "
            f"{100 * r['wilson_lo']:.1f}-{100 * r['wilson_hi']:.1f}%)"
        )
    return 0


def cmd_verify(_args) -> int:
    """Recheck the release's headline numbers; exit 1 on any failure."""
    passes, failures = run_checks()
    for line in passes + failures:
        print(line)
    if failures:
        print(f"\n{len(failures)} check(s) FAILED")
        return 1
    print("\nAll checks passed.")
    return 0


def _read_predictions(path: str) -> dict[str, float | None]:
    """Read a predictions JSONL file into {uid: predicted optimum}.

    A record without a 'uid' is a hard error (SystemExit naming the
    line); a missing 'predicted_optimum' reads as None (no prediction).
    """
    preds: dict[str, float | None] = {}
    with open(path, encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            if "uid" not in row:
                raise SystemExit(f"{path}:{lineno}: record has no 'uid'")
            preds[row["uid"]] = row.get("predicted_optimum")
    return preds


def cmd_score(args) -> int:
    """Score a predictions file against both ground truths."""
    records = load_records(family=args.family, split=args.split)
    preds = _read_predictions(args.predictions)
    try:
        report = score_predictions(preds, records)
    except KeyError as exc:
        raise SystemExit(str(exc))
    print(report.summary())
    return 0


def cmd_personas(_args) -> int:
    """Paper Table 2 demonstration, restricted to publicly checkable records.

    The paper scores the two personas on all 40 NL4Opt instances; 12 of
    those optima are withheld, so the full table cannot be recomputed
    from public data. Here both personas are scored on the 28 NL4Opt dev
    records whose audited optima are public. Every number printed for
    those 28 records is checkable against the shipped release. The
    Paper Table 2 line printed below is different in kind: its figures
    are computed over all 40 NL4Opt instances, are cited from the
    paper, and cannot be recomputed from the shipped release, because
    the 12 test optima are withheld.
    """
    records = load_records(family="nl4opt", split="dev")
    persona_a = {r.uid: r.audited_optimum for r in records}  # audit reading
    persona_b = {r.uid: r.shipped_optimum for r in records}  # reproduces shipped GT
    ra = score_predictions(persona_a, records)
    rb = score_predictions(persona_b, records)
    n = len(records)
    flips = len(ra.flips)
    print(f"Solver personas on the {n} NL4Opt dev instances (audited optima public):")
    print(
        f"  A (answers the audited optimum; silent integrality rows "
        f"are audit readings the text does not settle): "
        f"shipped GT {ra.shipped_correct}/{n} = {100 * ra.shipped_accuracy:.1f}%, "
        f"audited GT {ra.cleaned_correct}/{n} = {100 * ra.cleaned_accuracy:.1f}%"
    )
    print(
        f"  B (answers the shipped optimum):                "
        f"shipped GT {rb.shipped_correct}/{n} = {100 * rb.shipped_accuracy:.1f}%, "
        f"audited GT {rb.cleaned_correct}/{n} = {100 * rb.cleaned_accuracy:.1f}%"
    )
    print(
        f"  {flips} of {n} verdicts flip with the ground truth "
        f"({100 * flips / n:.1f} points on this subset)."
    )
    print(
        "Paper Table 2 (all 40 NL4Opt instances, incl. withheld test optima): "
        "the same two personas score 72.5% vs 100%, a ±27.5-point swing. "
        "Personas are constructed illustrations of the analytic bound, not "
        "measurements of any published method."
    )
    return 0


def cmd_bands(args) -> int:
    """Print sensitivity bands for each row of a CSV of published results."""
    rates = error_rates()
    with open(args.csv, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    print(f"{'method':32s} {'benchmark':12s} {'published':>9s}  {'central band':>15s}  {'conservative':>15s}")
    for row in rows:
        bench = row["benchmark"]
        if bench not in BENCHMARK_GROUPS:
            raise SystemExit(
                f"unknown benchmark {bench!r}; expected one of {sorted(BENCHMARK_GROUPS)}"
            )
        r = rates[BENCHMARK_GROUPS[bench]]
        band = sensitivity_band(float(row["published_accuracy"]), r["rate"], r["wilson_hi"])
        print(
            f"{row['method']:32s} {bench:12s} {band['published']:8.2f}%  "
            f"{_fmt_band(band['central']):>15s}  {_fmt_band(band['conservative']):>15s}"
        )
    print(
        "\nBands per the audit paper Section 5.3: |text-faithful accuracy - published| <= e, "
        "with e the composite flag rate of the benchmark slice, including "
        "disputed and silent rows and not only confirmed errors (central: point "
        "estimate; conservative: Wilson 95% upper bound), clipped to [0, 100]. "
        "Nominal/illustrative, not inferential; they assume the audited composite "
        "flag rate "
        "generalizes to the published evaluation splits, an assumption this "
        "audit does not establish."
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    """Parse arguments and dispatch to the subcommand; return its exit code."""
    parser = argparse.ArgumentParser(
        prog="benchtruthai",
        description="Score optimization modeling predictions against audited ground truth.",
    )
    parser.add_argument("--version", action="version", version=f"benchtruthai {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("info", help="dataset summary").set_defaults(fn=cmd_info)
    sub.add_parser("verify", help="recheck release headline numbers").set_defaults(fn=cmd_verify)

    p_score = sub.add_parser("score", help="score predictions (JSONL: uid, predicted_optimum)")
    p_score.add_argument("predictions")
    p_score.add_argument("--family", choices=["nl4opt", "mamo", "industryor"])
    p_score.add_argument("--split", choices=["dev", "test"])
    p_score.set_defaults(fn=cmd_score)

    sub.add_parser("personas", help="paper persona demonstration (public dev split)").set_defaults(fn=cmd_personas)

    p_bands = sub.add_parser("bands", help="sensitivity bands (bounds analysis, not corrected scores) for published accuracies (CSV)")
    p_bands.add_argument("csv")
    p_bands.set_defaults(fn=cmd_bands)

    args = parser.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
