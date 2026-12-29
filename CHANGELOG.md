# Changelog

## 0.1.6 (2026-12-29): Documentation only

Documentation only release. The stale release status sentence in the README is corrected. The data, counts, and scorer are unchanged from 0.1.5. Dataset cleaned release v1.0.5. Composite 13 of 109 (5 core confirmed errors, 1 disputed, 7 silent integrality), with 21 specification gaps and 1 withdrawn. IndustryOR stays 0 confirmed errors.

## 0.1.5 (2026-12-24, updated 2026-12-25): IndustryOR correction and reclassification

Correction Dec 24, 2026, following review by the IndustryOR team, as reclassified Dec 25, 2026: composite 13 of 109 (5 core confirmed errors, 1 disputed industryor-23 counted only as adjudication dependent, and 7 silent integrality cases, where the text does not say whether the variables must be whole numbers, so those rows are unresolved and not confirmed errors), 21 specification gaps, 1 withdrawn, strict-text sensitivity 35 (13 composite + 21 specification gaps + 1 withdrawn; every record that flags under the problem text alone, ignoring maintainer intent; not a count of confirmed errors). Family composite counts: NL4Opt 11 of 40 composite, MAMO 1 of 35 composite, IndustryOR 1 of 34 composite, disputed only (0 confirmed errors, 6 specification gaps, 1 withdrawn, 26 held up). Dataset cleaned release v1.0.5, package 0.1.5. Former WRONG_GT labels for industryor-1, -5, -6, -23, -27, -31 removed: 1, 5, 6, 27, 31 specification gaps, 23 disputed, 15 withdrawn, 30 clean. audit_stratum added to every record. Historical entries below keep their dated counts. Demo headline count fixed to the composite strata (109, 13); disputed and silent rows show their audit stratum and are not labelled corrected. Stale demo screenshot removed pending a fresh 0.1.5 capture.

Reclassification Dec 25, 2026 (author decision; dataset v1.0.5): six NL4Opt records (nl4opt-prob_3, nl4opt-prob_17, nl4opt-prob_19, nl4opt-prob_24, nl4opt-prob_36, nl4opt-prob_47) move from core confirmed errors to silent integrality unresolved, because their problem texts do not declare an LP and do not state whether the variables must be whole numbers; the former notes claiming the text declared an LP were wrong and are removed. Those rows are unresolved, not confirmed errors. industryor-11 moves from held up (clean) to specification gap by author decision, pending maintainer confirmation: the text declares a linear programming model maximizing weekly profit and also lists goal targets, and the shipped answer 3867 is a whole unit goal programming value, not the LP optimum (about 4273) and not the whole unit maximum profit, so which reading the shipped answer encodes is not settled by the text alone; the shipped answer stands as the scoring key and it is not a confirmed error. Its audit_stratum value specification_gap_confirmed is the shared stratum name for specification gaps and does not mean the IndustryOR team confirmed this row. The blind second pass had flagged this row material_error against the shipped value. Composite is unchanged at 13 of 109 (5 core, 1 disputed, 7 silent integrality); NL4Opt confirmed errors fall from 10 to 4 (11 of 40 composite unchanged); IndustryOR stays 0 confirmed errors with 6 specification gaps, 1 withdrawn, and 26 held up. Specification gaps total 21, so strict-text sensitivity is 35 (13 composite + 21 specification gaps + 1 withdrawn). No optimum, problem text, split, or commitment changed. Dataset version bumped v1.0.4 to v1.0.5 for this change; the frozen v1.0.4 data was not edited in place. Package version stays 0.1.5 because that release has not been published yet.

## 0.1.4 (2026-12-10): Dec 2026 team replies recorded

Historical entry. Counts in this entry are superseded by the Dec 24, 2026 correction (composite 13/109; IndustryOR 0 confirmed errors) and are not current claims.

Dataset cleaned release v1.0.3. Letters sent on Dec 8, 2026 drew a
MAMO team reply on Dec 8, 2026 and an IndustryOR team reply on
Dec 9, 2026. This release records what each team confirmed. The
dated maintainer response record ships inside the package, in both
the source distribution and the wheel, and states the team
confirmations in paraphrase.

Counts, with bases. The old shipped set count was 34 of 109
(31.2%) on the dataset v1.0.2 basis. The new shipped set count is
18 of 109 (16.5%, Wilson 95% interval 10.7 to 24.6%) on the
then-current record basis (superseded Dec 24, 2026). The split is NL4Opt 11 of 40 (27.5%), MAMO
1 of 35 (2.9%, interval 0.5 to 14.5%), and IndustryOR 6 of 34
(17.6%, interval 8.3 to 33.5%). MAMO Complex_LP is 0 of 15
(interval 0.0 to 20.4%) and MAMO Easy_LP stays 1 of 20. The paper
basis is separate: 43 of 127 on the paper v1.0.0 basis and 42 of
127 on the corrected basis. Bridge arithmetic, stated as a
reconciliation: 42 less 8 ComplexOR instances outside the shipped
set (derived by subtraction) less 15 Diet records less 1
instance 15 withdrawal equals 18.

