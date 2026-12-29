"""benchtruthai: score optimization modeling predictions against audited ground truth.

Wraps the cleaned release of the benchmark ground-truth audit.
The December 2026 corrections: 109 released
instances from NL4Opt, MAMO, and IndustryOR, composite 13 of 109
(5 core confirmed errors, 1 disputed, and 7 silent integrality cases
where the text does not say whether the variables must be whole
numbers), 21 specification gaps and 1 withdrawn outside the
composite, strict-text sensitivity 35. Dec 25, 2026
reclassification (dataset v1.0.5): six NL4Opt records moved
core to silent integrality, industryor-11 held up to
specification gap; composite unchanged. Family composite
counts: NL4Opt 11 of 40 composite (4 confirmed errors,
7 silent), MAMO 1 of 35 composite, IndustryOR 1 of
34 composite, disputed only (0 confirmed errors, 6 specification
gaps, 1 withdrawn, 26 held up). Each instance carries its shipped
optimum, an optimum audited with a solver (dev split), a verdict,
and per instance audit fields, with an adjudication note
where one is recorded.
License: MIT (code and release tooling; audit annotations MIT except
the MAMO slice, CC-BY-SA-4.0; IndustryOR records under CC-BY-NC-4.0;
upstream problem texts and shipped optima remain under their original
terms, see NOTICES.md). Bundle form: open source scoring software
plus a dataset under mixed licenses, not a single license.
"""

from .data import Record, load_records, DATASET_VERSION
from .scoring import matches, score_predictions, ScoreReport
from .bands import wilson_interval, sensitivity_band, error_rates

__version__ = "0.1.6"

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
