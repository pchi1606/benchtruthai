# Maintainer response record

First dated Dec 10, 2026, with a Dec 24, 2026 correction at the
end. This record summarises, in our own words, what the MAMO team
and the IndustryOR team said in reply to letters sent on Dec 8,
2026, and what changed after the later IndustryOR team review.
The original messages and attachments are not reproduced. The
Dec 10 sections explain the count and note changes in benchtruthai
0.1.4, which carries dataset cleaned release v1.0.3; their counts
are historical and are superseded by the Dec 24 correction. No convention
field was added to each record in this release. The readings are
stated here and in the record notes instead.

## The Dec 8, 2026 letters

Letters sent on Dec 8, 2026 asked the MAMO team and the IndustryOR
team to review the flagged instances in the audit. Each letter said
that any reply, including disagreement, would be recorded. The
replies below are the answers that came back.

## MAMO team reply, Dec 8, 2026

The MAMO team reviewed the 35 audited MAMO records. Those records
cover Easy_LP IDs 1 to 20 and Complex_LP IDs 1 to 15.

The team confirms that the Diet family in Complex_LP was designed
and solved as whole unit food selection problems. The whole unit
restriction was left implicit in the text. The shipped answers are
the intended whole unit optima. The audit values match the
continuous relaxations. The team plans to state the whole unit
requirement explicitly in a future revision. This is a
specification gap in the problem text, not a set of wrong shipped
answers, so those records leave the wrong count in this release
and keep a dated note.

The team also confirms the Easy_LP ID 3 finding. The statement
carries a genuine specification conflict between its two
effectiveness descriptions. Neither reading yields the shipped
answer 168. The audit value is 34 and the alternate reading gives
20. The team is recording the item for an upcoming audit and
errata pass over Easy_LP. That record stays in the wrong count.

The team reports a v1.0.1 errata release for its own repository.
The errata state 34 corrected TSP subtour instances in IDs 60 to
99. The team also states a plan to acknowledge this audit in its
next Easy_LP or v1.1 errata update. That acknowledgment is a team
plan, not done work.

Scoring tolerance note, Dec 2026. The MAMO team states that its
scoring tolerance is documented in its published paper and in its
scoring scripts. The audit record notes that tolerance here so
solver scores near the optimum are read against it. The audit
paper text that called the tolerance unstated is to be corrected
in its Sections 5.1 and 5.3.

## IndustryOR team reply, Dec 9, 2026

The IndustryOR team reviewed the seven flagged IndustryOR
instances and sent a rebuild report with its formulations and
results. Those seven are the six instances then counted in the
Dec 10, 2026 figure of 6 of 34 (historical, superseded Dec 24)
plus industryor-15, whose flag was withdrawn; seven reviewed
does not mean seven confirmed errors, and the current count is
IndustryOR 0 confirmed errors. The team states that several differences trace to
modeling conventions the text does not state.

One reading family is whole units against divisible units. On
instance 6, whole units give the shipped answer 10755 and
divisible output gives the audit value 10750. On instance 31,
whole pieces give the shipped answer 1190.41 and divisible output
gives the audit value 1190.566502. The texts do not state a whole
unit rule in plain words, so at that time those flags stood on the audit
reading with a dated note. Superseded Dec 24, 2026: both are now
specification gaps, not confirmed errors.

Instance 5 is an ambiguity in the item itself. The text states no
minimum portion for a selected food. A 1 gram floor gives the
audit value 18.956571. A 10 gram floor gives the shipped answer
18.6943. With no floor there is no maximum, only a limit as the
portion tends to zero. At that time, the flag stood on the audit reading with
a dated note. Superseded Dec 24, 2026: it is now a specification
gap, not a confirmed error.

Instance 15 turns on repair. The audit value 141 holds only
under repair required for every used tool. The team reading
allows a used tool to be left unrepaired and gives 134 or 168.
The shipped answer is 168. The flag is withdrawn in this release,
since the text supports both readings. Scoring against 168 is a
stated limitation, since 134 is also text consistent. A flip on
this record is never counted as a model error in scorer tallies.

One further note covers instance 3, which the team raised because its audit record uses fractional headcounts. The audit record holds 10350000 while the shipped answer is 10349920, a difference of 80, under 0.001 percent of the value and inside the audit tolerance of 0.01 percent, so the verdict stands as clean. The fractional headcount in that record is stated plainly here, as the reply of Dec 9, 2026 said it would be.

## What changed in the Dec 10, 2026 release (historical)

Historical counts, superseded Dec 24, 2026; not current claims.
The shipped set count moved from 34 of 109 to 18 of 109. The
split was NL4Opt 11 of 40, MAMO 1 of 35, and IndustryOR 6 of 34.
The move rests on the two team replies above. The Diet records
leave the wrong count on the written confirmation of the intended
reading. The instance 15 flag is withdrawn for the reason stated
above. The other flagged IndustryOR records stay in the count,
with reading notes, since no written confirmation settles them.


## Dec 24, 2026 correction

Correction Dec 24, 2026, following review by the IndustryOR team, as reclassified Dec 25, 2026: composite 13 of 109 (5 core confirmed errors, 1 disputed industryor-23 counted only as adjudication dependent, and 7 silent integrality cases, where the text does not say whether the variables must be whole numbers, so those rows are unresolved and not confirmed errors), 21 specification gaps, 1 withdrawn, strict-text sensitivity 35 (13 composite + 21 specification gaps + 1 withdrawn; every record that flags under the problem text alone, ignoring maintainer intent; not a count of confirmed errors). Family composite counts: NL4Opt 11 of 40 composite, MAMO 1 of 35 composite, IndustryOR 1 of 34 composite, disputed only (0 confirmed errors, 6 specification gaps, 1 withdrawn, 26 held up). Dataset cleaned release v1.0.5, package 0.1.5. The IndustryOR team is credited as a team, with no individual named. This record summarises the exchange in our own words; the original messages and attachments are not reproduced, and the exchange is not presented as confirmation of the audit values.

## Dec 25, 2026 reclassification (author decision, not a team reply)

Reclassification Dec 25, 2026 (author decision; dataset v1.0.5): six NL4Opt records (nl4opt-prob_3, nl4opt-prob_17, nl4opt-prob_19, nl4opt-prob_24, nl4opt-prob_36, nl4opt-prob_47) move from core confirmed errors to silent integrality unresolved, because their problem texts do not declare an LP and do not state whether the variables must be whole numbers; the former notes claiming the text declared an LP were wrong and are removed. Those rows are unresolved, not confirmed errors. industryor-11 moves from held up (clean) to specification gap by author decision, pending maintainer confirmation: the text declares a linear programming model maximizing weekly profit and also lists goal targets, and the shipped answer 3867 is a whole unit goal programming value, not the LP optimum (about 4273) and not the whole unit maximum profit, so which reading the shipped answer encodes is not settled by the text alone; the shipped answer stands as the scoring key and it is not a confirmed error. Its audit_stratum value specification_gap_confirmed is the shared stratum name for specification gaps and does not mean the IndustryOR team confirmed this row. The blind second pass had flagged this row material_error against the shipped value. Composite is unchanged at 13 of 109 (5 core, 1 disputed, 7 silent integrality); NL4Opt confirmed errors fall from 10 to 4 (11 of 40 composite unchanged); IndustryOR stays 0 confirmed errors with 6 specification gaps, 1 withdrawn, and 26 held up. Specification gaps total 21, so strict-text sensitivity is 35 (13 composite + 21 specification gaps + 1 withdrawn). No optimum, problem text, split, or commitment changed.
