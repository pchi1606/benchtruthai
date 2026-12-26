from benchtruthai import load_records
from benchtruthai.scoring import EXCLUDED_FROM_MODEL_ERROR_TALLY, score_predictions

def by_uid():
    return {r.uid: r for r in load_records()}

def test_dec24_labels():
    r = by_uid()
    for uid in ("industryor-1","industryor-5","industryor-6","industryor-27","industryor-31"):
        assert r[uid].verdict == "specification_gap", uid
        assert r[uid].audit_stratum == "specification_gap_confirmed"
        assert r[uid].error_class is None
    assert r["industryor-23"].verdict == "adjudication_dependent"
    assert r["industryor-23"].audit_stratum == "disputed_reading"
    assert r["industryor-15"].verdict == "withdrawn"
    assert r["industryor-30"].verdict == "clean"
    assert r["industryor-30"].audited_optimum == r["industryor-30"].shipped_optimum
    ind = [x for x in r.values() if x.family == "industryor"]
    assert sum(x.verdict == "material_error" for x in ind) == 0
    assert all(x.version == "1.0.5" for x in r.values())

def test_excluded_tally():
    assert set(EXCLUDED_FROM_MODEL_ERROR_TALLY) == {"industryor-15", "industryor-23"}
    recs = load_records()
    # 134 earns no credit under either key (shipped/audited 168): no flip.
    rep = score_predictions({"industryor-15": 134.0}, recs)
    assert rep.flips == [] and rep.excluded_flips == []
    # Synthetic differing key proves the tally exclusion mechanism.
    import dataclasses
    synth = [dataclasses.replace(r, audited_optimum=134.0) if r.uid == "industryor-15" else r for r in recs]
    rep2 = score_predictions({"industryor-15": 134.0}, synth)
    assert rep2.flips == [] and rep2.excluded_flips == ["industryor-15"]

def test_verify_ci_checks_use_data_counts(monkeypatch):
    """Wilson CI checks must fail when the data counts change."""
    import dataclasses
    from benchtruthai import verify
    recs = load_records()
    altered = [
        dataclasses.replace(r, verdict="material_error")
        if r.uid == "industryor-11" else r
        for r in recs
    ]
    monkeypatch.setattr(verify, "load_records", lambda: altered)
    _passes, failures = verify.run_checks()
    assert any("Wilson CI" in f for f in failures), failures

def test_lm_eval_yaml_has_no_blank_line_stop():
    import pathlib
    root = pathlib.Path(__file__).resolve().parents[1]
    yamls = list((root / "integrations" / "lm-evaluation-harness").glob("*.yaml"))
    if not yamls:
        import pytest
        pytest.skip("integrations not in this archive")
    for y in yamls:
        assert 'until: ["\\n\\n"]' not in y.read_text(), y

def test_dev_extra_declares_hypothesis():
    import pathlib
    root = pathlib.Path(__file__).resolve().parents[1]
    text = (root / "pyproject.toml").read_text()
    dev = text.split("[project.optional-dependencies]")[1]
    import re
    deps = re.findall(r'"([^"]+)"', dev.split("#")[0])
    assert any(d.startswith("hypothesis") for d in deps)

def test_text_declares_lp_notes_match_problem_text():
    # Dec 25, 2026 M1 reclassification removed the six false notes;
    # this is a plain passing test now, not an xfail.
    import re
    for r in load_records():
        note = r.root_cause_note or ""
        if "text declares LP" in note:
            assert re.search(r"\bLP\b|linear program",
                             r.problem_text, re.I), r.uid


def test_dec25_m1_m2_reclassification():
    r = by_uid()
    for uid in ("nl4opt-prob_3", "nl4opt-prob_17", "nl4opt-prob_19",
                "nl4opt-prob_24", "nl4opt-prob_36", "nl4opt-prob_47"):
        rec = r[uid]
        assert rec.audit_stratum == "silent_integrality_unresolved", uid
        assert rec.verdict == "adjudication_dependent", uid
        assert rec.error_class is None, uid
        assert "does not declare an LP" in rec.root_cause_note, uid
        assert "not a confirmed error" in rec.root_cause_note, uid
    rec = r["industryor-11"]
    assert rec.audit_stratum == "specification_gap_confirmed"
    assert rec.verdict == "specification_gap"
    assert rec.error_class is None
    assert rec.audited_optimum == rec.shipped_optimum == 3867.0
    assert "Not a confirmed error" in rec.root_cause_note
    recs = list(r.values())
    strata = [x.audit_stratum for x in recs]
    assert strata.count("core") == 5
    assert strata.count("silent_integrality_unresolved") == 7
    assert strata.count("disputed_reading") == 1
    assert strata.count("specification_gap_confirmed") == 21
    assert strata.count("withdrawn") == 1
    assert strata.count("held_up") == 74
    composite = sum(x.verdict in ("material_error", "adjudication_dependent")
                    for x in recs)
    assert composite == 13
    strict = composite + sum(
        x.verdict in ("specification_gap", "withdrawn") for x in recs)
    assert strict == 35  # 13 + 21 + 1
    nl = [x for x in recs if x.family == "nl4opt"]
    assert sum(x.verdict == "material_error" for x in nl) == 4
    ind = [x for x in recs if x.family == "industryor"]
    assert sum(x.verdict == "material_error" for x in ind) == 0
    assert sum(x.verdict == "specification_gap" for x in ind) == 6
    assert sum(x.verdict == "clean" for x in ind) == 26
