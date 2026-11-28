#!/usr/bin/env python3
"""Generate the Hugging Face mirror files from the bundled release.

Reads src/benchtruthai/datasets/cleaned_release_v1.0.2.jsonl (dataset
v1.0.2, sha256
67e50306ba607f5bdf18b1c2124fc1f5781c697d07a4abaabb0cbac8427b9795;
derived from dataset v1.0.1, sha256
0f145f7e485f711cc8588b2feceda90dab6ea3b2b6a26675be44fd561ca6280b, with
one verdict corrected (industryor-30, called materially wrong in
v1.0.1, is clean in v1.0.2 on the evidence of the independent reaudit
of 2026-11-27) and the embedded `version` field set to 1.0.2 on all
109 records, no other verdict, label, optimum field, or commitment
changed) and writes normalized JSONL splits into hf/data/: dev.jsonl
(77), test.jsonl (32), all.jsonl (109). Normalization renames uid -> id
(the stable per item ID) and adds the derived `slice` field
(mamo-easy/mamo-complex); no values are altered.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "src" / "benchtruthai" / "datasets" / "cleaned_release_v1.0.2.jsonl"
OUT = ROOT / "hf" / "data"

FIELDS = [
    "id", "family", "slice", "split", "problem_text", "shipped_optimum",
    "audited_optimum", "audited_status", "verdict", "error_class",
    "root_cause_category", "root_cause_note", "source", "text_sha256",
    "optimum_commitment_sha256", "canary", "version",
]


def slice_of(rec: dict) -> str:
    """Derived slice for a record: MAMO splits by uid prefix, else the family."""
    if rec["family"] == "mamo":
        if rec["uid"].startswith("mamo-easy"):
            return "mamo-easy"
        if rec["uid"].startswith("mamo-complex"):
            return "mamo-complex"
    return rec["family"]


def main() -> None:
    """Write the HF mirror splits (per split, and per family/split) to hf/data/."""
    records = [json.loads(line) for line in SRC.read_text().splitlines() if line.strip()]
    OUT.mkdir(parents=True, exist_ok=True)
    by_split: dict[str, list[dict]] = {"dev": [], "test": [], "all": []}
    by_family_split: dict[tuple[str, str], list[dict]] = {}
    for rec in records:
        row = {
            "id": rec["uid"],
            "family": rec["family"],
            "slice": slice_of(rec),
            "split": rec["split"],
            "problem_text": rec["problem_text"],
            "shipped_optimum": rec.get("shipped_optimum"),
            "audited_optimum": rec.get("audited_optimum"),
            "audited_status": rec.get("audited_status"),
            "verdict": rec["verdict"],
            "error_class": rec.get("error_class"),
            "root_cause_category": rec.get("root_cause_category"),
            "root_cause_note": rec.get("root_cause_note"),
            "source": rec.get("source"),
            "text_sha256": rec.get("text_sha256"),
            "optimum_commitment_sha256": rec.get("optimum_commitment_sha256"),
            "canary": rec.get("canary"),
            "version": rec.get("version"),
        }
        # Field order is part of the mirror format; fail loudly on drift.
        assert list(row) == FIELDS
        by_split[rec["split"]].append(row)
        by_split["all"].append(row)
        by_family_split.setdefault((rec["family"], rec["split"]), []).append(row)
    for name, rows in by_split.items():
        path = OUT / f"{name}.jsonl"
        with path.open("w") as fh:
            for row in rows:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"{path.name}: {len(rows)} records")
    # Per family configs (one per benchmark family) for harness loaders.
    for (family, split), rows in sorted(by_family_split.items()):
        fam_dir = OUT / family
        fam_dir.mkdir(parents=True, exist_ok=True)
        path = fam_dir / f"{split}.jsonl"
        with path.open("w") as fh:
            for row in rows:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"{family}/{split}.jsonl: {len(rows)} records")


if __name__ == "__main__":
    main()
