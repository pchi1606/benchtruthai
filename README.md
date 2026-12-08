# benchtruthai

**Author:** Prabhu Rangaraju · **License (composite, distribution level):** MIT (code, tooling, the NL4Opt records, and audit annotations except on MAMO records) · CC-BY-SA-4.0 (the MAMO records, annotations included) · CC-BY-NC-4.0 (the IndustryOR records, NonCommercial), the distribution as a whole is under this composite, not a single license; see "Data provenance and licensing" below and `NOTICES.md`

**Bundle form:** open source scoring software (the author's code and tooling, under MIT) plus a mixed license dataset (per source terms in `NOTICES.md`; the IndustryOR slice is CC-BY-NC-4.0, noncommercial). The bundle as a whole is not under a single license; do not describe it as simply "open source."

Score optimization modeling predictions against **solver audited ground truth**, and measure how much the answer changes when the ground truth is corrected.

Try it in the browser first: a live demo is at https://huggingface.co/spaces/prabhuranga/benchtruthai. Browse the audited items, filter by benchmark and by verdict, and open any item to see its published key and the audit's correction.

`benchtruthai` packages the cleaned release of the benchmark ground truth audit in Rangaraju (2026), *"A Third of the Ground Truth Is Wrong: A 127-Instance Audit of Optimization-Modeling Benchmarks"* ([paper + reproduction package](https://github.com/pchi1606/benchmark-ground-truth-audit)). Manuscript status: the audit is publicly posted as a preprint on GitHub (preprint and reproduction package, 2026). A journal manuscript has been retargeted to JAIR; it has not been published in a journal. Release status of this bundle's own artifacts: `benchtruthai` v0.1.1 was published on 2026-11-27 on PyPI, as a GitHub release, and as a Hugging Face dataset: [PyPI](https://pypi.org/project/benchtruthai/0.1.1/), [GitHub](https://github.com/pchi1606/benchtruthai), and [Hugging Face](https://huggingface.co/datasets/prabhuranga/benchtruthai). (The audit's own preprint and reproduction package, at the link above, are separate artifacts and are already public.)

## What the audit found

The audit evaluated the benchmark answers against formulations derived from the text and solver results, recording proven optima where available and separately documenting infeasibility and cases with no encoding that a solver can run, under a fixed point semantics (the text as written is the fixed point) and a frozen verdict taxonomy.

- **127 instances audited** across NL4Opt, MAMO, IndustryOR, and ComplexOR: **43 of 127 shipped answers materially wrong (33.9%)** on the paper's v1.0.0 basis (42 of 127, 33.1%, on the corrected basis; the next bullet states both bases). The most common root cause is undocumented integrality: the text describes a continuous problem and the shipped answer is the integer optimum.
- **This package ships the main audit release of 109 instances** (NL4Opt 40, MAMO 35, IndustryOR 34): 34 of the 109 shipped answers are materially wrong (31.2%, Wilson 95% CI 23.3 to 40.4%). The 18 ComplexOR instances are extension audit only and are not redistributed here. The exclusion reconciles exactly on the paper's v1.0.0 basis: the 18 excluded instances include 9 the extension audit found materially wrong, so the paper's headline is this release's 34 plus 9, that is, 43 of 127. The extension audit's own result is stated in the paper record, **9 of the 18 ComplexOR instances materially wrong** (the audit track's `EXTENSION.md` record; the paper's ComplexOR counts). This bundle's figures are the main audit's. The extension set's figures live in the paper record, cited here rather than silently absorbed into or subtracted from this release's counts. One version note on the 9 of 18 figure: it is the cited paper version's result, on the v1.0.0 basis. The audit track's later v1.0.1 ComplexOR file, corrected by errata, counts 8 of the 18. On that corrected basis the paper scope figure is 42 of 127 (33.1%). No bundled figure rests on the extension set. This release's own count changed for a separate reason: dataset v1.0.2 corrects one main audit verdict (industryor-30; see the Dataset section below and the changelog), so the count is 34 of 109 where dataset v1.0.1 counted 35 of 109.
- The release of 109 instances is split 77 dev / 32 test. Audited optima are public for the dev split; test split optima are withheld under published sha256 commitments.

These are one auditor's solver verified readings of the problem texts; interannotator reliability was not measured. For the records in this release, the per instance audit trail (the verdict, the error class, the root cause category, and the per instance root cause note) is published with each record, so any verdict can be challenged and rechecked; the audited optima for the test split are withheld (see "Dataset" below). The author is independent of the benchmark owners; these corrections are his audit's findings, and nothing here implies that the benchmark owners endorse them.

## What this package is (and is not)

`benchtruthai` is an implementation and access contribution: it puts the audit's corrected labels, its scorer, and its analysis of score sensitivity into the two forms other researchers consume, an installable package with a CLI, and a dataset with a stable ID for every item. The scorer packaged here applies the audit's match rule (stated at the end of this section) to predicted optima; it is a packaging of that rule, not the frozen verdict comparator script in the paper track's interrater protocol package (item A3 below). The supporting evidence is stated in two explicitly separated groups, because the two groups support different claims, and because a freeze or a hash proves a file's identity, not its validity.

**(A) Evidence behind the audit's verdicts**, all recorded in the paper track (the paper's §4.3 and the track's frozen reliability record, `second-audit/NUMBERS-2026-11-04.md`):

1. A **blind second pass**, tested *the audit verdicts' test retest reliability* (design in the paper's §3 and §4.3 and in the track's frozen reliability record). How the 91 of the 127 were selected: the second pass reencoded 90 instances, 34 of the 35 error verdicts of the main audit, 38 matched clean verdicts (numerically first, matched by family: NL4Opt 11, MAMO-Easy 19, IndustryOR 8), and all 18 hosted ComplexOR instances (a census of that set), and the 91st instance, `industryor-5` (the one error verdict of the main audit that was not reencoded), was flagged again from its text alone and has no second pass encoding, so its pair is a text level agreement. The sample is therefore deliberately enriched with error cases by design (44 of the 91 carried a first pass error verdict), and the 36 verdicts it does not cover, all clean, rest on the first pass alone. What "blind" meant operationally: each of the 90 reencoded instances was reencoded from its problem text alone, with solver access, without access to the first pass's models or optima, under the frozen taxonomy and tolerance, each model instantiated from the second pass's own reading of the text, and the second pass verdicts were computed mechanically from its optima; every disagreement was then adjudicated by the author himself. The blindness covered the models and optima, not the selection. The strata were fixed by the first audit's verdicts and were also the reencoding's batches. For the 72 reencoded main audit instances, an instance's first audit verdict class was therefore knowable at reencoding. (The 73rd main audit pair, `industryor-5`, is the text level agreement above and involved no reencoding.) The blindness is procedural rather than personal: the second pass was the author's own, so memory of the first pass cannot be excluded. Agreement over the 91 second pass verdicts is **92.3% (Cohen's κ = 0.845)**, computed on the raw paired verdicts **before adjudication** (the adjudication that followed is the paper's §4.3). The compared categories are the frozen binary verdicts, `material_error` vs `clean`, and the contingency counts are: both passes `material_error` 38; first pass `material_error`, second pass `clean` 6; first pass `clean`, second pass `material_error` 1; both `clean` 46, so κ is recomputable from this statement alone. The 91 pairs include the one text level agreement (`industryor-5`, which has no second pass encoding); the full per instance selection and results manifest is [`second-pass-manifest.csv`](second-pass-manifest.csv). That is an **intrarater (test retest)** figure, expressly **not** independent rater validation: the second pass was the author's own, not an independent rater's.

2. A **second solver cross check**, tested *the audit's error encodings against an independent solver* (the encodings solved with HiGHS against the SCIP originals): The cross check covered the 44 original error cases. 43 had checkable encodings: 42 agreed on optimal objective value and one on infeasibility. car_selection had no model to solve and was recorded as not applicable. "Agreed" in the track record's own terms: the 42 value agreements returned the same optimal objective value under both solvers (maximum difference 2.9e-11), and the one status agreement was infeasible under both solvers. Scope of this check, stated plainly: agreement shows the *encodings* are solver consistent, two independent solvers extract the same result from the same encoding; it does not by itself validate that an encoding faithfully interprets the original problem statement. That reading is the audit's own (item 1 above and the paper's method).

3. **Synthetic checks of the frozen verdict comparator**, tested *the paper track's comparator script, not this package*: the frozen verdict scoring script deposited with the paper track's interrater package (`separate-work-2026-11-08/inter-rater/score.py`, sha256 `c9a522f373fde3673e7a7541630b2b5ea8828fca8c5bc15ded287515d0a74c78`, as recorded in that package's `PREREGISTRATION.sha256`; hash verified again against the file 2026-11-11) was validated on synthetic inputs before use, an identity input reproduces κ = 1 with an empty disagreement list, and a seeded perturbation with 6 flips reproduces exactly the expected disagreement set (self test outputs deposited alongside it). These checks exercised the comparator the paper track used to score raters' verdicts; `score.py` is a different program from this package's scorer, and the checks say nothing about this package, the package's own evidence is group (B).

None of the checks in group (A) is an independent rater validation, and no independent rater figure exists or is claimed: a protocol for one (v1.0, frozen 2026-11-08, in the same interrater package, blind packet P001 to P127, an independent rater and adjudicator) is preregistered but **has not been run**.

**(B) Evidence that this package implements the audit's scoring**, this bundle's own test suite, run against the *installed* package; each test exercises the shipped scorer/CLI against known inputs with expected outputs:

- `test_match_rule_is_the_papers`, the packaged `matches()` implements the paper's match rule on known value pairs, including the absolute floor for small optima, and `None` / nonfinite predictions never match and never raise.
- `test_personas_on_public_dev_split`, `score_predictions` on the 28 NL4Opt dev records reproduces the paper's Table 2 restriction exactly: the audited optimum persona scores (20 shipped, 28 audited), the shipped optimum persona (28, 20), with exactly 8 verdict flips.
- `test_cli_score_roundtrip`, the CLI `score` command on the same fixture prints the 20/28 vs 28/28 split.
- `test_verify_headline_numbers`, `benchtruthai verify` (the packaged `run_checks`) recomputes the release's headline numbers from the shipped data, 109 records, 34 material errors, the per family error rates and Wilson intervals, error class and root cause counts, and the 77/32 dev/test split, with zero failures.
- `test_error_rates_match_the_paper` and `test_bands_reproduce_paper_table3`, the per family error rates and the sensitivity bands reproduce the paper's published figures (Table 3 values to within 0.05 points).
- `test_cli_info_reports_release_counts` and `test_cli_smoke`, the CLI `info` command prints the release's per family counts (11/40, 16/35, 7/34, 34/109), and `info` / `verify` / `personas` all run clean from the installed artifact.
- `test_inspect_integration.py`, the prepared Inspect integration (in `integrations/inspect/`) scores with this package's own code: its tests that need no framework check answer extraction, the sample specs, and the per sample scoring core against `score_predictions` on the same persona fixture (20/28 vs 28/28, 8 flips), and the three tests that build the Inspect tasks and drive its scorer run when `inspect_ai` is installed and skip cleanly when it is not.

Group (B) is a reproduction check. It shows the packaging implements the audit's scoring and numbers faithfully; it is not itself the validation of the audit, which is group (A)'s subject. Its scope, stated plainly: behavioral reproduction of the audit's scoring is claimed on the named fixtures only, the match rule on known value pairs; the persona fixture (20/28 shipped labels vs 28/28 corrected labels); the CLI score roundtrip on that fixture; the verify fixture headline recomputation; the per family error rate and Table 3 band recomputation; the CLI info counts (11/40, 16/35, 7/34, 34/109); and the CLI smoke runs. That claim is not a comprehensive equivalence proof over all possible inputs, and recomputation does not itself prove the corrected labels right; the labels' correctness rests on group (A) and the paper's audit. It is not a new benchmark, not a new audit, and not a solver: it does not rerun the SCIP audit (that required encoding each instance by hand; see the paper's method section). The match rule is the paper's: a predicted value matches an optimum when `|predicted − optimum| ≤ max(1e-3, 1e-4 · |optimum|)`.

## Install

From PyPI:

```bash
pip install benchtruthai        # zero dependencies; bundles the dataset as corrected by the audit (dataset release v1.0.2; this package is v0.1.1)
```

## Quickstart

Score a model's predictions (JSONL, one `{"uid": ..., "predicted_optimum": ...}` per line) against both ground truths. A file with one record:

```bash
echo '{"uid": "nl4opt-prob_26", "predicted_optimum": 6.276596}' > predictions.jsonl
benchtruthai score predictions.jsonl
```

```
predictions scored: 1
against shipped ground truth: 0/1 = 0.0%
against audited ground truth (dev split, optima public): 1/1 = 100.0%
verdict flips between the two ground truths: 1 (nl4opt-prob_26)
```

(`nl4opt-prob_26` is one of the corrected records: its audited optimum scores as wrong against the shipped ground truth and right against the audited one.) A fuller run, a predictor that returns the audited optima on all 28 NL4Opt dev instances:

```bash
python3 - <<'EOF'
import json
from benchtruthai import load_records

with open("predictions.jsonl", "w") as f:
    for r in load_records(family="nl4opt", split="dev"):
        f.write(json.dumps({"uid": r.uid, "predicted_optimum": r.audited_optimum}) + "\n")
EOF
benchtruthai score predictions.jsonl
```

```
predictions scored: 28
against shipped ground truth: 20/28 = 71.4%
against audited ground truth (dev split, optima public): 28/28 = 100.0%
verdict flips between the two ground truths: 8 (nl4opt-prob_19, nl4opt-prob_24, …)
```

(Measured output for the example above using the bundled dataset v1.0.2; only the displayed flip list is abbreviated. The counts shown are expected for this exact example. Scores for your own prediction file may differ.)

Predictions for test split instances are scored against the shipped ground truth only. The audited test optima are withheld, so the audited truth line covers exactly the records whose audited optima are public (the dev split, or the dev records in your file).

Other commands:

```bash
benchtruthai info       # dataset summary and error rates per family
benchtruthai verify     # recheck the release's headline numbers from the shipped data
benchtruthai personas   # the paper's solver persona demonstration, on the public dev split
benchtruthai bands published_results.csv   # sensitivity bands for published accuracies
```

Python API:

```python
from benchtruthai import load_records, score_predictions

records = load_records(family="nl4opt", split="dev")
print(len(records))  # 28, the NL4Opt dev records, whose audited optima are public

# score_predictions takes a plain dict mapping uid -> predicted_optimum
# (a number; a None prediction counts as incorrect). One complete record:
report = score_predictions({"nl4opt-prob_26": 6.276596})
print(report.summary())
```

`score_predictions` returns a `ScoreReport` (exported from the package) with counts for both ground truths (`shipped_correct/shipped_scored`, `cleaned_correct/cleaned_scored`), `shipped_accuracy` / `cleaned_accuracy` properties, the list of `flips` (uids whose verdict changes between the two ground truths), and `summary()`.

## Input contracts

The commands take exactly these inputs, nothing looser:

- **`benchtruthai score FILE`**, FILE is JSONL: one JSON object per line with keys `uid` (string; must be a uid in the release, an unknown uid aborts with an error, never a silent skip) and `predicted_optimum` (a number, or `null`; a missing or `null` prediction counts as incorrect). Blank lines are ignored.
- **`benchtruthai bands FILE.csv`**, a CSV with header row `method,benchmark,published_accuracy` (the bundled example carries an optional fourth column, `source`, which the computation ignores). `benchmark` must be one of `NL4Opt`, `MAMO`, `MAMO-Easy`, `MAMO-Complex`, `IndustryOR`; `published_accuracy` is a plain number in percent, e.g. `92.6`.
- **Python API**, `score_predictions` takes a plain `dict` mapping uid → predicted optimum (number or `None`); unknown uids raise `KeyError`.

## How much do the corrections move published scores?

For the published results analyzed here, we did not locate public per instance predictions in the reviewed artifacts, so an exact rescore of a published method is not possible from those artifacts. On a fixed evaluation set, if the shipped and corrected reference answers differ on a fraction e of instances, each such instance can change at most one correctness verdict, giving |corrected accuracy − shipped label accuracy| ≤ 100e percentage points. benchtruthai bands applies the audited slice's error rate to a supplied published accuracy: the central band uses the point estimate, and the conservative band uses the Wilson 95% upper bound, with endpoints clipped to [0, 100]. These are sensitivity scenarios, not corrected scores. For published accuracies measured on evaluation sets other than the audited slice, interpreting these bands as bounds requires assuming that the audited error rate applies to that evaluation set; this audit does not establish that assumption. No published method is rescored, no endpoint is a corrected accuracy, and the bands establish neither per instance behavior nor changes in method rankings.

**Band inputs, disclosed exactly:** each row contributes one published accuracy `A` (percent, from the CSV) and names a benchmark slice. That row's `e` is the audited material error rate of the named slice computed from this release's 109 records, NL4Opt `e` = 11/40; MAMO-Easy `e` = 1/20; pooled MAMO `e` = 16/35; MAMO-Complex `e` = 15/15; IndustryOR `e` = 7/34. The central band is `A ± 100e` (with `A` in percent and `e` a fraction); the conservative band is `A ± 100e_hi`, where `e_hi` is the Wilson 95% upper bound on `e`. The bands take no other inputs, in particular not any method's per instance predictions, none of which were located in the reviewed artifacts for the published results analyzed here.

| Method | Benchmark | Published | Sensitivity band (bounds) | Conservative band (bounds) |
|---|---|---|---|---|
| Autoformulator | NL4Opt | 92.6% | [65.1, 100] | [49.8, 100] |
| ORLM-Llama3-8B | NL4Opt | 85.7% | [58.2, 100] | [42.9, 100] |
| Chain-of-Experts | NL4Opt | 64.2% | [36.7, 91.7] | [21.4, 100] |
| GPT-4-turbo | MAMO-Easy | 88.19% | [83.2, 93.2] | [64.6, 100] |

(Paper Table 3, reproduced by the `bands` command on the repository's `examples/published_results.csv`, clone the repo for that file, or run `benchtruthai bands path/to/your.csv` on a CSV in the input contract format above. Band figures are percentage points, `A ± 100e` with `A` in percent and `e` a fraction. The bands are nominal/illustrative, not inferential: they assume the audited error rate generalizes to the published evaluation splits, which the audit sample does not establish.)

One rate deserves an explicit note: the GPT-4-turbo row uses the **MAMO-Easy slice** rate, e = 1/20 = 5.0%, because the published number is an EasyLP number. The pooled MAMO rate (16/35 = 45.7%) would be misleading here, the ComplexLP slice's audited optima are uniformly undocumented integer optima under the audit's fixed point reading, a different failure mode from the EasyLP slice the published score measures.

The `personas` command demonstrates the flip mechanics concretely on the checkable dev split: two constructed solver personas whose answers score 71.4% or 100% on the 28 public NL4Opt dev instances depending only on which ground truth scores them. The two personas are the paper's (Table 2): Persona A answers the audited optimum, faithful to the text, on every instance; Persona B answers the shipped optimum on every instance. **Which 28:** the paper scores the personas on all 40 audited NL4Opt instances; the 28 scored here are exactly the NL4Opt dev split, the 28 of those 40 whose audited optima are public. The other 12 are the NL4Opt test split, whose audited optima are withheld under sha256 commitments, so the package's run is precisely the publicly checkable restriction of the paper's demonstration on 40 instances, no other selection is applied. On all 40 NL4Opt instances (including withheld optima) the paper's Table 2 swing is ±27.5 points. The personas are illustrations of the bound, not measurements of any published method. Read the demonstration for exactly what it is: it shows **the effect of the label corrections on scores**, the same answers, two ground truths. It is not independent validation of this scorer. What backs the audit's verdicts is group (A) in "What this package is (and is not)" above, the author's blind second pass over 91 instances (92.3% agreement, κ = 0.845, an intrarater test retest figure), the cross check of the audit's 44 original error cases with HiGHS against SCIP (43 had checkable encodings and all 43 agreed, 42 on the same optimal objective value, maximum difference 2.9e-11, and 1 infeasible under both solvers; `car_selection` had no model to solve again and is recorded as not applicable), and the synthetic self tests of the frozen verdict comparator (identity and seeded perturbation inputs, in `separate-work-2026-11-08/inter-rater/`), the last of which tested the paper track's comparator script, not this package. What shows this package implements the audit's scoring is group (B) there, behavioral reproduction claimed on the named fixtures only (the match rule; this persona fixture; the CLI score roundtrip; the verify fixture headline recomputation; the error rate and Table 3 band recomputation; the CLI info counts; the CLI smoke runs), a reproduction check, not the validation itself and not a comprehensive equivalence proof. An independent interrater study is preregistered in the same package but has not been run, and no independent rater figure is claimed.

## Dataset

Also prepared in this repository (`hf/`) for the bundle's Hugging Face Datasets mirror. The mirror is uploaded as part of the bundle release, not before it: one record per instance with a stable ID, the shipped and audited optima, the verdict, error class, root cause category and note (the adjudication evidence), the pinned upstream source, and the split. Field definitions and licensing are in the dataset card (`hf/README.md`).

**Dataset version:** cleaned release v1.0.2. Dataset v1.0.2 differs from v1.0.1 in one record and in the embedded `version` field, which reads 1.0.2 in every v1.0.2 record. The changed record is industryor-30: an independent reaudit on 2026-11-27 found the audit's verdict on that instance wrong and the benchmark's shipped answer right (the audited value read the problem table's nutrient contents as per 100 g, a basis the text nowhere states), so the record now carries the clean verdict and the shipped value as its audited optimum, with the correction stated in its root cause note. No other verdict, label, optimum field, or commitment changed. Dataset v1.0.1 differs from v1.0.0 in five test split records' root cause notes, which in v1.0.0 stated the recomputed value the release withholds; v1.0.1 states the verdict and root cause without the value; its embedded `version` field reads 1.0.1 in every v1.0.1 record (1.0.0 in v1.0.0), and no verdict, label, optimum field, or commitment changed in that step either.

**Withheld NL4Opt optima, stated at the entry point:** of the 40 audited NL4Opt instances in this dataset, 12 belong to the withheld test split, their audited optima are not redistributed; each such record carries only its sha256 commitment (`optimum_commitment_sha256`, also bundled in `test_commitments_public.json`). The publicly checkable NL4Opt portion is therefore the 28 instance dev split, the same 28 the persona demonstration above runs on.

**Correction ledger traceability:** every shipped instance's correction is traceable per instance. Each record's stable ID (`uid`, e.g. `nl4opt-prob_26`) is the same ID used in the paper's audit record, and the record itself carries the verdict, the error class, the root cause category, the per instance root cause note (the adjudication rationale; for the five test split records described in the v1.0.1 erratum, recomputed numerical values have been removed from the notes), the pinned upstream `source` the instance derives from, and the `text_sha256` of the exact problem text audited. Every verdict is traceable to a stable record ID, the audited text, source revision, and per instance adjudication note. Dev records also expose audited optima. Test optima remain withheld under commitments; full numerical verification of those values is not available from this dataset alone.

## Data provenance and licensing

The MIT license covers the new material in this package (code, audit annotations, release tooling), with one exception: the MAMO slice records are derivatives of CC-BY-SA-4.0 material and are shared under CC-BY-SA-4.0, annotations included. So while the code is MIT, the package distribution as a whole contains CC-BY-SA-4.0 material, and downstream redistribution of the MAMO records must honor ShareAlike. Problem texts and shipped optima are derived from the upstream benchmarks and remain under their original terms; cite the original works when using the records.

**The full per source license/rights mapping is in [`NOTICES.md`](NOTICES.md)**, upstream terms, the redistribution basis relied on for each source, required attribution, and the actual notice texts, including the MAMO ShareAlike compliance statement. `NOTICES.md` ships with the bundle (repository root, the source distribution, and the Hugging Face mirror). Summary:

| Suite | Source (pinned) | Terms basis |
|---|---|---|
| NL4Opt (40) | github.com/LLM4OR/LLM4OR @ 75962df5, accessed 2026-10-13/14 | **MIT License.** The NL4Opt organizers released the competition data under MIT (competition rules, "Use of Data"; the organizers' repository LICENSE covers "Code and Dataset"). The shipped records derive from that competition edition, taken at the pinned revision, the edition the organizers' MIT License applies to. The records were drawn via the LLM4OR collection, which states no license of its own, the basis relied on is the organizers' MIT release of the data itself. See `NOTICES.md` §1. |
| MAMO (35) | github.com/FreedomIntelligence/Mamo @ 2c91069d | **CC-BY-SA-4.0** (upstream LICENSE at the pinned commit). The derivative records are shared under the same ShareAlike terms; attribution and the ShareAlike compliance statement are in `NOTICES.md` §2. |
| IndustryOR (34) | huggingface.co/datasets/CardinalOperations/IndustryOR @ b0081192, accessed 2026-10-14 | **CC-BY-NC-4.0**, as declared in the dataset's own Hugging Face metadata (license tag `cc-by-nc-4.0`, verified 2026-11-11). Redistribution with attribution for **NonCommercial purposes only**; attribution and the NonCommercial notice are in `NOTICES.md` §3. (These terms govern the IndustryOR records wherever they appear.) |

Each record's `source` field carries the same pin.

## Contamination note

Every record carries a canary string: a contamination detection marker, so crawls after release can be grepped for leakage of this data into training corpora. The canary's accompanying request, that the data never appear in training corpora, is a request about research use, not an added license condition. The release practice follows the contamination resistant release checklist described in the paper. Test split audited optima are withheld (committed under sha256 in the bundled `test_commitments_public.json`). The commitments were created in the v1.0.0 release build (2026-10-14, the build recorded in the audit track's run log), when the deterministic seeded split (seed 42, stratified by family) was drawn: that is, before the held out test phase for which the commitment preimage file (`test_commitments.json`) is reserved; the record documents no separate commitment event beyond the release build. The canonical serialization hashed is `sha256("<uid>:<optimum:.6f>")`, the record's uid, a colon, and the audited optimum rendered with exactly six decimal places. Audited test optima are omitted from the public optimum field and represented by SHA-256 commitments. This limits direct label exposure; it does not establish immunity to contamination or reconstruction from other public information.

## About the author

Prabhu Rangaraju is a data scientist (since 2014) and an independent researcher in AI evaluation. This package is the installable form of his ground truth audit of optimization modeling benchmarks, publicly posted as a preprint on GitHub (journal manuscript retargeted to JAIR; it has not been published in a journal).

## Citation

If you use this package or the dataset as corrected by the audit, please cite the audit paper (also in `CITATION.cff`):

```bibtex
@misc{rangaraju2026groundtruth,
  author = {Prabhu Rangaraju},
  title = {A Third of the Ground Truth Is Wrong: A 127-Instance Audit of
           Optimization-Modeling Benchmarks},
  year = {2026},
}
```

Benchmarks audited: NL4Opt (NeurIPS 2022 Competitions Track, PMLR 220), MAMO (Huang et al., arXiv:2405.13144), IndustryOR (in ORLM; Huang et al., Operations Research 73(6), 2025), ComplexOR (Xiao et al., ICLR 2024; extension audit only).

## Validation

The test suite checks the release's headline numbers against the shipped data, reproduces the paper's Tables 2 (dev split restriction) and 3 from the bundled data, and exercises the scorer and CLI; behavioral reproduction of the audit's scoring is claimed on the named fixtures only (see group (B) above), not as a comprehensive equivalence proof. That suite is group (B) of the two part evidence statement in "What this package is (and is not)" above; group (A) there is the evidence behind the audit's verdicts themselves. The suite is run against the *installed* package in a clean environment before release; see the release process in the repository's reproduction package (`verify.py` / `reproduce.sh` there check the same numbers without this package). Current result on this build, stated with its conditions attached: **the suite has 38 tests, and all 38 pass from the installed artifacts** (wheel and sdist, each installed into a fresh environment) when both optional test dependencies are present. Two groups of tests are conditioned on optional dependencies: the one integration test that depends on YAML (`test_yaml_files_parse`) requires `pyyaml`, and the three tests that construct the prepared Inspect tasks and drive its scorer require `inspect_ai`; each skips cleanly when its dependency is absent. Without `inspect_ai` the same run reports 35 passed + 3 skipped, and without either dependency 34 passed + 4 skipped, so no figure may be quoted without its condition.

## Releasing

Releases are published from GitHub with trusted publishing. Each release carries provenance attestations that link the published files back to the source and the build. The next version will be the first release published this way.
