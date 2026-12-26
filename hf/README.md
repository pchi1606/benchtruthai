---
language:
  - en
license:
  - mit
  - cc-by-sa-4.0
  - cc-by-nc-4.0
license_link: "https://huggingface.co/datasets/prabhuranga/benchtruthai/blob/main/NOTICES.md"
pretty_name: "benchtruthai, solver audited ground truth for optimization modeling benchmarks (NL4Opt / MAMO / IndustryOR), cleaned release v1.0.5"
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

Correction Dec 24, 2026, following review by the IndustryOR team, as reclassified Dec 25, 2026: composite 13 of 109 (5 core confirmed errors, 1 disputed industryor-23 counted only as adjudication dependent, and 7 silent integrality cases, where the text does not say whether the variables must be whole numbers, so those rows are unresolved and not confirmed errors), 21 specification gaps, 1 withdrawn, strict-text sensitivity 35 (13 composite + 21 specification gaps + 1 withdrawn; every record that flags under the problem text alone, ignoring maintainer intent; not a count of confirmed errors). Family composite counts: NL4Opt 11 of 40 composite, MAMO 1 of 35 composite, IndustryOR 1 of 34 composite, disputed only (0 confirmed errors, 6 specification gaps, 1 withdrawn, 26 held up). Dataset cleaned release v1.0.5, package 0.1.5.

Reclassification Dec 25, 2026 (author decision; dataset v1.0.5): six NL4Opt records (nl4opt-prob_3, nl4opt-prob_17, nl4opt-prob_19, nl4opt-prob_24, nl4opt-prob_36, nl4opt-prob_47) move from core confirmed errors to silent integrality unresolved, because their problem texts do not declare an LP and do not state whether the variables must be whole numbers; the former notes claiming the text declared an LP were wrong and are removed. Those rows are unresolved, not confirmed errors. industryor-11 moves from held up (clean) to specification gap by author decision, pending maintainer confirmation: the text declares a linear programming model maximizing weekly profit and also lists goal targets, and the shipped answer 3867 is a whole unit goal programming value, not the LP optimum (about 4273) and not the whole unit maximum profit, so which reading the shipped answer encodes is not settled by the text alone; the shipped answer stands as the scoring key and it is not a confirmed error. Its audit_stratum value specification_gap_confirmed is the shared stratum name for specification gaps and does not mean the IndustryOR team confirmed this row. The blind second pass had flagged this row material_error against the shipped value. Composite is unchanged at 13 of 109 (5 core, 1 disputed, 7 silent integrality); NL4Opt confirmed errors fall from 10 to 4 (11 of 40 composite unchanged); IndustryOR stays 0 confirmed errors with 6 specification gaps, 1 withdrawn, and 26 held up. Specification gaps total 21, so strict-text sensitivity is 35 (13 composite + 21 specification gaps + 1 withdrawn). No optimum, problem text, split, or commitment changed.

# benchtruthai: audited ground truth for optimization modeling benchmarks

