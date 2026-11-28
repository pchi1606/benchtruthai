---
language:
  - en
license:
  - mit
  - cc-by-sa-4.0
  - cc-by-nc-4.0
license_link: "https://huggingface.co/datasets/prabhuranga/benchtruthai/blob/main/NOTICES.md"
pretty_name: "benchtruthai, solver audited ground truth for optimization modeling benchmarks (NL4Opt / MAMO / IndustryOR), cleaned release v1.0.2"
tags:
  - benchmark-audit
  - ground-truth
  - optimization-modeling
  - llm-evaluation
size_categories:
  - n<1K
configs:
  - config_name: default
    data_files:
      - split: dev
        path: data/dev.jsonl
      - split: test
        path: data/test.jsonl
  - config_name: nl4opt
    data_files:
      - split: dev
        path: data/nl4opt/dev.jsonl
      - split: test
        path: data/nl4opt/test.jsonl
  - config_name: mamo
    data_files:
      - split: dev
        path: data/mamo/dev.jsonl
      - split: test
        path: data/mamo/test.jsonl
  - config_name: industryor
    data_files:
      - split: dev
        path: data/industryor/dev.jsonl
      - split: test
        path: data/industryor/test.jsonl
---

# benchtruthai: audit corrected ground truth for optimization modeling benchmarks

