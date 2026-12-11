"""Dataset access for the bundled cleaned release (v1.0.3).

The v1.0.0 release file was copied verbatim from the public
reproduction package, sha256
8aba71595a59d415445e3cc054a23e1e0aaeff43caeb894a0fd720415c56763d.
Dataset v1.0.1 differs from v1.0.0 in the root cause notes
of five test split records, which in v1.0.0 stated the recomputed value the
release withholds; v1.0.1 states the verdict and root cause without the
value. The only other difference is the embedded ``version`` field,
which reads 1.0.1 in every v1.0.1 record (1.0.0 in v1.0.0). No verdict,
label, optimum field, or commitment changed. The bundled v1.0.1 file's
sha256 is
0f145f7e485f711cc8588b2feceda90dab6ea3b2b6a26675be44fd561ca6280b.
Dataset v1.0.2 differs from v1.0.1 in one record. The v1.0.1 record for
industryor-30 called the shipped answer materially wrong on an audited
optimum of 3.24359; that value reads the problem table's nutrient
contents as per 100 g, a basis the text nowhere states. An independent
reaudit on 2026-11-27, fresh encodings from the problem texts solved
with HiGHS, found the shipped value optimal under every reading the
text supports, so the v1.0.2 record carries the clean verdict, the
shipped value as its audited optimum, and the correction in its root
cause note. The embedded ``version`` field reads 1.0.2 in every v1.0.2
record. No other verdict, label, optimum field, or commitment changed.
The bundled v1.0.2 file's sha256 is
67e50306ba607f5bdf18b1c2124fc1f5781c697d07a4abaabb0cbac8427b9795.
Dataset v1.0.3 records the Dec 2026 team replies. The 15 MAMO Diet
records and industryor-15 move from material_error to clean with
dated notes, so the shipped set count moves from 34 of 109 to 18 of
109. Dev audited optima for the changed records now equal the
shipped optima. Four test split commitments were recomputed from
the shipped optima under the documented serialization, and the
other 28 commitments are unchanged. Reading notes were added for
industryor-1, industryor-5, industryor-6, industryor-23,
industryor-27, industryor-31, industryor-3, and mamo-easy-3. The embedded
``version`` field reads 1.0.3 in every v1.0.3 record. The bundled
v1.0.3 file's sha256 is
b3a8fbc9ffe6eebc4ec43abfea183d9b681c0d0dbd0fb45031131a94322c2ff5.
The dated maintainer response record ships beside the data file.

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

DATASET_VERSION = "1.0.3"
_RELEASE_FILE = "cleaned_release_v1.0.3.jsonl"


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
    verdict: str  # 'clean' | 'material_error'
    error_class: str | None
    root_cause_category: str | None
    root_cause_note: str | None
    source: str
    text_sha256: str
    optimum_commitment_sha256: str | None
    canary: str
    version: str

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
        (DATASET_VERSION, "1.0.3") when absent.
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