**Dataset version:** cleaned release v1.0.5 · **Paper:** *"A Third of the Ground Truth Is Wrong: A 127-Instance Audit of Optimization-Modeling Benchmarks"* ([reproduction package](https://github.com/pchi1606/benchmark-ground-truth-audit)) · **Companion package:** `benchtruthai` 0.1.5 (scorer and command line tool; PyPI release and demo deployment not yet verified live for 0.1.5, linked pages may still show the prior version; no live demo claimed)

**Dataset record update (v1.0.3):** Historical v1.0.3 note: the 15 MAMO Diet records and industryor-15 moved from material_error, shipped set count 34 of 109 to 18 of 109 on the Dec 10 basis, superseded Dec 24 by 13 of 109 composite above. The embedded `version` field reads 1.0.5 in every v1.0.5 record. The dated maintainer response record ships inside the companion package.

**Dataset errata (v1.0.2):** Dataset v1.0.2 differs from v1.0.1 in one record and in the embedded `version` field, which reads 1.0.2 in every v1.0.2 record. The changed record is industryor-30: an independent reaudit on 2026-11-27 found the audit's materially wrong verdict on that instance to be the audit's own error (the audited value read the problem table's nutrient contents as per 100 g, a basis the text nowhere states), so the record now carries the clean verdict and the shipped value as its audited optimum, with the correction stated in its root cause note. No other verdict, label, optimum field, or commitment changed.

**Dataset errata (v1.0.1):** Dataset v1.0.1 differs from v1.0.0 in five test split records' root cause notes, which in v1.0.0 stated the recomputed value the release withholds; v1.0.1 states the verdict and root cause without the value. The only other difference is the embedded `version` field, which reads 1.0.1 in every v1.0.1 record (1.0.0 in v1.0.0). No verdict, label, optimum field, or commitment changed.

Manuscript status: the audit is publicly posted as a preprint on GitHub (preprint and reproduction package, 2026). No journal publication is claimed. The companion `lm-evaluation-harness` task files in the bundle are a prepared contribution, **not submitted**. Release status: earlier versions of the companion `benchtruthai` package are published on PyPI. This card describes dataset cleaned release v1.0.5 for package 0.1.5; until that release is uploaded and verified, the PyPI page may still show the prior version.

**Bundle form:** the companion scoring software is open source (under MIT); this dataset is mixed license (per source terms in `NOTICES.md`; the IndustryOR slice is CC-BY-NC-4.0, noncommercial). The bundle as a whole is not under a single license.

## About this dataset

This dataset is the prepared dataset release of the ground truth audit of optimization modeling benchmarks (GitHub link above).

## Summary

The source audit evaluated the benchmark answers against formulations derived from the text and solver results, recording proven optima where available and separately documenting infeasibility and cases with no encoding that a solver can run. Across 127 audited instances (NL4Opt, MAMO, IndustryOR, ComplexOR), **historical paper basis, superseded for this dataset Dec 24, 2026: 43 of 127 shipped answers flagged on the paper's v1.0.0 basis (33.9%); 42 of 127 (33.1%) on the corrected paper basis**; on the v1.0.5 data the composite root_cause_category tally is undocumented_integrality 10, conflicting_inputs 1, fixed_charge_reading 1, float_truncation 1, else null (13 composite rows).

This dataset is the prepared subset selected for this bundle's release: **109 instances** (NL4Opt 40, MAMO 35, IndustryOR 34); **13 of the 109 shipped answers are in the revised composite on the current record basis (5 core, 1 disputed, 7 silent; 11.9%, Wilson 95% CI 7.1 to 19.3%)**, with 21 specification gaps and 1 withdrawn flag separate, and the family composite split NL4Opt 11 of 40 composite, MAMO 1 of 35 composite, and IndustryOR 1 of 34 composite, disputed only (0 confirmed errors). A silent integrality case is one where the text does not say whether the variables must be whole numbers; it is unresolved and not a confirmed error. The MAMO Diet records carry a specification gap: the whole unit restriction was left implicit in the text, and the shipped answers are the intended whole unit optima, so those records are not counted in the composite. The 18 ComplexOR instances are extension audit only and are not redistributed here. Every record carries the shipped optimum, the audited optimum (dev split), the verdict, and the per instance evidence behind the verdict.

**Correction ledger traceability:** every instance's correction is traceable per instance. The record's stable `uid` (carried in this dataset as the `id` field) is the same ID used in the paper's audit record, and the record carries its own evidence chain (verdict, error class, root cause category, the per instance `root_cause_note`, the pinned upstream `source`, and the `text_sha256` of the exact text audited). Every verdict is traceable to a stable record ID, the audited text, and source revision; 52 of 109 records also carry a per instance adjudication note and 57 carry none. Dev records also expose audited optima. Test optima remain withheld under commitments; full numerical verification of those values is not available from this dataset alone.

**Validation, in two separated parts.** (A) *Evidence behind the audit's verdicts* (paper track), stated on the earlier verdict set before the Dec 2026 record update: the blind second pass in the audit over 91 of the 127 instances. The sample was selected as 34 of the 35 error verdicts of the main audit, reencoded; 38 matched clean verdicts (matched by family; selection order is not claimed numeric), reencoded; and all 18 ComplexOR instances, reencoded; plus the one remaining error verdict (`industryor-5`), flagged again from its text alone with no second pass encoding. The sample is deliberately enriched with error cases, and the 36 verdicts it does not cover (all clean) rest on the first pass alone. "Blind" meant reencoded from the problem texts alone, with solver access, without access to the first pass's models or optima. The second pass verdicts were computed mechanically from its own optima. The blindness covered the models and optima, not the selection (the strata were fixed by the first audit's verdicts). It is procedural rather than personal, being the same auditor own pass. Agreement was 92.3% (κ = 0.845, an intrarater test retest figure, not an independent rater's). Both figures were computed on the raw paired verdicts before adjudication, over the binary verdict categories `material_error` vs `clean`, with contingency counts 38 both error, 6 first error only, 1 second error only, 46 both clean. The 91 pairs include the one text level agreement, `industryor-5`. A cross check covered the 44 original error cases with HiGHS against SCIP. Of the 43 with checkable encodings, 42 agreed on optimal objective value and one on infeasibility. `car_selection` had no model to solve and was recorded as not applicable. Agreement shows the encodings are solver consistent, not that an encoding's reading of a problem statement is faithful. Synthetic self tests of the paper track's frozen verdict comparator script (identity input → κ = 1 with an empty disagreement list; a seeded perturbation with 6 flips → exactly the expected disagreement set) are checks of that comparator program, not of the companion package. None of these is an independent rater validation, and no independent rater figure exists or is claimed. A protocol for one is preregistered but has not been run. (B) *Evidence that the companion package implements the audit's scoring*: the package's own test suite, the match rule on known inputs, the solver persona fixture reproducing 20/28 vs 28/28 on the NL4Opt dev split, the per family composite flag rates and Table 3 sensitivity bands against the paper's published figures, and `benchtruthai verify` recomputing this release's headline numbers from the shipped data, a reproduction check, not the validation itself; behavioral reproduction of the audit's scoring is claimed on the named fixtures only (match rule; persona fixture 20/28 ↔ 28/28; CLI score roundtrip; verify fixture headline recomputation; error rate/Table 3 band recomputation; info composite counts 11/40, 1/35, 1/34 disputed, 13/109; CLI smoke), not as a comprehensive equivalence proof, and recomputation does not itself prove the corrected labels right; that rests on part (A) and the paper's audit. Suite result on the current build, stated with its conditions attached: the suite passes when `pyyaml`, `inspect_ai`, and `hypothesis` are in the environment; the one integration test that depends on YAML skips without `pyyaml`, and the tests constructing the prepared Inspect tasks skip without `inspect_ai`. hypothesis, pyyaml and inspect_ai must be installed for the full suite; a run without hypothesis leaves test_release_properties incomplete and is not a full pass.

These verdicts are solver verified readings of the problem texts; interannotator reliability was not measured. The audit is independent of the benchmark owners, and the owners have not endorsed these corrections, apart from the team confirmations recorded in the dated maintainer response record; the per instance audit trail for these records (verdict, error class, root cause category, and note) is published with the dataset (audited optima withheld on the test split), so any verdict can be challenged and rechecked.

## Splits

| split | records | audited optima |
|---|---|---|
| dev | 77 | public |
| test | 32 | **withheld**, represented by sha256 commitments (`optimum_commitment_sha256`): each commitment hashes the current scoring key optimum for its row; for the six test specification gap rows (mamo-complex-2, mamo-complex-5, mamo-complex-11, mamo-complex-14, industryor-1, and industryor-27) that key is the shipped optimum, because the shipped value stands for specification gaps (see CHANGELOG); the hashed serialization is `sha256("<uid>:<optimum:.6f>")`. Audited test optima are omitted from the public optimum field and represented by SHA-256 commitments. This limits direct label exposure; it does not establish immunity to contamination or reconstruction from other public information |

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
| `audited_optimum` | scoring key optimum (dev only; null on test, where it is withheld under commitment): the audit-reading value for material error and silent integrality rows; for specification gap and withdrawn rows the shipped value remains the scoring key; clean rows likewise, except industryor-3 whose commitment hashes the audit value 10350000 against shipped 10349920 within tolerance and this field carries that key, in a few clean dev rows at fuller precision than the rounded shipped value; an alternate audit-reading value, where one is recorded, is stated in `root_cause_note`, not in this field; the disputed row is on the test split, so this field is null there |
| `audited_status` | solver status for the audited optimum (`optimal` for all 109 records in this dataset, the audit's documented exceptions, one encoding infeasible under both solvers and `car_selection`, which had no model, both lie in the excluded ComplexOR extension, not in this dataset) |
| `verdict` | `clean` \| `material_error` \| `adjudication_dependent` \| `specification_gap` \| `withdrawn` (74 / 5 / 8 / 21 / 1) |
| `audit_stratum` | `core` 5 \| `disputed_reading` 1 \| `silent_integrality_unresolved` 7 \| `specification_gap_confirmed` 21 \| `withdrawn` 1 \| `held_up` 74 |
| `error_class` | `WRONG_GT` 4 \| `INPUT_TEXT_CONTRADICTION` 1 (the 5 core material_error rows); adjudication-dependent, specification gap, withdrawn and clean rows carry null |
| `root_cause_category` | `undocumented_integrality` 10 \| `conflicting_inputs` 1 \| `fixed_charge_reading` 1 \| `float_truncation` 1; else null |
| `root_cause_note` | the per instance adjudication note where one is recorded (clean rows may carry an empty or null note); a note may contain an earlier reading note superseded by a dated placement appended in the same note, and the dated placement governs |
| `source` | pinned upstream source (repo + commit, or dataset + revision, with access date) |
| `text_sha256` | sha256 of the exact problem text audited |
| `optimum_commitment_sha256` | test split only: sha256 commitment to the withheld scoring key optimum (for specification gap rows, the shipped optimum) |
| `canary` | contamination detection canary string, a marker so crawls after release can detect leakage of this data into training corpora; its request that benchmark data never appear in training corpora is a request about research use, not a license condition |
| `version` | dataset release version (1.0.5 in every record shipped with this bundle) |

Match rule used by the audit and the companion scorer: a value matches an optimum when `|value − optimum| ≤ max(1e-3, 1e-4 · |optimum|)`.

## Headline numbers for this release

- NL4Opt: 11/40 composite (4 core confirmed errors + 7 silent integrality; 27.5%, CI 16.1 to 42.8%)
- MAMO: 1/35 composite (2.9%, CI 0.5 to 14.5%), EasyLP slice 1/20 composite (5.0%); ComplexLP slice 0/15 composite (0.0%, CI 0.0 to 20.4%) after the Diet design confirmation
- IndustryOR: 1/34 composite, disputed only (2.9%, CI 0.5 to 14.9%), 0 confirmed errors, 6 specification gaps, 1 withdrawn, 26 held up
- Overall: 13/109 composite (11.9%, CI 7.1 to 19.3%), 21 specification gaps, 1 withdrawn on the current record basis
- Strict-text sensitivity: 35 = 13 composite + 21 specification gaps + 1 withdrawn (text alone, ignoring maintainer intent; not confirmed errors).

(The paper headline over 127 instances, 43/127, 33.9%, on the paper v1.0.0 basis and 42/127, 33.1%, on the corrected basis, additionally includes the 18 ComplexOR extension instances, which are not in this dataset. Bridge arithmetic, stated as a reconciliation and not as independent verification: 42 less 8 ComplexOR instances outside the shipped set (derived by subtraction) less 15 Diet records less 1 instance 15 withdrawal equals 18 of 109 on the Dec 10 record basis (superseded Dec 24; not a current claim), revised Dec 24 to 13 of 109 (5 IndustryOR flags to specification gaps, industryor-23 to disputed). The old shipped set count was 34 of 109 on the dataset v1.0.2 basis (historical, superseded Dec 24, 2026).)

## Licensing

**Distribution level license for this dataset, stated as the composite it is:** MIT (the NL4Opt records, and the audit annotations except on MAMO records) + CC-BY-SA-4.0 (the MAMO records, annotations included) + CC-BY-NC-4.0 (the IndustryOR records, NonCommercial). The dataset as a whole is not under a single license; the front matter `license` list above carries the same three components, and the per source detail is in `NOTICES.md`.

The audit annotations, verdicts, and release tooling are MIT licensed (© 2026 benchtruthai maintainers), except the MAMO slice records, which are derivatives of CC-BY-SA-4.0 material and are shared under CC-BY-SA-4.0, annotations included. Problem texts and shipped optima are derived from the upstream benchmarks and remain under their original terms; cite the original works when using these records.

**Full per source license/rights mapping: `NOTICES.md`** (included in this dataset repository), upstream terms, the redistribution basis relied on for each source, required attribution, and the actual notice texts. Summary:

- **NL4Opt** (40): via github.com/LLM4OR/LLM4OR @ 75962df5 (static/clean_benchmarks/NL4Opt), accessed 2026-10-13/14. **MIT License**, the NL4Opt organizers released the competition data under MIT (competition rules, "Use of Data"; the organizers' repository LICENSE covers "Code and Dataset"). The shipped records derive from that competition edition, taken at the pinned revision, the edition the organizers' MIT License applies to. The collection it came through (LLM4OR) states no license of its own; the basis relied on is the organizers' MIT release of the data itself. See `NOTICES.md` Section 1.
- **MAMO** (35): github.com/FreedomIntelligence/Mamo @ 2c91069d, released by its authors under **CC-BY-SA-4.0** (upstream LICENSE at the pinned commit); the derivative records are shared under the same ShareAlike terms. **ShareAlike compliance statement (CC-BY-SA-4.0 Section 3):** the adapted material is the 35 MAMO slice records; changes made were reformatting into this release's schema, stable IDs and dev/test splits, and added audit fields (audited optimum, verdict, error class, root cause category and note, text hash), with problem texts and shipped optima carried from upstream; the adapted records, audit annotations on them included, are licensed **CC-BY-SA-4.0**, with no additional restrictions; attribution: © the MAMO authors (Huang, Shen, Hu, Gao & Wang), "Mamo: a Mathematical Modeling Benchmark with Solvers" (arXiv:2405.13144), https://github.com/FreedomIntelligence/Mamo, CC-BY-SA-4.0 (https://creativecommons.org/licenses/by-sa/4.0/). The verbatim attribution notice is in `NOTICES.md` Section 2.
- **IndustryOR** (34): huggingface.co/datasets/CardinalOperations/IndustryOR @ b0081192, accessed 2026-10-14. **CC-BY-NC-4.0**, as declared in this dataset's own Hugging Face metadata (license tag `cc-by-nc-4.0`, verified 2026-11-11): redistribution with attribution for **NonCommercial purposes only**. Changes made: reformatting into the release schema, stable IDs and dev/test splits, and added audit fields. The attribution and NonCommercial notice text the license requires is in `NOTICES.md` Section 3, retain it with these records.

## Citation

Cite the audit paper (see the reproduction package's CITATION / the companion package's CITATION.cff), and the original benchmarks: NL4Opt (NeurIPS 2022 Competitions Track, PMLR 220), MAMO (Huang et al., arXiv:2405.13144), IndustryOR (in ORLM; Huang et al., Operations Research 73(6), 2025), ComplexOR (Xiao et al., ICLR 2024; extension audit only).
