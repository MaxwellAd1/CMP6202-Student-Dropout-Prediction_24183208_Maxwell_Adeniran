# Dataset provenance and attribution

Verified during the continuation on 2 December 2026.

| Evidence | Finding |
| --- | --- |
| Local file | `data/dataset.csv`, 470,858 bytes, 4,424 records, 35 columns |
| SHA-256 | `ff327a7ed348140d42dd682df49e36331e2ca91ca41b8fb9ad911a4f5fba0f4e` |
| Download metadata | Kaggle dataset ID 2780494, dataset version ID 4802354; no signed download URL retained in deliverables |
| Public API metadata | THE DEVASTATOR, `higher-education-predictors-of-student-retention`, current version 2, last updated 3 January 2023 |
| Independent download | Public Kaggle `dataset.csv` is byte-identical to the local file |
| Kaggle label | CC0 1.0 Universal, a public-domain dedication |
| Original licence | Realinho et al. (2022) and UCI: CC BY 4.0 |
| Authors | Valentim Realinho, Jorge Machado, Luís Baptista and Mónica V. Martins |
| Origin | Polytechnic Institute of Portalegre, Portugal; institutional administrative/evaluation records and external admission/macroeconomic sources |
| Collection scope | Enrolments 2008/2009–2018/2019, 17 undergraduate degrees, per original paper |
| Outcome timing | At normal course duration (three years; four for Nursing), per original paper |
| Feature timing | Academic performance at semester ends; individual event and withdrawal timestamps unavailable |

The two licence labels conflict. Academic research and sharing with original-author attribution are consistent with the original CC BY terms; do not claim that this verification establishes the uploader's authority to relicense. Preserve both statements and the original attribution when sharing. The category of data is not the licence: open access does not mean no obligations.

Computational comparison to the UCI download finds the same 4,424 row order and target sequence. All shared numerical and binary fields match. Eight categorical columns have one-to-one recodings in aligned rows; `evidence/uci_comparison.json` records their mappings. UCI additionally has `Previous qualification (grade)` and `Admission grade`. This establishes observed correspondence, not the complete historical transformation chain. Do not substitute UCI data for the local dataset when reproducing this work.

No individual dropout dates exist in the available file. Zero first-semester grades may describe prior withdrawal. Scholarship and macroeconomic recording/availability relative to enrolment is not established by the row data. Financial columns are excluded conservatively; excluding them does not remove all timing uncertainty. The Zenodo record linked by the authors currently exposes metadata but restricts its original files; those restricted files were not accessed.

Sources:

- THE DEVASTATOR (2023) *Predict students' dropout and academic success*, version 2. [Kaggle](https://www.kaggle.com/datasets/thedevastator/higher-education-predictors-of-student-retention). Exact public metadata: `evidence/kaggle_metadata.json`.
- Realinho, V., Machado, J., Baptista, L. and Martins, M.V. (2022) 'Predicting Student Dropout and Academic Success', *Data*, 7(11), 146. [doi:10.3390/data7110146](https://doi.org/10.3390/data7110146).
- Realinho, V., Vieira Martins, M., Machado, J. and Baptista, L. (2021) *Predict Students' Dropout and Academic Success*. UCI Machine Learning Repository. [doi:10.24432/C5MC89](https://doi.org/10.24432/C5MC89).
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

Evidence files contain public metadata and hashes, not private credentials or transient signed download URLs.
