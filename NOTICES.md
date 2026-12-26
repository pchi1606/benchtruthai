**Dataset record update (v1.0.5, Dec 25, 2026):** Correction Dec 24, 2026, following review by the IndustryOR team, as reclassified Dec 25, 2026: composite 13 of 109 (5 core confirmed errors, 1 disputed industryor-23 counted only as adjudication dependent, and 7 silent integrality cases, where the text does not say whether the variables must be whole numbers, so those rows are unresolved and not confirmed errors), 21 specification gaps, 1 withdrawn, strict-text sensitivity 35 (13 composite + 21 specification gaps + 1 withdrawn; every record that flags under the problem text alone, ignoring maintainer intent; not a count of confirmed errors). Family composite counts: NL4Opt 11 of 40 composite, MAMO 1 of 35 composite, IndustryOR 1 of 34 composite, disputed only (0 confirmed errors, 6 specification gaps, 1 withdrawn, 26 held up). Dataset cleaned release v1.0.5, package 0.1.5.

Reclassification Dec 25, 2026 (author decision; dataset v1.0.5): six NL4Opt records (nl4opt-prob_3, nl4opt-prob_17, nl4opt-prob_19, nl4opt-prob_24, nl4opt-prob_36, nl4opt-prob_47) move from core confirmed errors to silent integrality unresolved, because their problem texts do not declare an LP and do not state whether the variables must be whole numbers; the former notes claiming the text declared an LP were wrong and are removed. Those rows are unresolved, not confirmed errors. industryor-11 moves from held up (clean) to specification gap by author decision, pending maintainer confirmation: the text declares a linear programming model maximizing weekly profit and also lists goal targets, and the shipped answer 3867 is a whole unit goal programming value, not the LP optimum (about 4273) and not the whole unit maximum profit, so which reading the shipped answer encodes is not settled by the text alone; the shipped answer stands as the scoring key and it is not a confirmed error. Its audit_stratum value specification_gap_confirmed is the shared stratum name for specification gaps and does not mean the IndustryOR team confirmed this row. The blind second pass had flagged this row material_error against the shipped value. Composite is unchanged at 13 of 109 (5 core, 1 disputed, 7 silent integrality); NL4Opt confirmed errors fall from 10 to 4 (11 of 40 composite unchanged); IndustryOR stays 0 confirmed errors with 6 specification gaps, 1 withdrawn, and 26 held up. Specification gaps total 21, so strict-text sensitivity is 35 (13 composite + 21 specification gaps + 1 withdrawn). No optimum, problem text, split, or commitment changed.

# NOTICES: license and rights mapping per source for the benchtruthai bundle

