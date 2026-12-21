# NACC data

The course TA team supplied this National Alzheimer's Coordinating Center (NACC) subset on October 10. Obtain the same subset from the teaching team. Keep the raw files out of the repository and the CW submission ZIP.

## Input files

Place the two required CSVs directly in this directory, alongside this README. Keep their original names.

| File | Contents | Rows × columns | Used in Phases 1–3 |
|---|---|---|---|
| `udslong_imputed.csv` | Imputed UDS clinical, demographic, cognitive and diagnostic records | 1,237 × 180 | Required |
| `mriscanclean.csv` | Regional MRI gray-matter volumes and cortical thickness | 1,237 × 126 | Required |
| `combined_adjacency_matrix.csv` | Region connectivity matrix | 62 × 62 | Unused |

See the NACC [UDS data dictionary](https://files.alz.washington.edu/documentation/uds3-rdd.pdf) and [MRI data dictionary](https://files.alz.washington.edu/documentation/SCAN-MRI-Imaging-RDD.pdf) for variable definitions.

## Rebuild the analysis cohort

Follow the [environment and execution instructions](../README.md#reproduce-the-analysis) from the project root. Each notebook starts from the original CSVs.

1. [Phase 1](../notebooks/phase1.ipynb) links UDS and MRI by participant ID (`NACCID`), keeps the UDS diagnosis, treats `ANIMALS >= 95` and `EDUC == 99` as missing, and excludes the seven participants with `NACCUDSD == 2` (impaired, not MCI).
2. [Phase 2](../notebooks/phase2.ipynb) reproduces these steps with [load_clean()](../src/prep.py). The resulting cohort contains 1,230 participants across the Normal, MCI and Dementia groups. Of these, 1,219 have valid fluency scores.
3. [Phase 3](../notebooks/phase3.ipynb) loads the same cohort independently and checks that every participant has one unique, nonmissing ID. It averages thickness across the three [language regions](../src/config.py) on each side and computes the signed asymmetry index as `(L - R) / ((L + R) / 2)`. All 1,230 participants contribute to the MRI estimate.

Each Phase 3 estimate uses the available observations for that measure. The MoCA calculation excludes nine scores outside 0–30 and retains in-range fractional scores from the imputed file. This leaves 1,221 observations for MoCA without removing anyone from the other analyses. The bootstrap resamples participants within diagnosis groups, keeping each person's UDS and MRI values together.
