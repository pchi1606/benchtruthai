# lm-evaluation-harness tasks for benchtruthai: PREPARED, NOT SUBMITTED

**Status:** prepared contribution, kept in this repository. Submitting it
(a pull request to EleutherAI/lm-evaluation-harness) is an outward act
that happens only on the author's explicit go, after the bundle release.
Nothing in this directory has been sent anywhere.

## What it is

Three harness tasks, `benchtruthai_nl4opt`, `benchtruthai_mamo`,
`benchtruthai_industryor`, that evaluate a model on the benchtruthai
dataset as audited (Hugging Face: `prabhuranga/benchtruthai`, per family
configs) and report two scores per task:

- `optimum_match_audited`, accuracy against the solver audited optima;
- `optimum_match_shipped`, accuracy against the benchmarks' shipped optima.

Reporting both is the point: the gap between them is exactly the
ground truth effect the audit measures, visible inside the tool
researchers already use to rank models.

## Design choices (and their limits)

- **Split:** tasks evaluate on the release's **dev** split
  (`test_split: dev` in the YAMLs), the only split whose audited optima
  are public. Test split optima are withheld under sha256 commitments
  and cannot be scored against until the author reveals them.
- **Generation stop:** `until: []` is set in each task file. Leaving `until` out would let the harness insert its fewshot delimiter, a blank line, as the stop, which could cut off reasoning before the final answer line. The empty list keeps generation running to the model's own stop or the harness limit. This was checked against the harness task configuration code and guide; a live harness run is still owed before any submission.
- **Answer extraction:** the prompt asks for `Final answer: <value>`;
  `utils.extract_answer` takes the last number in the generation. This
  is brittle by nature (a stray number after the answer line breaks it)
  and is stated here rather than hidden.
- **Match rule:** the paper's, `|predicted − optimum| ≤ max(1e-3,
  1e-4·|optimum|)`, implemented inline in `utils.py` so the task has
  no dependency on the `benchtruthai` package. Agreement with the
  package's match function, `benchtruthai.scoring.matches` (reexported
  as `benchtruthai.matches`), is covered by the benchtruthai test suite:
  `test_utils_match_rule_agrees_with_package` in `tests/test_integration.py`
  compares `utils._matches` with `benchtruthai.matches` on six value pairs
  and asserts agreement on all six.
- **Prerequisite:** `dataset_path: prabhuranga/benchtruthai` resolves only
  once the Hugging Face mirror is published (a release step, on the
  author's go). Until then these files are a prepared draft, validated
  locally for YAML syntax and metric behavior, not run in full
  against a live harness install.

## Submission path (when authorized)

1. Fork EleutherAI/lm-evaluation-harness; add this directory's YAMLs +
   `utils.py` under `lm_eval/tasks/benchtruthai/` (plus a group YAML if
   the harness's current conventions require one).
2. Run `lm_eval --model hf --model_args pretrained=<a small open model>
   --tasks benchtruthai_nl4opt --limit 5` as a smoke test; record output.
3. Open the PR with the audit paper citation and the two metric
   rationale above; log the PR in the bundle's uptake log whatever its
   outcome (a merged task is framework integration, the most likely
   uptake mechanism; a declined PR is still a documented attempt).