Bundle: `benchtruthai` package 0.1.5 / dataset cleaned release v1.0.5.
**Dataset record update (v1.0.3):** Historical v1.0.3 note: shipped set count moved 34 of 109 to 18 of 109 on the Dec 10 basis, superseded Dec 24 by 13 of 109 composite above. The embedded `version` field reads 1.0.5 in every v1.0.5 record. The dated maintainer response record ships inside the package. License terms per source are unchanged.
**Dataset errata (v1.0.2):** Dataset v1.0.2 differs from v1.0.1 in one record. The v1.0.1 record for industryor-30 flagged the shipped answer (historical label, superseded); an independent reaudit on 2026-11-27 found that verdict to be the audit's own error, and the v1.0.2 record carries the clean verdict with the correction stated in its root cause note. The only other difference is the embedded `version` field, which reads 1.0.2 in every v1.0.2 record. No other verdict, label, optimum field, or commitment changed.
**Dataset errata (v1.0.1):** Dataset v1.0.1 differs from v1.0.0 in five test split records' root cause notes, which in v1.0.0 stated the recomputed value the release withholds; v1.0.1 states the verdict and root cause without the value. The only other difference is the embedded `version` field, which reads 1.0.1 in every v1.0.1 record (1.0.0 in v1.0.0). No verdict, label, optimum field, or commitment changed.
This file is the bundle's license and rights mapping per source. **Verified
distribution coverage** (checked against the built artifacts on
2026-11-27): this mapping and the license evidence set travel with every
distribution form, the repository (this file at the root;
`licenses/evidence/`); the source distribution (this file at the root and
as `hf/NOTICES.md`; the evidence set at `licenses/evidence/` and at
`hf/licenses/evidence/`); the wheel (this file and the evidence set in
the package's `.dist-info/licenses/`); and the Hugging Face mirror
(`hf/NOTICES.md`; `hf/licenses/evidence/`).

## Scope: what the bundle actually contains

The bundled dataset (109 records) derives from exactly three upstream
source families, enumerated from the data itself (each record's `family`
and `source` fields), not from the paper's wider scope:

| Family | Records | Pinned upstream source (each record's `source` field) |
|---|---|---|
| NL4Opt | 40 | github.com/LLM4OR/LLM4OR @ 75962df5ddf531906fda76f8708c658114e63c0e (`static/clean_benchmarks/NL4Opt`), accessed 2026-10-13 (pilot, 20 records) and 2026-10-14 (20 records) |
| MAMO | 35 | github.com/FreedomIntelligence/Mamo @ 2c91069dee5c1e4db4b899eb176ec987d0251bb3 |
| IndustryOR | 34 | huggingface.co/datasets/CardinalOperations/IndustryOR @ b00811923f167cdf4ae1677c33cd61d4eea78f48, accessed 2026-10-14 |

The audit paper additionally covers 18 ComplexOR instances (extension
audit). **No ComplexOR records or texts are in this bundle**, so no
ComplexOR terms arise here.

License facts below were verified on 2026-11-11 against the licensors' own
pages named in each section.

**Evidence preserved in the bundle:** the license texts and the metadata
extract relied on below are preserved verbatim in `licenses/evidence/`
(repository root and source distribution; the same set is also carried
in the wheel's `.dist-info/licenses/` and in the Hugging Face mirror at
`hf/licenses/evidence/`), each with its source URL, pinned revision,
retrieval date, and SHA-256, indexed in `licenses/evidence/README.md`,
so the coverage claimed in each section can be checked against the
preserved evidence without leaving the bundle.

## 1. NL4Opt (40 records): MIT License

- **Upstream work:** NL4Opt Competition (NeurIPS 2022 Competitions Track);
  Ramamonjison et al., "NL4Opt Competition: Formulating Optimization
  Problems Based on Their Natural Language Descriptions", PMLR 220:189 to 203.
- **Upstream license: MIT License.** Evidence, all from the organizers:
  (i) the competition rules, "Use of Data" section, "Individuals must
  understand and abide by the MIT license" (nl4opt.github.io/rules);
  (ii) the organizers' repository (github.com/nl4opt/nl4opt-competition),
  titled "Code and Dataset", carries an MIT LICENSE file;
  (iii) the competition report (arXiv:2303.08233) states the organizers
  created the dataset themselves (no third party datasets) and released it
  under the MIT License.
- **Pinned upstream revision (the exact source state these records
  derive from):** github.com/LLM4OR/LLM4OR @ commit
  `75962df5ddf531906fda76f8708c658114e63c0e`, path
  `static/clean_benchmarks/NL4Opt`, accessed 2026-10-13 (pilot, 20
  records) and 2026-10-14 (20 records). The competition itself is the
  NL4Opt Competition, NeurIPS 2022 Competitions Track edition
  (Ramamonjison et al., PMLR 220, above). The records were taken from
  the LLM4OR collection at this pinned commit, not downloaded again from
  the organizers' repository. Every NL4Opt record's `source` field
  carries this same pin, so the exact source state is reachable from
  this file alone.
- **Access path note:** the records were drawn from the LLM4OR survey
  collection (@ 75962df5, above), which states no license of its own. No
  rights are relied on from that collection; the redistribution basis is
  the organizers' MIT release of the NL4Opt data itself, of which the
  redistributed problem texts and shipped optima consist.
- **The chain, stated explicitly:** the 40 shipped NL4Opt records
  derive from the NL4Opt Competition (NeurIPS 2022 Competitions Track)
  edition of the dataset, taken at the pinned revision above; it is
  that edition, the organizers' competition dataset release, to
  which the organizers' MIT License quoted in this section applies,
  and on which the redistribution basis relied on here rests.
- **License scope verification (2026-11-11):** the LICENSE
  file in the organizers' repository was read verbatim. It is the
  standard MIT License text, and its operative scope words are these:
  the grant covers "this software and associated documentation files
  (the "Software")" and permits a copy holder "to deal in the Software
  without restriction, including without limitation the rights to use,
  copy, modify, merge, publish, distribute, sublicense, and/or sell
  copies of the Software". The repository whose LICENSE this is
  presents itself as the competition's code and dataset release, its
  README is titled "NL4OPT- Code and Dataset" ("This repo contains
  updates on NL4Opt Competition at Neurips 2022 and Its dataset") and
  the dataset directories (`generation_data/`, `ner_data/`) sit under
  the same root LICENSE, and the competition rules subject use of the
  data to the MIT license (evidence (i) above). The MIT grant relied
  on is therefore the organizers' license for the dataset release,
  not a license covering code only. Also verified at the pinned access path
  commit: the LLM4OR tree @ `75962df5` contains no license file or
  terms addressing the NL4Opt material (the only LICENSE file in that
  tree is `static/datasets/Mamo/LICENSE`, the MAMO CC-BY-SA text of
  Section 2), consistent with the access path note above; no rights are
  relied on from that collection.
- **Redistribution basis relied on:** the MIT permission to use, copy,
  modify, merge, publish, and distribute, subject to including the
  copyright and permission notices, done in this section.
- **Required attribution:** cite Ramamonjison et al. (PMLR 220, above) and
  retain the MIT notice below.
- **Notice text (MIT License, verbatim from the LICENSE file of
  github.com/nl4opt/nl4opt-competition, read in full 2026-11-11):**

  > MIT License
  >
  > Copyright (c) 2022 Huawei Technologies
  >
  > Permission is hereby granted, free of charge, to any person obtaining
  > a copy of this software and associated documentation files (the
  > "Software"), to deal in the Software without restriction, including
  > without limitation the rights to use, copy, modify, merge, publish,
  > distribute, sublicense, and/or sell copies of the Software, and to
  > permit persons to whom the Software is furnished to do so, subject to
  > the following conditions:
  >
  > The above copyright notice and this permission notice shall be
  > included in all copies or substantial portions of the Software.
  >
  > THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
  > EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
  > MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
  > NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS
  > BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN
  > ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
  > CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
  > SOFTWARE.

- **Evidence preserved:** this LICENSE text is preserved verbatim in the
  bundle at `licenses/evidence/nl4opt-mit-license.txt` (source URL,
  pinned revision, retrieval date, and SHA-256 in
  `licenses/evidence/README.md`).

## 2. MAMO (35 records): CC-BY-SA-4.0, with ShareAlike compliance statement

- **Upstream work:** "Mamo: a Mathematical Modeling Benchmark with
  Solvers", Huang, Shen, Hu, Gao & Wang, arXiv:2405.13144 (2024);
  github.com/FreedomIntelligence/Mamo.
- **Pinned upstream revision (the exact source state these records
  derive from):** github.com/FreedomIntelligence/Mamo @ commit
  `2c91069dee5c1e4db4b899eb176ec987d0251bb3`, the data and LICENSE
  were read at this commit, and every MAMO record's `source` field
  carries this same pin, so the exact source state is reachable from
  this file alone.
- **Upstream license: Creative Commons Attribution-ShareAlike 4.0
  International (CC-BY-SA-4.0).** Verified at the pinned commit itself:
  the repository @ 2c91069d carries a LICENSE file identified as
  CC-BY-SA-4.0 (checked 2026-11-11).
- **Redistribution basis relied on:** CC-BY-SA-4.0 Section 2 (right to reproduce
  and Share the Licensed Material, and to produce, reproduce, and Share
  Adapted Material), subject to the Section 3 conditions, complied with as
  follows.

### ShareAlike compliance statement (CC-BY-SA-4.0 Section 3)

- **What the adapted material is:** the 35 MAMO slice records in this
  release (`mamo-easy` 20, `mamo-complex` 15).
- **Changes made (indication of changes, Section 3(a)):** the upstream records
  were reformatted into this release's record schema, assigned stable
  IDs and dev/test splits, and extended with audit fields, audited
  optimum, verdict, error class, root cause category and per instance
  root cause note, and a text hash. Problem texts and shipped optima are
  carried from the upstream data.
- **How the adapted records are licensed:** the adapted MAMO records,
  audit annotations on them included, are shared under **CC-BY-SA-4.0**,
  the same license as the original (Adapter's License, Section 3(b)). No
  additional or different conditions are applied to them, and no
  effective technological measures restrict exercise of the licensed
  rights in them. CC-BY-SA-4.0 is **not** applied to any other material
  in this bundle: the code, tooling, and annotations other than on MAMO records are MIT
  (see Section 4), and the NL4Opt and IndustryOR records remain under their own
  terms (see Section 1, Section 3).
- **Attribution given (Section 3(a))**, creator identification, title, source,
  license link, and the changes note above; the attribution notice to
  retain with the MAMO records is:

  > MAMO records © the MAMO authors (Xuhan Huang, Qingning Shen, Yan Hu,
  > Anningzhe Gao, Benyou Wang), from "Mamo: a Mathematical Modeling
  > Benchmark with Solvers" (arXiv:2405.13144),
  > https://github.com/FreedomIntelligence/Mamo, licensed under the
  > Creative Commons Attribution-ShareAlike 4.0 International License,
  > https://creativecommons.org/licenses/by-sa/4.0/. Changes were made:
  > records were reformatted into the benchtruthai release schema and
  > audit fields (audited optimum, verdict, error class, root cause
  > note, split, stable ID, text hash) were added. The adapted MAMO
  > records in this release are shared under CC-BY-SA-4.0.

- **Evidence preserved:** the full CC-BY-SA-4.0 license text from the
  LICENSE file at the pinned commit is preserved verbatim in the bundle
  at `licenses/evidence/mamo-cc-by-sa-4.0-license.txt` (source URL,
  pinned revision, retrieval date, and SHA-256 in
  `licenses/evidence/README.md`).

## 3. IndustryOR (34 records): CC-BY-NC-4.0, as declared by the licensor

- **Upstream work:** IndustryOR, introduced in "ORLM: A Customizable
  Framework in Training Large Models for Automated Optimization
  Modeling", Huang et al., Operations Research 73(6), 2025 (arXiv:
  2405.17743); distributed by Cardinal Operations at
  huggingface.co/datasets/CardinalOperations/IndustryOR.
- **Pinned upstream revision (the exact source state these records
  derive from):** huggingface.co/datasets/CardinalOperations/IndustryOR
  @ revision `b00811923f167cdf4ae1677c33cd61d4eea78f48`, accessed
  2026-10-14. Every IndustryOR record's `source` field carries this
  same pin, so the exact source state is reachable from this file
  alone.
- **Upstream license: Creative Commons Attribution-NonCommercial 4.0
  International (CC-BY-NC-4.0).** The license is declared in the
  dataset's own metadata at its distribution point: the Hugging Face
  dataset page for CardinalOperations/IndustryOR carries the license
  tag **`cc-by-nc-4.0`** (verified 2026-11-11 via the Hugging Face
  API). The dataset card's body text consists of an overview and a
  citation request; the declared license lives in the metadata, and it
  is the metadata declaration that this mapping relies on. (The ORLM
  project repository, github.com/Cardinal-Operations/ORLM, separately
  carries an Apache License 2.0 LICENSE for the project; the dataset's
  own declared license governs the dataset records and is the basis
  relied on here.)
- **Redistribution basis relied on:** CC-BY-NC-4.0 Section 2, the licensor
  grants the right to reproduce and Share the Licensed Material, and to
  produce, reproduce, and Share Adapted Material, **for NonCommercial
  purposes only**, subject to the Section 3(a) attribution conditions,
  complied with below. This bundle is a noncommercial research release.
- **Changes made (indication of changes, Section 3(a)):** the upstream records
  were reformatted into this release's record schema, assigned stable
  IDs and dev/test splits, and extended with audit fields, audited
  optimum, verdict, error class, root cause category and per instance
  root cause note, and a text hash. Problem texts and shipped optima
  are carried from the upstream data.
- **Attribution and NonCommercial notice (the text the license
  requires to be retained with the IndustryOR records):**

  > IndustryOR records © Cardinal Operations (Huang et al., "ORLM: A
  > Customizable Framework in Training Large Models for Automated
  > Optimization Modeling", Operations Research 73(6), 2025), from the
  > IndustryOR benchmark dataset,
  > https://huggingface.co/datasets/CardinalOperations/IndustryOR,
  > licensed under the Creative Commons Attribution-NonCommercial 4.0
  > International License,
  > https://creativecommons.org/licenses/by-nc/4.0/. Changes were
  > made: records were reformatted into the benchtruthai release schema
  > and audit fields (audited optimum, verdict, error class,
  > root cause note, split, stable ID, text hash) were added. **These
  > records may be used for NonCommercial purposes only**, as that term
  > is defined in CC-BY-NC-4.0; commercial use is not permitted under
  > that license.

- **Evidence preserved:** the license for this source is declared in the
  dataset's Hugging Face metadata rather than a license file; the
  metadata extract at the pinned revision, `cardData.license` reading
  `cc-by-nc-4.0`, with the revision SHA matching the pin, is preserved
  in the bundle at `licenses/evidence/industryor-hf-metadata.json`
  (source URL, pinned revision, retrieval date, and SHA-256 in
  `licenses/evidence/README.md`).
- **Release composition:** This release includes 34 IndustryOR
  records under CC-BY-NC-4.0, with attribution and the NonCommercial
  notice above.

## 4. This bundle's own material

- Code, release tooling, and audit annotations (other than the MAMO
  slice, Section 2): **MIT License**, © 2026 benchtruthai maintainers, see `LICENSE`.
- The audit's verdicts are one auditor's solver verified readings. No
  upstream licensor or benchmark owner endorses the corrections;
  attribution above is a license/citation matter, not an endorsement.
