"""Tests that execute the examples, for the benchtruthai release gate.

Runs the shipped example (examples/published_results.csv) through the
CLI's bands command and checks the rendered table against the values
documented in examples/README.md (the paper's Table 3). Added by the
2026-11-22 framework for release testing (layer L6, examples execute).
"""
import pathlib

from benchtruthai.cli import main

CSV = pathlib.Path(__file__).resolve().parents[1] / "examples" / "published_results.csv"


def test_bands_example_reproduces_documented_table(capsys):
    assert main(["bands", str(CSV)]) == 0
    out = capsys.readouterr().out
    for row in (
        ("Autoformulator", "92.60%", "[65.1, 100.0]", "[49.8, 100.0]"),
        ("ORLM-Llama3-8B", "85.70%", "[58.2, 100.0]", "[42.9, 100.0]"),
        ("Chain-of-Experts", "64.20%", "[36.7, 91.7]", "[21.4, 100.0]"),
        ("GPT-4-turbo", "88.19%", "[83.2, 93.2]", "[64.6, 100.0]"),
    ):
        line = next(ln for ln in out.splitlines() if ln.startswith(row[0]))
        for cell in row[1:]:
            assert cell in line
