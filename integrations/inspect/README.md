# Inspect (inspect_ai) tasks for benchtruthai: PREPARED, NOT SUBMITTED

**Status:** prepared contribution, kept in this repository. Submitting it
(an Inspect Evals listing, or any upstream contribution) is an outward
act that happens only on the author's explicit go, after the bundle
release. Nothing in this directory has been sent anywhere. This is a
community integration written against the Inspect AI framework's
public API. It is **not** an evaluation endorsed by AISI, and being
listed anywhere would not make it one.

## What it is

Inspect tasks, `benchtruthai` (all families) plus per family
`benchtruthai_nl4opt`, `benchtruthai_mamo`, `benchtruthai_industryor`,
that evaluate a model on the benchtruthai dataset as corrected by the audit and report
three metrics per run:

- `audited_accuracy`, accuracy against the solver audited optima;
- `shipped_accuracy`, accuracy against the benchmarks' shipped optima;
- `flip_count`, how many samples' verdicts differ between the two.

Reporting both accuracies is the point: the gap between them is exactly
the ground truth effect the audit measures, visible inside the tool
researchers already use to run evaluations.

## Design choices (and their limits)

- **Reuse, not reimplementation:** `benchtruthai_task.py` imports the
  `benchtruthai` package and scores with its own code,
  `benchtruthai.matches` per sample, `benchtruthai.score_predictions`
  for reports over a whole set of samples. (The lm-evaluation-harness integration in the
  sibling directory reimplements the match rule inline because
  harness tasks cannot depend on this package; this one can and does.)
- **Split:** scored runs default to the release's **dev** split, the
  only split whose audited optima are public. Test split optima are
  withheld under sha256 commitments; on `split="test"` the scorer
  reports accuracy against the shipped ground truth only, and `audited_accuracy` /
  `flip_count` cover no samples.
- **Answer extraction:** the prompt asks for `Final answer: <value>`;
  `extract_answer` takes the last number in the generation. This is
  brittle by nature (a stray number after the answer line breaks it)
  and is stated here rather than hidden. Scores therefore measure the
  model's answer *as extracted*, and a parsing failure counts as an
  incorrect answer under both ground truths.
- **Score shape:** the scorer returns a dict value
  `{"audited": 0/1, "shipped": 0/1}` per sample (the `audited` entry is
  omitted on the test split), with the sample's uid and extracted
  prediction in the score metadata, so a run's log can be
  aggregated again with `benchtruthai.score_predictions` to reproduce the
  package's canonical report.
- **Dataset source:** samples are built in process from
  `benchtruthai.load_records` (the bundled v1.0.3 release), no network
  access and no Hugging Face download when the tasks are built.

## Running it

Prerequisites: this repository's package importable, and Inspect AI
installed (`pip install inspect_ai`).

```bash
cd integrations/inspect
inspect eval benchtruthai_task.py@benchtruthai_nl4opt --model openai/gpt-4o-mini
inspect eval benchtruthai_task.py@benchtruthai --model anthropic/claude-sonnet-4-5
inspect eval benchtruthai_task.py@benchtruthai --model mockllm/model  # smoke test, no API key
```

(Model identifiers are the user's choice; nothing here has been run
in full against a live model by the author. The scoring path is
verified by the fixture and the test suite below, and the live model
run remains the user's step, exactly as with the sibling lm-eval
integration.)

## Fixture (no model needed)

`fixture_outputs.jsonl` holds canned completions for the 28 NL4Opt dev
records under the audit paper's two solver personas, one answering
the audited optimum for every instance, one answering the shipped
optimum. `python run_fixture.py` pushes them through the integration's
extraction + scoring core and cross checks the aggregate against
`benchtruthai.score_predictions`: 20/28 vs 28/28 (shipped vs audited)
for the audited persona, the mirror image for the shipped persona, 8
verdict flips either way. That is the paper's Table 2 demonstration
restricted to the publicly checkable dev split. It shows the *effect
of the label corrections on scores*; it is not a validation of this
scorer, whose correctness rests on the package's own evidence (see the
bundle README's evidence statement in two parts).

## Tests

`tests/test_inspect_integration.py` in the bundle root: the
tests that need no framework (extraction, prompt, sample specs, scoring core,
fixture agreement with the package) always run; the tests that build
the Inspect dataset/tasks and drive the scorer skip cleanly when
`inspect_ai` is not installed, just as the bundle's YAML dependent test
runs only when PyYAML is present.

## License fit

This integration's code is the author's, under MIT (the bundle's
`LICENSE`). It reads the bundle's mixed license dataset at runtime
(per source terms in the bundle's `NOTICES.md`; the IndustryOR slice
is CC-BY-NC-4.0, noncommercial). Running the IndustryOR task over
that slice inherits those terms, as does any redistribution of the
outputs that reproduce the records. Inspect AI itself is a separate
project under its own license; this directory does not redistribute it.