**Author:** Prabhu Rangaraju · **Dataset version:** cleaned release v1.0.2 · **Paper:** Rangaraju (2026), *"A Third of the Ground Truth Is Wrong: A 127-Instance Audit of Optimization-Modeling Benchmarks"* ([reproduction package](https://github.com/pchi1606/benchmark-ground-truth-audit)) · **Companion package:** `benchtruthai` (scorer + CLI; to be published to PyPI at release; not yet published, see the release status below)

**Dataset errata (v1.0.2):** Dataset v1.0.2 differs from v1.0.1 in one record and in the embedded `version` field, which reads 1.0.2 in every v1.0.2 record. The changed record is industryor-30: an independent reaudit on 2026-11-27 found the audit's materially wrong verdict on that instance to be the audit's own error (the audited value read the problem table's nutrient contents as per 100 g, a basis the text nowhere states), so the record now carries the clean verdict and the shipped value as its audited optimum, with the correction stated in its root cause note. No other verdict, label, optimum field, or commitment changed.

**Dataset errata (v1.0.1):** Dataset v1.0.1 differs from v1.0.0 in five test split records' root cause notes, which in v1.0.0 stated the recomputed value the release withholds; v1.0.1 states the verdict and root cause without the value. The only other difference is the embedded `version` field, which reads 1.0.1 in every v1.0.1 record (1.0.0 in v1.0.0). No verdict, label, optimum field, or commitment changed.

Manuscript status: the audit is publicly posted as a preprint on GitHub (preprint and reproduction package, 2026); an earlier Zenodo deposit was removed by the repository in November 2026. A journal manuscript has been retargeted to JAIR; it has not been published in a journal. The companion `lm-evaluation-harness` task files in the bundle are a prepared contribution, **not submitted**. Release status of this bundle's own artifacts: this card describes the bundle's prepared Hugging Face mirror, the mirror has not been uploaded to Hugging Face, and the companion `benchtruthai` v0.1.1 package has not been published to PyPI. (The audit itself, at the link above, is separate from this bundle and is already public.) At release, the bundle's snapshot will be attached to the GitHub release and kept in the author's retained release record.

**Bundle form:** the companion scoring software is open source (the author's code, under MIT); this dataset is mixed license (per source terms in `NOTICES.md`; the IndustryOR slice is CC-BY-NC-4.0, noncommercial). The bundle as a whole is not under a single license.

## About the author

Prabhu Rangaraju is a data scientist (since 2014) and an independent researcher in AI evaluation. This dataset is the prepared dataset release of his ground truth audit of optimization modeling benchmarks (GitHub link above).

## Summary

The source audit evaluated the benchmark answers against formulations derived from the text and solver results, recording proven optima where available and separately documenting infeasibility and cases with no encoding that a solver can run. Across 127 audited instances (NL4Opt, MAMO, IndustryOR, ComplexOR), **43 of 127 shipped answers materially wrong (33.9%, on the paper's v1.0.0 basis; 42 of 127, 33.1%, on the corrected basis, as stated with the headline numbers below)**; the most common root cause is undocumented integrality: the text describes a continuous problem and the shipped answer is the integer optimum.

This dataset is the prepared subset selected for this bundle's release: **109 instances** (NL4Opt 40, MAMO 35, IndustryOR 34); **34 of the 109 shipped answers are materially wrong (31.2%, Wilson 95% CI 23.3 to 40.4%)**. The 18 ComplexOR instances are extension audit only and are not redistributed here. Every record carries the shipped optimum, the audited optimum (dev split), the verdict, and the per instance evidence behind the verdict.

**Correction ledger traceability:** every instance's correction is traceable per instance. The record's stable `uid` (carried in this dataset as the `id` field) is the same ID used in the paper's audit record, and the record carries its own evidence chain (verdict, error class, root cause category, the per instance `root_cause_note`, the pinned upstream `source`, and the `text_sha256` of the exact text audited). Every verdict is traceable to a stable record ID, the audited text, source revision, and per instance adjudication note. Dev records also expose audited optima. Test optima remain withheld under commitments; full numerical verification of those values is not available from this dataset alone.

**Validation, in two separated parts.** (A) *Evidence behind the audit's verdicts* (paper track): the author's blind second pass over 91 of the 127 instances. The sample was selected as 34 of the 35 error verdicts of the main audit, reencoded; 38 matched clean verdicts (numerically first, matched by family), reencoded; and all 18 ComplexOR instances, reencoded; plus the one remaining error verdict (`industryor-5`), flagged again from its text alone with no second pass encoding. The sample is deliberately enriched with error cases, and the 36 verdicts it does not cover (all clean) rest on the first pass alone. "Blind" meant reencoded from the problem texts alone, with solver access, without access to the first pass's models or optima. The second pass verdicts were computed mechanically from its own optima. The blindness covered the models and optima, not the selection (the strata were fixed by the first audit's verdicts). It is procedural rather than personal, being the same author's own pass. Agreement was 92.3% (κ = 0.845, an intrarater test retest figure, not an independent rater's). Both figures were computed on the raw paired verdicts before adjudication, over the binary verdict categories `material_error` vs `clean`, with contingency counts 38 both error, 6 first error only, 1 second error only, 46 both clean. The 91 pairs include the one text level agreement, `industryor-5`. A cross check covered the 44 original error cases with HiGHS against SCIP. Of the 43 with checkable encodings, 42 agreed on optimal objective value and one on infeasibility. `car_selection` had no model to solve and was recorded as not applicable. Agreement shows the encodings are solver consistent, not that an encoding's reading of a problem statement is faithful. Synthetic self tests of the paper track's frozen verdict comparator script (identity input → κ = 1 with an empty disagreement list; a seeded perturbation with 6 flips → exactly the expected disagreement set) are checks of that comparator program, not of the companion package. None of these is an independent rater validation, and no independent rater figure exists or is claimed. A protocol for one is preregistered but has not been run. (B) *Evidence that the companion package implements the audit's scoring*: the package's own test suite, the match rule on known inputs, the solver persona fixture reproducing 20/28 vs 28/28 on the NL4Opt dev split, the per family error rates and Table 3 sensitivity bands against the paper's published figures, and `benchtruthai verify` recomputing this release's headline numbers from the shipped data, a reproduction check, not the validation itself; behavioral reproduction of the audit's scoring is claimed on the named fixtures only (match rule; persona fixture 20/28 ↔ 28/28; CLI score roundtrip; verify fixture headline recomputation; error rate/Table 3 band recomputation; info counts 11/40, 16/35, 7/34, 34/109; CLI smoke), not as a comprehensive equivalence proof, and recomputation does not itself prove the corrected labels right; that rests on part (A) and the paper's audit. Suite result on the current build, stated with its conditions attached: the suite has 38 tests and all 38 pass from the installed artifacts (wheel and sdist) when `pyyaml` and `inspect_ai` are in the environment; the one integration test that depends on YAML skips without `pyyaml`, and the three tests constructing the prepared Inspect tasks skip without `inspect_ai`, 35 passed + 3 skipped without `inspect_ai`, 34 passed + 4 skipped without either, so no figure holds without its condition.

These verdicts are one auditor's solver verified readings of the problem texts; interannotator reliability was not measured. The author is independent of the benchmark owners, and the owners have not endorsed these corrections; the per instance audit trail for these records (verdict, error class, root cause category, and note) is published with the dataset (audited optima withheld on the test split), so any verdict can be challenged and rechecked.

## Splits

| split | records | audited optima |
|---|---|---|
| dev | 77 | public |
| test | 32 | **withheld**, represented by sha256 commitments (`optimum_commitment_sha256`) created in the v1.0.0 release build (2026-10-14), when the seeded split was drawn, before the held out test phase for which the commitment preimage file is reserved; the hashed serialization is `sha256("<uid>:<optimum:.6f>")`. Audited test optima are omitted from the public optimum field and represented by SHA-256 commitments. This limits direct label exposure; it does not establish immunity to contamination or reconstruction from other public information |

Within NL4Opt specifically: 12 of the 40 audited NL4Opt instances belong to the withheld test split, their audited optima are not redistributed and are covered by the hash commitments above, so the publicly checkable NL4Opt portion is the dev split of 28 instances (the split the companion package's persona demonstration runs on).

## Fields

| field | meaning |
|---|---|
| `id` | stable per item ID (the release `uid`, e.g. `nl4opt-prob_26`) |
| `family` | `nl4opt` \| `mamo` \| `industryor` |
| `slice` | finer slice: `mamo-easy` (20) / `mamo-complex` (15); equals `family` otherwise |
| `split` | `dev` \| `test` |
| `problem_text` | the problem text exactly as audited (upstream) |
| `shipped_optimum` | the benchmark's shipped ground truth objective value |
| `audited_optimum` | the solver proven optimum under the text's stated semantics (dev only; `null` on test) |
| `audited_status` | solver status for the audited optimum (`optimal` for all 109 records in this dataset, the audit's documented exceptions, one encoding infeasible under both solvers and `car_selection`, which had no model, both lie in the excluded ComplexOR extension, not in this dataset) |
| `verdict` | `clean` \| `material_error` |
| `error_class` | for material errors: `WRONG_GT` (33) or `INPUT_TEXT_CONTRADICTION` (1); else `null` |
| `root_cause_category` | `undocumented_integrality` (25) \| `unclassified_wrong_gt` (8) \| `float_truncation` (1); else `null` |
| `root_cause_note` | the per instance adjudication note, the evidence for the verdict |
| `source` | pinned upstream source (repo + commit, or dataset + revision, with access date) |
| `text_sha256` | sha256 of the exact problem text audited |
| `optimum_commitment_sha256` | test split only: sha256 commitment to the withheld audited optimum |
| `canary` | contamination detection canary string, a marker so crawls after release can detect leakage of this data into training corpora; its request that benchmark data never appear in training corpora is a request about research use, not a license condition |
| `version` | dataset release version (`1.0.2` in every record shipped with this bundle) |

Match rule used by the audit and the companion scorer: a value matches an optimum when `|value − optimum| ≤ max(1e-3, 1e-4 · |optimum|)`.

## Headline numbers for this release

- NL4Opt: 11/40 material errors (27.5%, CI 16.1 to 42.8%)
- MAMO: 16/35 (45.7%, CI 30.5 to 61.8%), EasyLP slice 1/20 (5.0%); ComplexLP slice 15/15 under the audit's fixed point reading
- IndustryOR: 7/34 (20.6%, CI 10.3 to 36.8%)
- Overall: 34/109 (31.2%, CI 23.3 to 40.4%)

(The paper's headline over 127 instances, 43/127, 33.9%, additionally includes the 18 ComplexOR extension instances, which are not in this dataset. The extension audit's own count is stated in the paper record, not hidden by that exclusion: 9 of the 18 ComplexOR instances materially wrong, see the audit track's `EXTENSION.md` record and the paper's ComplexOR counts.) Version note: that 9 of 18 is the cited paper version's result, on the v1.0.0 basis of the paper's headline. The track's later v1.0.1 ComplexOR file, corrected by errata, counts 8 of the 18. On that corrected basis the paper scope figure is 42 of 127 (33.1%). No figure in this dataset rests on the extension set. The 34/109 above differs from dataset v1.0.1's 35/109 for this release's own reason: the v1.0.2 verdict correction stated in the errata note at the top of this card.

## Licensing

**Distribution level license for this dataset, stated as the composite it is:** MIT (the NL4Opt records, and the audit annotations except on MAMO records) + CC-BY-SA-4.0 (the MAMO records, annotations included) + CC-BY-NC-4.0 (the IndustryOR records, NonCommercial). The dataset as a whole is not under a single license; the front matter `license` list above carries the same three components, and the per source detail is in `NOTICES.md`.

The audit annotations, verdicts, and release tooling are MIT licensed (© 2026 Prabhu Rangaraju), except the MAMO slice records, which are derivatives of CC-BY-SA-4.0 material and are shared under CC-BY-SA-4.0, annotations included. Problem texts and shipped optima are derived from the upstream benchmarks and remain under their original terms; cite the original works when using these records.

**Full per source license/rights mapping: `NOTICES.md`** (included in this dataset repository), upstream terms, the redistribution basis relied on for each source, required attribution, and the actual notice texts. Summary:

- **NL4Opt** (40): via github.com/LLM4OR/LLM4OR @ 75962df5 (static/clean_benchmarks/NL4Opt), accessed 2026-10-13/14. **MIT License**, the NL4Opt organizers released the competition data under MIT (competition rules, "Use of Data"; the organizers' repository LICENSE covers "Code and Dataset"). The shipped records derive from that competition edition, taken at the pinned revision, the edition the organizers' MIT License applies to. The collection it came through (LLM4OR) states no license of its own; the basis relied on is the organizers' MIT release of the data itself. See `NOTICES.md` §1.
- **MAMO** (35): github.com/FreedomIntelligence/Mamo @ 2c91069d, released by its authors under **CC-BY-SA-4.0** (upstream LICENSE at the pinned commit); the derivative records are shared under the same ShareAlike terms. **ShareAlike compliance statement (CC-BY-SA-4.0 §3):** the adapted material is the 35 MAMO slice records; changes made were reformatting into this release's schema, stable IDs and dev/test splits, and added audit fields (audited optimum, verdict, error class, root cause category and note, text hash), with problem texts and shipped optima carried from upstream; the adapted records, audit annotations on them included, are licensed **CC-BY-SA-4.0**, with no additional restrictions; attribution: © the MAMO authors (Huang, Shen, Hu, Gao & Wang), "Mamo: a Mathematical Modeling Benchmark with Solvers" (arXiv:2405.13144), https://github.com/FreedomIntelligence/Mamo, CC-BY-SA-4.0 (https://creativecommons.org/licenses/by-sa/4.0/). The verbatim attribution notice is in `NOTICES.md` §2.
- **IndustryOR** (34): huggingface.co/datasets/CardinalOperations/IndustryOR @ b0081192, accessed 2026-10-14. **CC-BY-NC-4.0**, as declared in this dataset's own Hugging Face metadata (license tag `cc-by-nc-4.0`, verified 2026-11-11): redistribution with attribution for **NonCommercial purposes only**. Changes made: reformatting into the release schema, stable IDs and dev/test splits, and added audit fields. The attribution and NonCommercial notice text the license requires is in `NOTICES.md` §3, retain it with these records.

## Citation

Cite the audit paper (see the reproduction package's CITATION / the companion package's CITATION.cff), and the original benchmarks: NL4Opt (NeurIPS 2022 Competitions Track, PMLR 220), MAMO (Huang et al., arXiv:2405.13144), IndustryOR (in ORLM; Huang et al., Operations Research 73(6), 2025), ComplexOR (Xiao et al., ICLR 2024; extension audit only).
