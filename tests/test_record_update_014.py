"""Tests for the 0.1.5 correction (dataset v1.0.5), superseding 0.1.4.

Covers the Dec 2026 team reply changes: Diet records and
industryor-15 leave the wrong count, four test commitments were
recomputed, exact note texts, the maintainer response record
inside the package, and the industryor-15 tally exclusion. The
leak check here is pattern only and carries no withheld values.
"""

import hashlib
import json
import re
from dataclasses import replace
from importlib import resources

from benchtruthai import __version__, load_records, score_predictions
from benchtruthai.data import DATASET_VERSION
from benchtruthai.scoring import EXCLUDED_FROM_MODEL_ERROR_TALLY

DIET_DEV_NOTE = (
    "Design settled reading, confirmed by the MAMO team on Dec 8, 2026. "
    "The shipped answer is the intended whole unit optimum; the former "
    "audit value was the continuous relaxation value, kept in the change log."
)
DIET_TEST_NOTE = (
    "Design settled reading, confirmed by the MAMO team on Dec 8, 2026. "
    "The shipped answer stands. See the dated maintainer response record."
)
READING_TEST_NOTE = (
    "Reading note, Dec 2026. The written text does not settle every "
    "modeling reading for this instance, and the flag stands on the audit "
    "reading. The dated maintainer response record lists modeling "
    "conventions the text does not state."
)
RECOMPUTED = {"mamo-complex-2", "mamo-complex-5", "mamo-complex-11", "mamo-complex-14"}


def _by_uid():
    return {r.uid: r for r in load_records()}


def _commitments():
    path = resources.files("benchtruthai.datasets").joinpath(
        "test_commitments_public.json"
    )
    return json.loads(path.read_text(encoding="utf-8"))


def test_versions():
    assert __version__ == "0.1.5"
    assert DATASET_VERSION == "1.0.5"
    assert all(r.version == "1.0.5" for r in load_records())


def test_changed_clean_records_have_notes():
    recs = _by_uid()
    changed = [f"mamo-complex-{i}" for i in range(1, 16)] + ["industryor-15"]
    assert len(changed) == 16
    for uid in changed:
        r = recs[uid]
        assert r.verdict in ("specification_gap", "withdrawn"), uid
        assert r.error_class is None and r.root_cause_category is None, uid
        assert r.root_cause_note and r.root_cause_note.strip(), uid


def test_exact_test_note_texts():
    recs = _by_uid()
    for uid in RECOMPUTED:
        assert recs[uid].root_cause_note.startswith(DIET_TEST_NOTE), uid
    for uid in ("industryor-1", "industryor-23", "industryor-27"):
        assert recs[uid].root_cause_note.startswith(READING_TEST_NOTE), uid
        assert recs[uid].verdict in ("specification_gap", "adjudication_dependent"), uid


def test_diet_dev_notes_and_optima():
    for r in load_records(family="mamo", split="dev"):
        if r.uid.startswith("mamo-complex-"):
            assert r.root_cause_note.startswith(DIET_DEV_NOTE), r.uid
            assert r.audited_optimum == r.shipped_optimum, r.uid


def test_commitments_32_with_four_recomputed():
    comm = _commitments()
    recs = _by_uid()
    test_uids = {r.uid for r in load_records(split="test")}
    assert len(comm) == 32
    assert set(comm) == test_uids
    for uid in RECOMPUTED:
        want = hashlib.sha256(
            f"{uid}:{recs[uid].shipped_optimum:.6f}".encode()
        ).hexdigest()
        assert comm[uid] == want, uid
        assert recs[uid].optimum_commitment_sha256 == want, uid
    for uid in test_uids:
        assert comm[uid] == recs[uid].optimum_commitment_sha256, uid


def test_industryor_15_limitation_and_tally_exclusion():
    rec = _by_uid()["industryor-15"]
    assert rec.audited_optimum == 168.0 and rec.shipped_optimum == 168.0
    for phrase in ("141", "134", "168", "repair required", "stated limitation",
                   "also text consistent"):
        assert phrase in rec.root_cause_note
    assert "industryor-15" in EXCLUDED_FROM_MODEL_ERROR_TALLY
    # A synthetic flip on this record is kept out of the tally.
    synthetic = replace(rec, audited_optimum=134.0)
    report = score_predictions({"industryor-15": 134.0}, [synthetic])
    assert report.flips == []
    assert report.excluded_flips == ["industryor-15"]
    assert "not counted as a model error" in report.summary()
    # The shipped record itself scores cleanly at 168.
    live = score_predictions({"industryor-15": 168.0}, [rec])
    assert live.flips == [] and live.excluded_flips == []


def test_maintainer_record_ships_in_package():
    path = resources.files("benchtruthai.datasets").joinpath(
        "MAINTAINER-RESPONSE-RECORD.md"
    )
    text = " ".join(path.read_text(encoding="utf-8").split())
    for phrase in (
        "MAMO team reply, Dec 8, 2026",
        "IndustryOR team reply, Dec 9, 2026",
        "whole unit restriction was left implicit in the text",
        "34 corrected TSP subtour instances in IDs 60 to",
        "Scoring tolerance note, Dec 2026.",
        "18 of 109",
    ):
        assert phrase in text, phrase
    for banned in ("Ranga" + "raju", "pchi" + "1606", "prabhu" + "ranga", "@gmail", "Zeno" + "do"):
        assert banned not in text, banned


def test_no_withheld_optima_leak_patterns():
    # Pattern only: test notes and the maintainer record must not
    # name an alternative convention tied to a test record. The
    # industryor-3 fractional headcount note is restored per the
    # sent reply promise and is the one stated exception.
    recs = _by_uid()
    record_text = resources.files("benchtruthai.datasets").joinpath(
        "MAINTAINER-RESPONSE-RECORD.md"
    ).read_text(encoding="utf-8")
    assert "fractional " + "headcount" in record_text
    deny = re.compile(
        r"divisible " + r"workers|fixed charge " + r"only|continuous " + r"relaxation",
        re.IGNORECASE,
    )
    for r in load_records(split="test"):
        note = r.root_cause_note or ""
        if r.uid != "industryor-3":
            assert "fractional " + "headcount" not in note, r.uid
        if r.uid not in RECOMPUTED:
            assert not deny.search(note), r.uid
    # The record names no test record identifier.
    for uid in RECOMPUTED:
        assert uid not in record_text
    note3 = recs["industryor-3"].root_cause_note or ""
    assert "fractional headcounts" in note3
    assert "10350000" in note3 and "10349920" in note3
    assert recs["industryor-3"].verdict == "clean"
