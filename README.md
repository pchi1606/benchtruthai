# benchtruthai

Score optimization modeling predictions against solver audited ground truth. Then measure how much the answer changes when the audited ground truth is used.

- GitHub: https://github.com/pchi1606/benchtruthai
- Demo: https://benchtruthai-demo.streamlit.app/
- PyPI: https://pypi.org/project/benchtruthai/

## What it does

Correction Dec 24, 2026, following review by the IndustryOR team, as reclassified Dec 25, 2026: composite 13 of 109 (5 core confirmed errors, 1 disputed industryor-23 counted only as adjudication dependent, and 7 silent integrality cases, where the text does not say whether the variables must be whole numbers, so those rows are unresolved and not confirmed errors), 21 specification gaps, 1 withdrawn, strict-text sensitivity 35 (13 composite + 21 specification gaps + 1 withdrawn; every record that flags under the problem text alone, ignoring maintainer intent; not a count of confirmed errors). Family composite counts: NL4Opt 11 of 40 composite, MAMO 1 of 35 composite, IndustryOR 1 of 34 composite, disputed only (0 confirmed errors, 6 specification gaps, 1 withdrawn, 26 held up). Dataset cleaned release v1.0.5, package 0.1.6. This is a documentation only release. The data, counts, and scorer are unchanged from 0.1.5. The linked demo is pinned to benchtruthai 0.1.5 on dataset v1.0.5, which carries the same counts.

Reclassification Dec 25, 2026 (author decision; dataset v1.0.5): six NL4Opt records (nl4opt-prob_3, nl4opt-prob_17, nl4opt-prob_19, nl4opt-prob_24, nl4opt-prob_36, nl4opt-prob_47) move from core confirmed errors to silent integrality unresolved, because their problem texts do not declare an LP and do not state whether the variables must be whole numbers; the former notes claiming the text declared an LP were wrong and are removed. Those rows are unresolved, not confirmed errors. industryor-11 moves from held up (clean) to specification gap by author decision, pending maintainer confirmation: the text declares a linear programming model maximizing weekly profit and also lists goal targets, and the shipped answer 3867 is a whole unit goal programming value, not the LP optimum (about 4273) and not the whole unit maximum profit, so which reading the shipped answer encodes is not settled by the text alone; the shipped answer stands as the scoring key and it is not a confirmed error. Its audit_stratum value specification_gap_confirmed is the shared stratum name for specification gaps and does not mean the IndustryOR team confirmed this row. The blind second pass had flagged this row material_error against the shipped value. Composite is unchanged at 13 of 109 (5 core, 1 disputed, 7 silent integrality); NL4Opt confirmed errors fall from 10 to 4 (11 of 40 composite unchanged); IndustryOR stays 0 confirmed errors with 6 specification gaps, 1 withdrawn, and 26 held up. Specification gaps total 21, so strict-text sensitivity is 35 (13 composite + 21 specification gaps + 1 withdrawn). No optimum, problem text, split, or commitment changed.

Historical paper basis, superseded for this release by the Dec 24 correction above: benchtruthai ships the cleaned release of a 127 instance audit of optimization modeling benchmarks (NL4Opt, MAMO, IndustryOR, ComplexOR). On the paper basis, the paper (v1.0.0) found 43 of 127 shipped answers that did not hold up when solved again, or 33.9%. After corrections, the paper basis count is 42 of 127, or 33.1%.

On the current record basis, after the Dec 2026 team replies, this release carries 109 instances (NL4Opt 40, MAMO 35, IndustryOR 34) and 13 of the 109 shipped answers are in the revised composite (5 core confirmed errors, 1 disputed, 7 silent integrality cases where the text does not say whether the variables must be whole numbers; 11.9%, 95% Wilson confidence interval 7.1 to 19.3%), with 21 specification gaps and 1 withdrawn flag reported separately. The family composite split is NL4Opt 11 of 40 composite, MAMO 1 of 35 composite, and IndustryOR 1 of 34 composite, disputed only, with 0 confirmed IndustryOR errors. The MAMO Diet records carry a specification gap: the whole unit restriction was left implicit in the text, and the shipped answers are the intended whole unit optima, so those records are not counted as answers that need a second look. The 18 ComplexOR instances come from a separate extension audit and are not included here.

