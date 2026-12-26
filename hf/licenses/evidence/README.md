# License evidence: preserved source texts for the benchtruthai bundle

This directory preserves, inside the bundle, the license evidence that
`NOTICES.md` relies on, so a reviewer can check, from the bundle alone,
that the licenses cited there cover the redistributed material. Each entry
gives the source URL, the pinned revision the bundle's records derive
from, the retrieval date, the retrieval route, and the SHA-256 of the
preserved file. All retrievals: **2026-11-11**.

| File | Source | Covers |
|---|---|---|
| `nl4opt-mit-license.txt` | NL4Opt organizers' MIT License (verbatim) | the 40 NL4Opt records (Section 1 of `NOTICES.md`) |
| `mamo-cc-by-sa-4.0-license.txt` | MAMO repository LICENSE at the pinned commit (verbatim) | the 35 MAMO records (Section 2) |
| `industryor-hf-metadata.json` | Hugging Face dataset metadata extract at the pinned revision | the 34 IndustryOR records (Section 3) |

## NL4Opt: MIT License text

- **Preserved file:** `nl4opt-mit-license.txt`, the complete LICENSE file
  of the NL4Opt organizers' repository, including the line
  "Copyright (c) 2022 Huawei Technologies".
- **Source URL:** https://github.com/nl4opt/nl4opt-competition/blob/main/LICENSE
  (retrieved via the raw file at the repository's `main` HEAD,
  commit `49f1e0d66b7fdcd33305a7f281c2a7c13f5620ea`).
- **Pinned revision the records derive from:** the shipped records were
  taken from github.com/LLM4OR/LLM4OR @ commit
  `75962df5ddf531906fda76f8708c658114e63c0e`, path
  `static/clean_benchmarks/NL4Opt`, the NL4Opt Competition (NeurIPS 2022
  Competitions Track) edition of the dataset, which is the edition this
  license covers (see the chain statement in `NOTICES.md` Section 1; the LLM4OR
  tree itself carries no license for the NL4Opt material).
- **Retrieval date:** 2026-11-11 (the same text was also read from a
  local clone of the organizers' repository on 2026-11-11, fix pass 5).
- **SHA-256:** `d8165362b50a26ccad4bc717c050c86db776b1c6d2ec40f288e416d0ecb62399`

## MAMO: CC-BY-SA-4.0 license text

- **Preserved file:** `mamo-cc-by-sa-4.0-license.txt`, the complete
  LICENSE file of the MAMO repository at the pinned commit (the full
  Creative Commons Attribution-ShareAlike 4.0 International legal text).
- **Source URL:** https://github.com/FreedomIntelligence/Mamo/blob/2c91069dee5c1e4db4b899eb176ec987d0251bb3/LICENSE
- **Pinned revision:** commit `2c91069dee5c1e4db4b899eb176ec987d0251bb3`
 , the same pin every shipped MAMO record's `source` field carries.
  The preserved copy was taken from the bundle author's local clone of
  that repository, verified checked out at exactly this commit on
  2026-11-11 (the identical LICENSE text also appears in the LLM4OR
  tree at `static/datasets/Mamo/LICENSE` @ `75962df5`).
- **Retrieval date:** 2026-11-11.
- **SHA-256:** `187442db4df3afd21f2f0525739fd4beac28a62daaba3ee8d3533f60e7c33ec7`

## IndustryOR: Hugging Face metadata extract (license declaration)

- **Preserved file:** `industryor-hf-metadata.json`, an extract of the
  Hugging Face dataset API response at the pinned revision: the dataset
  ID, the revision SHA, the full `cardData` block (whose `license` field
  reads **`cc-by-nc-4.0`**), and the `license:cc-by-nc-4.0` tag. The
  license for this source is declared in the dataset's metadata, not in
  a license file, so the metadata extract is the evidence.
- **Source URL:** https://huggingface.co/api/datasets/CardinalOperations/IndustryOR/revision/b00811923f167cdf4ae1677c33cd61d4eea78f48
  (dataset page: https://huggingface.co/datasets/CardinalOperations/IndustryOR)
- **Pinned revision:** `b00811923f167cdf4ae1677c33cd61d4eea78f48`, the
  API response's own `sha` field matches this pin exactly, and every
  shipped IndustryOR record's `source` field carries the same pin.
- **Retrieval date:** 2026-11-11 (live API read).
- **SHA-256:** `6202d14e53e3a5eea4720ecc74fb83e28c83925274aa9789cfb3bb8eb2a387ca`
