import json

import pytest

from benchtruthai import (
    error_rates,
    load_records,
    matches,
    score_predictions,
    sensitivity_band,
    wilson_interval,
)
from benchtruthai.cli import main
from benchtruthai.verify import run_checks


def test_release_loads_with_stable_unique_ids():
    recs = load_records()
    assert len(recs) == 109
    uids = [r.uid for r in recs]
    assert len(set(uids)) == 109  # stable IDs, unique to each item


def test_split_hygiene():
    dev = load_records(split="dev")
    test = load_records(split="test")
    assert len(dev) == 77 and len(test) == 32
    assert all(r.audited_optimum is not None for r in dev)
    assert all(r.audited_optimum is None for r in test)  # withheld, committed by hash
    assert all(r.optimum_commitment_sha256 for r in test)


def test_verify_headline_numbers():
    _passes, failures = run_checks()
    assert failures == []


def test_match_rule_is_the_papers():
    # |a - b| <= max(1e-3, 1e-4 * |b|)
    assert matches(100.0, 100.005)
    assert matches(100.0, 100.009)  # within 1e-4 * 100 = 0.01
    assert not matches(100.0, 100.02)
    assert matches(0.5, 0.5005)  # absolute floor 1e-3 governs small values
    assert not matches(0.5, 0.502)
    assert not matches(None, 100.0)
    assert not matches(100.0, None)
    # Nonfinite predictions never match and never raise.
    assert not matches(float("nan"), 100.0)
    assert not matches(float("inf"), 100.0)
    assert not matches(float("-inf"), 100.0)


def test_personas_on_public_dev_split():
    # Paper Table 2 restricted to the 28 NL4Opt dev records whose audited
    # optima are public: 8 verdicts flip with the ground truth.
    records = load_records(family="nl4opt", split="dev")
    assert len(records) == 28
    a = score_predictions({r.uid: r.audited_optimum for r in records}, records)
    b = score_predictions({r.uid: r.shipped_optimum for r in records}, records)
    assert (a.shipped_correct, a.cleaned_correct) == (20, 28)
    assert (b.shipped_correct, b.cleaned_correct) == (28, 20)
    assert len(a.flips) == 8


def test_error_rates_match_the_paper():
    rates = error_rates()
    assert rates["nl4opt"]["errors"] == 11 and rates["nl4opt"]["n"] == 40
    assert rates["mamo"]["errors"] == 16 and rates["mamo"]["n"] == 35
    assert rates["mamo-easy"]["errors"] == 1 and rates["mamo-easy"]["n"] == 20
    assert rates["industryor"]["errors"] == 8 and rates["industryor"]["n"] == 34
    assert rates["all"]["errors"] == 35 and rates["all"]["n"] == 109


def test_bands_reproduce_paper_table3():
    rates = error_rates()
    nl = rates["nl4opt"]
    band = sensitivity_band(92.6, nl["rate"], nl["wilson_hi"])  # Autoformulator
    assert band["central"] == pytest.approx((65.1, 100.0), abs=0.05)
    assert band["conservative"] == pytest.approx((49.8, 100.0), abs=0.05)
    easy = rates["mamo-easy"]
    band = sensitivity_band(88.19, easy["rate"], easy["wilson_hi"])  # GPT-4-turbo, MAMO-Easy
    assert band["central"] == pytest.approx((83.2, 93.2), abs=0.05)
    assert band["conservative"] == pytest.approx((64.6, 100.0), abs=0.05)


def test_wilson_interval():
    lo, hi = wilson_interval(11, 40)
    assert lo == pytest.approx(0.161, abs=1e-3)
    assert hi == pytest.approx(0.428, abs=1e-3)


def test_unknown_uid_rejected():
    with pytest.raises(KeyError):
        score_predictions({"nl4opt-nope": 1.0})


def test_cli_smoke(capsys):
    assert main(["info"]) == 0
    assert main(["verify"]) == 0
    assert main(["personas"]) == 0
    out = capsys.readouterr().out
    assert "All checks passed." in out


def test_cli_info_reports_release_counts(capsys):
    # `benchtruthai info` prints the release's error counts per family.
    assert main(["info"]) == 0
    out = capsys.readouterr().out
    assert "11/ 40 material errors" in out  # nl4opt
    assert "16/ 35 material errors" in out  # mamo
    assert "8/ 34 material errors" in out  # industryor
    assert "35/109 material errors" in out  # all


def test_cli_score_roundtrip(tmp_path, capsys):
    records = load_records(family="nl4opt", split="dev")
    path = tmp_path / "preds.jsonl"
    with open(path, "w") as fh:
        for r in records:
            fh.write(json.dumps({"uid": r.uid, "predicted_optimum": r.audited_optimum}) + "\n")
    assert main(["score", str(path)]) == 0
    out = capsys.readouterr().out
    assert "20/28" in out and "28/28" in out  # shipped vs audited for the faithful persona
