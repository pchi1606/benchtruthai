"""benchtruthai: score optimization modeling predictions against audited ground truth.

Wraps the cleaned release of the benchmark ground-truth audit by
Rangaraju (2026), "A Third of the Ground Truth Is Wrong: A 127-Instance
Audit of Optimization-Modeling Benchmarks", published as a public record
(preprint and reproduction package) on GitHub (2026); an earlier Zenodo
deposit was removed by the repository in November 2026. A journal
manuscript has been retargeted to JAIR and has not been published in a
journal: 109 released instances from NL4Opt, MAMO, and IndustryOR with
shipped optima, optima audited with a solver (dev split), verdicts, and
a full audit trail for each instance.

Author: Prabhu Rangaraju
License: MIT (code and release tooling; audit annotations MIT except
the MAMO slice, CC-BY-SA-4.0; IndustryOR records under CC-BY-NC-4.0;
upstream problem texts and shipped optima remain under their original
terms, see NOTICES.md). Bundle form: open source scoring software
plus a dataset under mixed licenses, not a single license.
"""

from .data import Record, load_records, DATASET_VERSION
from .scoring import matches, score_predictions, ScoreReport
from .bands import wilson_interval, sensitivity_band, error_rates

__version__ = "0.1.0"

__all__ = [
    "Record",
    "load_records",
    "DATASET_VERSION",
    "matches",
    "score_predictions",
    "ScoreReport",
    "wilson_interval",
    "sensitivity_band",
    "error_rates",
    "__version__",
]
