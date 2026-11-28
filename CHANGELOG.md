# Changelog

## 0.1.1 (2026-11-27): one verdict corrected

Dataset cleaned release v1.0.2. An independent reaudit of the shipped
dataset, run on 2026-11-27 with fresh encodings written from the problem
texts and a different solver (HiGHS; the original audit used SCIP),
checked every one of the 109 shipped verdicts. It confirmed 107 of the
109 verdicts after adjudication and reproduced 76 of the 77 public
audited optima. It found one verdict wrong: the audit's own.

The instance is industryor-30. Package 0.1.0, carrying dataset v1.0.1,
called the benchmark's shipped answer materially wrong and printed an
audited optimum of 3.24359 against the shipped 32.43589743589744. The
audited value reads the problem table's nutrient contents as per 100 g,
a basis the problem text nowhere states. Under every reading the text
supports, the shipped value is the optimum. The benchmark's answer was
right; the audit's verdict was the error.

What changed in this release:

- The industryor-30 record carries the clean verdict, the shipped value
  as its audited optimum, and the correction in its root cause note.
- The counts that rest on that verdict are restated from the corrected
  data: 34 of the 109 shipped answers are materially wrong (31.2%),
  IndustryOR 7 of 34, the error classes 33 WRONG_GT and 1
  INPUT_TEXT_CONTRADICTION, and the paper scope figures 43 of 127
  (33.9%) on the paper's v1.0.0 basis and 42 of 127 (33.1%) on the
  corrected basis.
- Every record's embedded version field reads 1.0.2. No other verdict,
  label, optimum field, or commitment changed, and no code behavior
  changed: the only code edits are the version strings, the dataset
  file name, and the expected counts in the packaged verifier and the
  test suite, which the corrected data now supplies.

One disagreement from the reaudit stands as shipped: industryor-23,
where the text permits both the audit's reading and the reaudit's, and
the audit's verdict stands under its reading. The reaudit's run record
is cited in the release record for this version.

## 0.1.0 (2026-11-25)

First release. The scorer, the command line interface, and the bundled
dataset (cleaned release v1.0.1): 109 instances from NL4Opt, MAMO, and
IndustryOR with shipped optima, audited optima on the dev split,
verdicts, and the per instance audit trail.
