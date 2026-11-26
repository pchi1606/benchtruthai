"""The prepared Inspect integration must score with the package's own code.

Tests that need no framework (extraction, prompt, sample specs, the per sample
scoring core, and the canned fixture) always run: the integration's
pure helpers import without `inspect_ai`. Tests that build the actual
Inspect dataset/tasks/scorer skip cleanly when `inspect_ai` is not
installed (same pattern of skipping when a package is absent, as in the PyYAML test in
test_integration.py).
"""

import asyncio
import importlib.util
import json
import pathlib
import types

import pytest

from benchtruthai import load_records, score_predictions

TASK_FILE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "integrations"
    / "inspect"
    / "benchtruthai_task.py"
)
FIXTURE = TASK_FILE.parent / "fixture_outputs.jsonl"

spec = importlib.util.spec_from_file_location("inspect_benchtruthai_task", TASK_FILE)
bt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bt)


def _fixture_outputs():
    canned = {}
    for line in FIXTURE.read_text(encoding="utf-8").splitlines():
        if line.strip():
            entry = json.loads(line)
            canned.setdefault(entry["persona"], {})[entry["uid"]] = entry["output"]
    return canned


# --- no framework needed: extraction, prompt, specs, scoring core, fixture ---


def test_extract_answer():
    assert bt.extract_answer("... reasoning ...\nFinal answer: 6.276596") == pytest.approx(6.276596)
    assert bt.extract_answer("no numbers here") is None
    assert bt.extract_answer("") is None
    assert bt.extract_answer(None) is None
    assert bt.extract_answer("Final answer: 1,234.5") == pytest.approx(1234.5)
    # Last number wins (the instructed final line), as in the lm-eval tasks.
    assert bt.extract_answer("I first guessed 5, then:\nFinal answer: 7") == pytest.approx(7.0)


def test_prompt_format():
    prompt = bt.build_prompt("PROBLEM TEXT")
    assert prompt.endswith("PROBLEM TEXT")
    assert "'Final answer: <value>'" in prompt


def test_sample_specs_dev_split():
    specs = bt.sample_specs()
    assert len(specs) == 77  # the release's dev split
    assert len({s["id"] for s in specs}) == 77
    for s in specs:
        assert s["metadata"]["audited_optimum"] is not None  # public on dev
        assert s["target"] == repr(s["metadata"]["audited_optimum"])
        assert s["input"].endswith(
            next(r.problem_text for r in load_records() if r.uid == s["id"])
        )
    assert len(bt.sample_specs(family="nl4opt")) == 28
    assert len(bt.sample_specs(family="mamo")) == 25
    assert len(bt.sample_specs(family="industryor")) == 24


def test_sample_specs_test_split_is_shipped_only():
    specs = bt.sample_specs(split="test")
    assert len(specs) == 32
    for s in specs:
        assert s["metadata"]["audited_optimum"] is None  # withheld
        core = bt.score_record(
            next(r for r in load_records() if r.uid == s["id"]),
            f"Final answer: {s['metadata']['shipped_optimum']!r}",
        )
        assert core["shipped_correct"] is True
        assert core["audited_correct"] is None
        assert core["flip"] is False


def test_score_core_verdicts():
    rec = next(r for r in load_records(family="nl4opt", split="dev") if r.verdict == "material_error")
    core = bt.score_record(rec, f"Final answer: {rec.audited_optimum!r}")
    assert core["audited_correct"] is True and core["shipped_correct"] is False
    assert core["flip"] is True
    core = bt.score_record(rec, "I cannot determine the optimum.")
    assert core["predicted"] is None
    assert core["shipped_correct"] is False and core["audited_correct"] is False
    assert core["flip"] is False


def test_fixture_persona_split_matches_package():
    records = load_records(family="nl4opt", split="dev")
    by_uid = {r.uid: r for r in records}
    canned = _fixture_outputs()
    expected = {"audited": (20, 28), "shipped": (28, 20)}
    for persona, (n_shipped, n_cleaned) in expected.items():
        outputs = canned[persona]
        assert set(outputs) == set(by_uid)
        report = score_predictions(
            {uid: bt.extract_answer(text) for uid, text in outputs.items()}, records
        )
        assert (report.shipped_correct, report.cleaned_correct) == (n_shipped, n_cleaned)
        assert len(report.flips) == 8
        core = [bt.score_record(by_uid[uid], outputs[uid]) for uid in sorted(outputs)]
        assert sum(c["shipped_correct"] for c in core) == report.shipped_correct
        assert sum(1 for c in core if c["audited_correct"]) == report.cleaned_correct
        assert sum(c["flip"] for c in core) == len(report.flips)


# --- gated on inspect_ai: dataset and task construction, scorer, metrics -----


def test_inspect_dataset_and_tasks_build():
    pytest.importorskip("inspect_ai")
    assert bt.INSPECT_AVAILABLE

    task = bt.benchtruthai_nl4opt()
    samples = list(task.dataset)
    assert len(samples) == 28
    assert samples[0].metadata["uid"] == samples[0].id
    assert len(list(bt.benchtruthai().dataset)) == 77
    assert len(list(bt.benchtruthai_mamo().dataset)) == 25
    assert len(list(bt.benchtruthai_industryor().dataset)) == 24


def test_inspect_scorer_against_canned_outputs():
    pytest.importorskip("inspect_ai")
    from inspect_ai.scorer import Target

    records = {r.uid: r for r in load_records(family="nl4opt", split="dev")}
    canned = _fixture_outputs()["audited"]
    scorer_fn = bt.benchtruthai_scorer()

    async def run_one(uid):
        state = types.SimpleNamespace(
            metadata={"uid": uid},
            output=types.SimpleNamespace(completion=canned[uid]),
        )
        return await scorer_fn(state, Target(repr(records[uid].audited_optimum)))

    n_audited = n_shipped = n_flips = 0
    for uid in sorted(canned):
        score = asyncio.run(run_one(uid))
        n_audited += score.value["audited"]
        n_shipped += score.value["shipped"]
        n_flips += score.value["audited"] != score.value["shipped"]
        assert score.metadata["uid"] == uid
    assert (n_shipped, n_audited, n_flips) == (20, 28, 8)


def test_inspect_metrics_reduce_dict_scores():
    pytest.importorskip("inspect_ai")
    from inspect_ai.scorer import Score

    def mk(audited, shipped):
        value = {"shipped": float(shipped)}
        if audited is not None:
            value["audited"] = float(audited)
        return Score(value=value)

    scores = [mk(1, 0), mk(1, 1), mk(0, 1), mk(None, 1)]  # last: in the style of the test split
    assert bt.audited_accuracy()(scores) == pytest.approx(2 / 3)
    assert bt.shipped_accuracy()(scores) == pytest.approx(3 / 4)
    assert bt.flip_count()(scores) == 2
