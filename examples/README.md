# Worked example: what the corrections do to published scores

Two demonstrations, both run against the bundled release (v1.0.5).
Dataset v1.0.5 records the Dec 2026 team replies, the Dec 24,
2026 correction, and the Dec 25, 2026 reclassification: the 15 MAMO Diet records are specification gaps,
industryor-15 is withdrawn, IndustryOR has 0 confirmed errors with
1 disputed composite instance, and the shipped set composite is
13 of 109 (5 core confirmed errors, 1 disputed, and 7 silent
integrality cases where the text does not say whether the variables
must be whole numbers) on the current record basis. The
embedded version field reads 1.0.5 in every v1.0.5 record. Earlier
steps are stated in the changelog. Reclassification Dec 25, 2026 (author decision; dataset v1.0.5): six NL4Opt records (nl4opt-prob_3, nl4opt-prob_17, nl4opt-prob_19, nl4opt-prob_24, nl4opt-prob_36, nl4opt-prob_47) move from core confirmed errors to silent integrality unresolved, because their problem texts do not declare an LP and do not state whether the variables must be whole numbers; the former notes claiming the text declared an LP were wrong and are removed. Those rows are unresolved, not confirmed errors. industryor-11 moves from held up (clean) to specification gap by author decision, pending maintainer confirmation: the text declares a linear programming model maximizing weekly profit and also lists goal targets, and the shipped answer 3867 is a whole unit goal programming value, not the LP optimum (about 4273) and not the whole unit maximum profit, so which reading the shipped answer encodes is not settled by the text alone; the shipped answer stands as the scoring key and it is not a confirmed error. Its audit_stratum value specification_gap_confirmed is the shared stratum name for specification gaps and does not mean the IndustryOR team confirmed this row. The blind second pass had flagged this row material_error against the shipped value. Composite is unchanged at 13 of 109 (5 core, 1 disputed, 7 silent integrality); NL4Opt confirmed errors fall from 10 to 4 (11 of 40 composite unchanged); IndustryOR stays 0 confirmed errors with 6 specification gaps, 1 withdrawn, and 26 held up. Specification gaps total 21, so strict-text sensitivity is 35 (13 composite + 21 specification gaps + 1 withdrawn). No optimum, problem text, split, or commitment changed. No
published method's answers were measured: for the published results
analyzed here, we did not locate public per instance predictions in
the reviewed artifacts, so no exact rescore of a named method has been
implemented from public artifacts. What follows is (1) an exact rescore
of two *constructed* predictors on the publicly checkable dev split,
and (2) the paper's analytic sensitivity bands applied to published
accuracy numbers.

## 1. Exact rescore: shipped vs audited ground truth (dev split)

`benchtruthai personas` builds two deterministic predictors on the 28
NL4Opt dev instances whose audited optima are public:

- **Persona A** returns the audited optimum on every instance (for silent integrality rows that is an audit reading the text does not settle).
- **Persona B** returns the benchmark's shipped optimum on every instance.

```console
$ benchtruthai personas
Solver personas on the 28 NL4Opt dev instances (audited optima public):
  A (answers the audited optimum; silent integrality rows are audit readings the text does not settle): shipped GT 20/28 = 71.4%, audited GT 28/28 = 100.0%
  B (answers the shipped optimum):                shipped GT 28/28 = 100.0%, audited GT 20/28 = 71.4%
  8 of 28 verdicts flip with the ground truth (28.6 points on this subset).
```

The same answers score 71.4% or 100% depending only on which ground
truth scores them. In the paper (Table 2), the same demonstration over
all 40 NL4Opt instances, including the 12 whose optima are withheld,
gives 72.5% vs 100%: a swing of ±27.5 points. The 8 flipping dev instances
here are exactly the dev split subset of the paper's 11 flipping
instances; the other 3 are among the withheld test records, so the
table on all 40 cannot be recomputed from public data. The personas are
constructed illustrations of the bound below, not measurements of any
real method.

To rescore your own model's predictions the same way, write them as
JSONL (`{"uid": ..., "predicted_optimum": ...}`) and run
`benchtruthai score predictions.jsonl`.

