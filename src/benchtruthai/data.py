"""
Historical correction history, superseded counts labelled by
version: v1.0.1 base 35; v1.0.3 base 18 composite (NL4Opt 11,
MAMO 1, IndustryOR 6; industryor-30 clean); v1.0.4 (2026-12-24)
composite 13 (11 core, 1 disputed industryor-23, 1 silent
integrality case), 20 specification gaps, strict-text 34.
v1.0.5 (2026-12-25 reclassification, author decision): composite
13 unchanged (5 core, 1 disputed industryor-23, 7 silent
integrality cases where the text does not say whether the
variables must be whole numbers), 21 specification gaps
(industryor-11 added), 1 withdrawn, strict-text sensitivity 35.
Six NL4Opt records (prob_3/17/19/24/36/47) moved core to silent;
their former notes claiming the text declared an LP were wrong.
See CHANGELOG.md.
Dataset access for the bundled cleaned release (v1.0.5, 2026-12-25 reclassification).

The v1.0.0 release file was copied verbatim from the public reproduction
package (github.com/pchi1606/benchmark-ground-truth-audit), sha256
8aba71595a59d415445e3cc054a23e1e0aaeff43caeb894a0fd720415c56763d.
Dataset v1.0.1 differs from v1.0.0 in the root cause notes
of five test split records, which in v1.0.0 stated the recomputed value the
release withholds; v1.0.1 states the verdict and root cause without the
value. The only other difference is the embedded ``version`` field,
which reads 1.0.1 in every v1.0.1 record (1.0.0 in v1.0.0). No verdict,
label, optimum field, or commitment changed. The bundled v1.0.1 file's
sha256 is
0f145f7e485f711cc8588b2feceda90dab6ea3b2b6a26675be44fd561ca6280b.

Each record carries a stable ID for each instance (`uid`, e.g.
``nl4opt-prob_26``), the problem text, the benchmark's shipped optimum,
the optimum audited with a solver (dev split only; optima on the test
split are withheld under published sha256 commitments), the audit
verdict, error class, root cause category and note, the pinned upstream source, and a
contamination canary.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from importlib import resources

DATASET_VERSION = "1.0.5"
_RELEASE_FILE = "cleaned_release_v1.0.5.jsonl"


@dataclass(frozen=True)
class Record:
    """One released audit instance, as loaded from the release JSONL.

    ``audited_optimum`` is None exactly on the test split, where the
    audited value is withheld and only its sha256 commitment is public.
    """

    uid: str
    family: str  # 'nl4opt' | 'mamo' | 'industryor'
    split: str  # 'dev' | 'test'
    problem_text: str
    shipped_optimum: float | None
    audited_optimum: float | None  # None on the test split (withheld)
    audited_status: str
    verdict: str  # 'material_error' (core) | 'adjudication_dependent' | 'specification_gap' | 'withdrawn' | 'clean'
    error_class: str | None
    root_cause_category: str | None
    root_cause_note: str | None
    source: str
    text_sha256: str
    optimum_commitment_sha256: str | None
    canary: str
    version: str
    audit_stratum: str = 'held_up'

    @property
    def slice(self) -> str:
        """Finer slice: MAMO splits into easy/complex by uid prefix."""
        if self.family == "mamo":
            if self.uid.startswith("mamo-easy"):
                return "mamo-easy"
            if self.uid.startswith("mamo-complex"):
                return "mamo-complex"
        return self.family

    @classmethod
    def from_dict(cls, d: dict) -> "Record":
        """Build a Record from one object in the release JSONL.

        Required keys are read directly; optional audit fields default
        to None or "" when absent, so partial rows stay loadable. One
        exception: `version` defaults to the dataset version
        (DATASET_VERSION, "1.0.5") when absent.
        """
        return cls(
            uid=d["uid"],
            family=d["family"],
            split=d["split"],
            problem_text=d["problem_text"],
            shipped_optimum=d.get("shipped_optimum"),
            audited_optimum=d.get("audited_optimum"),
            audited_status=d.get("audited_status", ""),
            verdict=d["verdict"],
            error_class=d.get("error_class"),
            root_cause_category=d.get("root_cause_category"),
            root_cause_note=d.get("root_cause_note"),
            source=d.get("source", ""),
            text_sha256=d.get("text_sha256", ""),
            optimum_commitment_sha256=d.get("optimum_commitment_sha256"),
            canary=d.get("canary", ""),
            version=d.get("version", DATASET_VERSION),
            audit_stratum=d.get("audit_stratum", "held_up"),
        )


def load_records(family: str | None = None, split: str | None = None) -> list[Record]:
    """Load release records, optionally filtered by family and/or split."""
    path = resources.files("benchtruthai.datasets").joinpath(_RELEASE_FILE)
    records = []
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                records.append(Record.from_dict(json.loads(line)))
    if family is not None:
        records = [r for r in records if r.family == family]
    if split is not None:
        records = [r for r in records if r.split == split]
    return records