What changed:

- The 15 MAMO Diet records in Complex_LP leave the flagged count (historical wording superseded).
  The MAMO team confirms the family was designed and solved as
  whole unit food selection problems, with the whole unit
  restriction left implicit in the text. The shipped answers are
  the intended whole unit optima. Each record now carries the
  clean verdict, no error class, no root cause category, and a
  dated note. Dev audited optima now equal the shipped optima.
  The former dev audit values, which were the continuous
  relaxation values, were: mamo-complex-1 53.896475,
  mamo-complex-3 31.508772, mamo-complex-4 19.705179,
  mamo-complex-6 24.035088, mamo-complex-7 12.333333,
  mamo-complex-8 9.7, mamo-complex-9 17.833333,
  mamo-complex-10 8.272727, mamo-complex-12 48.163347,
  mamo-complex-13 25.356522, mamo-complex-15 39.797423.
- Four test split commitments were recomputed from the shipped
  optima under the documented serialization, for mamo-complex-2,
  mamo-complex-5, mamo-complex-11, and mamo-complex-14. The file
  keeps 32 entries. Commitments hash the current scoring key; for test specification gap rows (including industryor-1 and industryor-27, flagged as errors in 0.1.4) that key is the shipped optimum, so those commitments were replaced when the rows became specification gaps. The
  superseded hashes were:
  mamo-complex-2 c42a94ca08e314d96be28e3b7a7e023cd802df680d20197041105f37c2817a47;
  mamo-complex-5 73428724e745a42739c09962a45ef85b88a6eb7c4f6ff04383e863ebff7d1ef7;
  mamo-complex-11 09569f26a5617dabb858f43b7dcef6e0f58ae61101252b5f6bfd818d1652b3fa;
  mamo-complex-14 c3ea1584161729461872317f7dc8e3db23b0b29c8d3af667c5b084273233aed2.
  No former test value is stated here.
- The industryor-15 flag is withdrawn. The audit value 141 holds
  only under repair required for every used tool. The IndustryOR
  team reading allows a used tool to be left unrepaired and gives
  134 or 168. The shipped answer is 168, and the audited optimum
  now reads 168. Scoring against 168 is a stated limitation,
  since 134 is also text consistent. A flip on this record is
  never counted as a model error in scorer tallies, and the
  scorer carries a named exclusion list for that rule.
- Reading notes were added for industryor-5 (no minimum portion
  stated; 1 gram floor 18.956571, 10 gram floor 18.6943, no floor
  limit 18.985714), industryor-6 (whole units 10755, divisible
  output 10750), and industryor-31 (whole pieces 1190.41,
  divisible output 1190.566502). Reading notes were added for
  industryor-1, industryor-23, and industryor-27 in the form the
  withholding rule allows. Those flags stand.
- A reading note was restored for industryor-3. Its audit record
  uses fractional headcounts. The audit value is 10350000 and the
  shipped answer is 10349920, a difference of 80, under 0.001
  percent of the value and inside the audit tolerance of 0.01
  percent, so the verdict stands as clean. This states plainly
  what the reply of Dec 9, 2026 said would be noted.
- The mamo-easy-3 note now states the MAMO team confirmation of a
  genuine specification conflict. The shipped answer is 168, the
  audit value is 34, and the alternate reading gives 20. The
  verdict stays in the count.
- Error classes on the current basis are WRONG_GT 17 and
  INPUT_TEXT_CONTRADICTION 1. Root causes are
  undocumented_integrality 10, unclassified_wrong_gt 7, and
  float_truncation 1. The split stays 77 dev and 32 test.
- Every record embedded version field reads 1.0.3. The data file
  is cleaned_release_v1.0.3.jsonl.
- License holder and citation author now read benchtruthai
  maintainers. Author name and handle mentions were removed from
  prose and metadata, apart from permitted link targets. Every
  mention of the removed deposit service was deleted.
- The demo link now points to the Streamlit demo. Band inputs
  are live from the shipped data on the then-current record basis (superseded Dec 24, 2026).
  Paper basis band inputs stay frozen in the tests that name
  that basis.

## 0.1.1 (2026-11-27): one verdict corrected

Historical entry. Counts in this entry are superseded by the Dec 24, 2026 correction (composite 13/109; IndustryOR 0 confirmed errors) and are not current claims.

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

Historical entry. Counts in this entry are superseded by the Dec 24, 2026 correction (composite 13/109; IndustryOR 0 confirmed errors) and are not current claims.

First release. The scorer, the command line interface, and the bundled
dataset (cleaned release v1.0.1): 109 instances from NL4Opt, MAMO, and
IndustryOR with shipped optima, audited optima on the dev split,
verdicts, and the per instance audit trail.