Scope of this demonstration, stated plainly: it demonstrates **the
effect of the label corrections on scores**, the same answers under
two ground truths. It is not independent validation of the scorer.
The supporting evidence comes in two separated groups (stated in full
in the dataset README, "Validation, in two separated parts", and the package README, "What it does"): **(A) the
evidence behind the audit's verdicts**. The blind second pass in the audit, stated on the earlier verdict set before the Dec 2026 record update,
covered 91 of the 127 instances. Its selection was 34 of the 35 error
verdicts of the main audit, reencoded; 38 matched clean verdicts (matched by family),
matched by family (selection order not claimed numeric), reencoded; and all 18 ComplexOR
instances, reencoded. The one remaining error verdict,
`industryor-5`, was flagged again from its text alone, with no second
pass encoding. The accounting is exact: the main audit contributes 73
of the 91 pairs (the 72 reencoded verdicts, 34 error and 38 clean,
plus the one text level agreement on `industryor-5`), and the 18
ComplexOR instances make up the rest. "Blind" meant reencoded from
the problem texts alone, without access to the first pass's models or
optima. The verdicts were computed mechanically from the second
pass's own optima. The blindness covered models and optima, not the
selection, and it is the same auditor own pass. Agreement was 92.3%,
κ = 0.845, an intrarater test retest figure. The (A) evidence also
includes the HiGHS against SCIP cross check of the audit's 44 original
error cases. Of those, 43 had checkable encodings and all 43 agreed:
42 on the same optimal objective value under both solvers, maximum
difference 2.9e-11, and 1 on the same feasibility status, infeasible
under both. `car_selection` had no model to solve again and is
recorded as not applicable. Agreement shows the encodings are solver
consistent, not that an encoding's reading of a problem statement is
faithful. The last (A) item is the frozen comparator script's
synthetic self tests (`score.py` in
`separate-work-2026-11-08/inter-rater/`, sha256 `c9a522f3…` as recorded
in `PREREGISTRATION.sha256` there). Those tests tested the paper
track's verdict comparator, a different program from this package's
scorer; and **(B) the evidence that this package implements the audit's
scoring**, the package's own test suite (the match rule on known
inputs, this persona fixture reproducing 20/28 vs 28/28, the headline
numbers) and `benchtruthai verify`, a reproduction check, not the
validation itself, behavioral reproduction of the audit's scoring is
claimed on the named fixtures only (match rule; persona fixture; CLI
score roundtrip; verify fixture headline recomputation; composite flag rate /
Table 3 band recomputation; info composite counts 11/40, 1/35, 1/34 disputed, 13/109;
CLI smoke); that is not a comprehensive equivalence proof,
and recomputation does not itself prove the corrected labels right. An independent interrater study is preregistered
in the same package but has not been run, and no independent rater
figure is claimed.

## 2. Sensitivity bands on published accuracies

These bands are a sensitivity (bounds) analysis, **not corrected
scores**: they bound how far a published accuracy could move under
the audited composite flag rate (which includes disputed and silent rows, not only confirmed errors). No published method is rescored, and no band
endpoint is a corrected accuracy for any method. Read as bounds on a
published number, they assume the audited slice's error rate applies
to the published evaluation set, an assumption this audit does not
establish (stated again at the end of this section).

`published_results.csv` holds four accuracy numbers as published by
their authors (sources in the file's `source` column; values as
tabulated in the audit paper's Table 3). `benchtruthai bands` applies
the paper's Section 5.3 bound: each ground truth that needs a second look can flip at most one
instance's verdict, so the accuracy faithful to the text lies within ±100e
points of the published number (accuracies in percent; e the audited
composite flag rate of that benchmark slice, as a fraction).

Band inputs, disclosed exactly: one published accuracy per CSV row,
plus that slice's audited composite flag rate `e` computed from the
release records on the current record basis (NL4Opt 11/40 composite;
MAMO-Easy 1/20 composite; the same inputs also give MAMO 1/35 composite and
IndustryOR 1/34 composite, disputed only, for rows that name those slices), the point estimate for
the central band, its Wilson 95% upper bound for the conservative
band. No per instance predictions are inputs; none were located in
the reviewed artifacts.

```console
$ benchtruthai bands published_results.csv
method                           benchmark    published     central band     conservative
Autoformulator                   NL4Opt          92.60%    [65.1, 100.0]    [49.8, 100.0]
ORLM-Llama3-8B                   NL4Opt          85.70%    [58.2, 100.0]    [42.9, 100.0]
Chain-of-Experts                 NL4Opt          64.20%    [36.7, 91.7]     [21.4, 100.0]
GPT-4-turbo                      MAMO-Easy       88.19%    [83.2, 93.2]     [64.6, 100.0]
```

These match the paper's Table 3 to within 0.05 points (the test
suite checks this: `test_bands_reproduce_paper_table3` compares the
computed bands with the published values at an absolute tolerance of
0.05 points, and `test_bands_example_reproduces_documented_table`
checks the rendered table against the values above). Reading: the published NL4Opt gap between Autoformulator
(92.6%) and ORLM (85.7%) is 6.9 points, far inside the band of ±27.5 points, so that ranking cannot be read as a ranking faithful to the text
without a rescore. The bands assume worst case alignment of method
errors with ground truth errors and that the audited composite flag rate
generalizes to the published evaluation splits (the audit sampled
instances in the order listed, not the published test splits, so this is
unverified). They are properties of the benchmarks, not verdicts on
any method.
