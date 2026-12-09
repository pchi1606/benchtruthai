# benchtruthai

Score optimization modeling predictions against solver audited ground truth. Then measure how much the answer changes when the ground truth is corrected.

![benchtruthai demo](https://raw.githubusercontent.com/pchi1606/benchtruthai/master/docs/images/benchtruthai-demo.png)

- GitHub: https://github.com/pchi1606/benchtruthai
- Demo: https://huggingface.co/spaces/prabhuranga/benchtruthai
- PyPI: https://pypi.org/project/benchtruthai/

## What it does

benchtruthai ships the cleaned release of a 127 instance audit of optimization modeling benchmarks (NL4Opt, MAMO, IndustryOR, ComplexOR). The paper (v1.0.0) found 43 of 127 shipped answers wrong, or 33.9%. After corrections, the count is 42 of 127, or 33.1%.

This release carries 109 instances (NL4Opt 40, MAMO 35, IndustryOR 34): 34 of the 109 shipped answers are wrong (31.2%, 95% Wilson confidence interval 23.3 to 40.4%). The 18 ComplexOR instances come from a separate extension audit and are not included here.

The release splits 77 dev and 32 test. Audited optima are public for the dev split. Test split optima are withheld under sha256 commitments, so test items can only be scored against the shipped answers. The dataset is cleaned release v1.0.2.

The package also ships the audit scorer, a command line tool, and a sensitivity band tool. The scorer applies the audit match rule: a prediction matches when its error is no larger than 0.001 or 0.0001 times the size of the optimum, whichever is bigger. The band tool shows how much a published accuracy might change if the audited error rate held for its evaluation set. These bands are scenarios, not corrected scores. The package does not rescore any published method.

The 38 tests check the headline numbers and reproduce Tables 2 and 3 of the paper from the bundled data. All pass on the installed package.

## Main features

- Corrected labels for 109 benchmark instances, with a per instance audit trail (verdict, error class, cause of the error, and note) on every record
- A scorer that reports accuracy against both the shipped and the audited ground truth, and lists the verdict flips between them
- A verify command that recomputes the release headline numbers from the shipped data
- A personas command that shows the Table 2 swing on the public dev split
- A bands command that turns a published accuracy into a sensitivity band from the audited error rate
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
- Demo: https://huggingface.co/spaces/prabhuranga/benchtruthai
- Audit paper and reproduction package: https://github.com/pchi1606/benchmark-ground-truth-audit
- PyPI: https://pypi.org/project/benchtruthai/

## License

Composite distribution license. The code and tooling are MIT. The MAMO dataset records are CC-BY-SA-4.0, annotations included. The IndustryOR dataset records are CC-BY-NC-4.0, for noncommercial use only. The distribution as a whole is under this composite, not a single license. The full per source mapping is in NOTICES.md.

## Releasing

Releases are published straight from GitHub using PyPI trusted publishing. Each release carries provenance attestations that link the published files back to the source and the build. The latest release was published this way.