Historical record update note, Dec 10, 2026, superseded by the Dec 24, 2026 correction above; counts in this paragraph are not current claims. Letters sent on Dec 8, 2026 drew a MAMO team reply on Dec 8, 2026 and an IndustryOR team reply on Dec 9, 2026. The MAMO team confirms the Diet design stated above and confirms a genuine specification conflict on Easy_LP ID 3. The IndustryOR team reviewed the seven flagged instances and sent a rebuild report on those seven. Readings split on some modeling assumptions, so the exchange is not presented here as confirmation of the audit values. The flag on industryor-15 is withdrawn. The audit value of 141 holds only if every used tool must be repaired. The team reading gives 134 or 168. The shipped answer is 168. Scoring against 168 is a stated limitation, since 134 is also text consistent, and a flip on that record is never counted as a model error in scorer tallies. The dated maintainer response record ships inside the package and states what each team said, in paraphrase. Bridge arithmetic, stated as a reconciliation and not as independent verification: 42 of 127 on the paper corrected basis, less 8 ComplexOR instances outside the shipped set (derived by subtraction), less 15 Diet records, less 1 instance 15 withdrawal, equals 18 of 109 on the Dec 10 record basis (superseded Dec 24; not a current claim), revised Dec 24 to 13 of 109 (5 IndustryOR flags to specification gaps, industryor-23 to disputed).

The release splits 77 dev and 32 test. Audited optima are public for the dev split. Test split optima are withheld under sha256 commitments (one test note, industryor-3, states its audit value in prose), so test items can only be scored against the shipped answers. The dataset is cleaned release v1.0.5.

The package also ships the audit scorer, a command line tool, and a sensitivity band tool. The scorer applies the audit match rule: a prediction matches when its error is no larger than 0.001 or 0.0001 times the size of the optimum, whichever is bigger. The band tool shows how much a published accuracy might change if the audited composite rate for that row's benchmark family (NL4Opt 11/40, MAMO 1/35, IndustryOR 1/34 disputed only; pooled composite 13/109, decomposed above) held for its evaluation set. Each row uses its own family's rate, not the pooled rate (the shipped MAMO-Easy row uses the 1/20 MAMO-Easy slice rate). Band inputs are live from the shipped data on the current record basis. These bands are scenarios, not audited scores. The package does not rescore any published method.

The tests check the headline numbers on the current record basis and reproduce the paper tables from frozen paper basis inputs where a test names that basis. Tests pass on the installed package when the optional test dependencies are present.

## Main features

- Audited labels for 109 benchmark instances (composite 13/109; IndustryOR 0 confirmed errors), with per instance audit fields (verdict, error class, cause of the error) on every record and an adjudication note where one is recorded (clean rows may have an empty or null note; a dated placement appended in a note governs over any earlier reading note in it)
- A scorer that reports accuracy against both the shipped and the audited ground truth, and lists the verdict flips between them
- A verify command that recomputes the release headline numbers from the shipped data (it does not check audit_stratum assignments)
- A personas command that shows the Table 2 swing on the public dev split
- A bands command that turns a published accuracy into a sensitivity band from the audited composite rate for that row's benchmark family (pooled composite 13/109, decomposed above)
- A dated maintainer response record inside the package, stating what the MAMO team and the IndustryOR team said in Dec 2026
- Zero runtime dependencies; the dataset ships inside the package

## Installation

```bash
pip install benchtruthai
```

Requires Python 3.9 or later.

## Usage

Score a predictions file (JSONL, one `{"uid": ..., "predicted_optimum": ...}` per line) against both ground truths:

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

Other commands:

```bash
benchtruthai info       # dataset summary and error rates per family
benchtruthai verify     # recheck the release headline numbers from the shipped data
benchtruthai personas   # the paper Table 2 demonstration, on the public dev split
benchtruthai bands published_results.csv   # sensitivity bands for published accuracies
```

Python API:

```python
from benchtruthai import load_records, score_predictions

records = load_records(family="nl4opt", split="dev")
print(len(records))  # 28, the NL4Opt dev records, whose audited optima are public

report = score_predictions({"nl4opt-prob_26": 6.276596})
print(report.summary())
```

## Links

- GitHub: https://github.com/pchi1606/benchtruthai
- Demo: https://benchtruthai-demo.streamlit.app/
- Audit paper and reproduction package: https://github.com/pchi1606/benchmark-ground-truth-audit
- PyPI: https://pypi.org/project/benchtruthai/

## License

Composite distribution license. The code and tooling are MIT. The MAMO dataset records are CC-BY-SA-4.0, annotations included. The IndustryOR dataset records are CC-BY-NC-4.0, for noncommercial use only. The distribution as a whole is under this composite, not a single license. The full per source mapping is in NOTICES.md.

## Releasing

Releases are published straight from GitHub using PyPI trusted publishing. Each release carries provenance attestations that link the published files back to the source and the build. The latest release was published this way.
