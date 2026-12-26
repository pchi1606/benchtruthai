"""The prepared lm-eval utils must implement the same match rule as the package."""

import importlib.util
import pathlib

import pytest

from benchtruthai import matches

UTILS = (
    pathlib.Path(__file__).resolve().parents[1]
    / "integrations"
    / "lm-evaluation-harness"
    / "utils.py"
)

spec = importlib.util.spec_from_file_location("lm_eval_benchtruthai_utils", UTILS)
utils = importlib.util.module_from_spec(spec)
spec.loader.exec_module(utils)


@pytest.mark.parametrize(
    "pred,opt",
    [(100.0, 100.005), (100.0, 100.02), (0.5, 0.5005), (0.5, 0.502), (None, 1.0), (7.0, 6.276596)],
)
def test_utils_match_rule_agrees_with_package(pred, opt):
    assert utils._matches(pred, opt) == matches(pred, opt)


def test_extract_answer():
    assert utils.extract_answer("... reasoning ...\nFinal answer: 6.276596") == pytest.approx(6.276596)
    assert utils.extract_answer("no numbers here") is None
    assert utils.extract_answer("Final answer: 1,234.5") == pytest.approx(1234.5)


def test_yaml_files_parse():
    yaml = pytest.importorskip("yaml")

    class Loader(yaml.SafeLoader):
        pass

    Loader.add_constructor("!function", lambda loader, node: loader.construct_scalar(node))
    here = UTILS.parent
    for name in ("benchtruthai_nl4opt", "benchtruthai_mamo", "benchtruthai_industryor"):
        doc = yaml.load((here / f"{name}.yaml").read_text(), Loader=Loader)
        assert doc["task"] == name
        assert doc["dataset_path"] == "prabhuranga/benchtruthai"
        # Explicit empty until: leaving it out lets the harness
        # insert a blank line stop from its fewshot delimiter.
        assert doc["generation_kwargs"]["until"] == []
        assert doc["test_split"] == "dev"
