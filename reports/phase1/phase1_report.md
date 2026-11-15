# Phase 1: Data Understanding and Descriptive Statistics

### Hemispheric Shift in Language-Region Cortical Thickness and Semantic Fluency in NACC Participants — Track C (UDS + MRI)

---

## 1. Data Source and Collection (Task 1)

This subset comes from the NACC (National Alzheimer's Coordinating Center) database, which aggregates standardized Uniform Data Set (UDS) clinical visits collected across US Alzheimer's Disease Research Centers (ADRCs). Data collection is observational, not experimental. MRI scans are processed with FreeSurfer software to produce regional cortical thickness and volume measures. This particular 1237-participant UDS+MRI subset was prepared and provided by the course TA team; the exact collection period is not stated in the provided files.

## 2. Unit of Observation and Structure (Task 2, C.2, C.3)

Each file (`udslong_imputed.csv`: 1237×180; `mriscanclean.csv`: 1237×126) has one row per participant (NACCID); no ID repeats, so there is no visit-indexing issue — the data are cross-sectional. All 1237 participants appear in both files (full UDS–MRI linkage, task C.3). Merging on NACCID (dropping the duplicate NACCUDSD column from the MRI file) gives an analysis dataset of 1237 participants × 304 columns before cleaning.

## 3. Sampling and Generalizability (Task 3)

Participants are not a random sample of older adults; they are volunteers and clinic-referred patients enrolled at US Alzheimer's Disease Research Centers, and this 1237-person subset was further selected by the TA team from the full NACC database (the exact selection rule is not stated). Results describe this specific research-center population and should not be generalized to the general older-adult population.

## 4. Variable Types (Task 4, C.1)

The MRI file contains 62 gray-matter volume (`_GVOL`, mm³) and 62 average-thickness (`_AVGTH`, mm) variables: 31 cortical regions × 2 hemispheres (DKT atlas). This project uses thickness only, restricted to three language regions (pars opercularis, pars triangularis, superior temporal), each available for both hemispheres.

| Variable | Type |
|---|---|
| `ANIMALS` | Quantitative, discrete (count) |
| `NACCAGE` | Quantitative, continuous |
| `EDUC` | Quantitative, discrete |
| `SEX` | Qualitative, binary/nominal |
| `NACCUDSD` | Qualitative, ordinal (normal < MCI < dementia) |
| `LH_/RH_*_AVGTH` (6 cols) | Quantitative, continuous (mm) |

## 5. Quality Audit (Task 5, C.4)

- **Special codes recoded to NaN:** `ANIMALS` codes 96–98 (11 rows) and `EDUC` code 99 (2 rows) mean "not administered / unknown," not a real score. After recoding, missingness is small: ANIMALS 0.89%, EDUC 0.16%, all other main variables 0%.
- **Range check:** all thickness values are plausible (no negative or >6mm values); the lowest values (~0.75–0.99mm) are consistent with severe cortical atrophy in advanced disease, not a data error.
- **Imputation check:** only 1 non-integer (imputed) value was found among ANIMALS/EDUC/SEX/NACCUDSD in this subset.
- **Dropped group:** the "impaired, not MCI" group (NACCUDSD = 2, n = 7) was dropped — too small to fit a regression or bootstrap reliably, and conceptually it is not a stage between normal and MCI, but NACC's label for participants who show impairment without meeting MCI criteria.
- **C.4 — MRI-selection comparison:** not applicable, since all 1237 participants in this subset have both UDS and MRI data.

## 6. Frequency Tables (Task 6)

| Variable | Category | Count |
|---|---|---|
| SEX | Female | 737 |
| SEX | Male | 493 |
| NACCUDSD | Normal | 847 |
| NACCUDSD | MCI | 252 |
| NACCUDSD | Dementia | 131 |

The sample (n = 1230 after dropping the excluded group) is 493 male / 737 female. Diagnostic groups are unbalanced: most participants are cognitively normal (847), with smaller MCI (252) and dementia (131) groups.

## 7. Center and Spread (Task 7)

| Variable | Mean | Median | SD | IQR |
|---|---|---|---|---|
| ANIMALS | 20.36 | 20.00 | 6.35 | 8.00 |
| NACCAGE | 68.19 | 68.00 | 8.06 | 11.00 |
| EDUC | 16.25 | 16.00 | 2.73 | 4.00 |
| LH pars opercularis | 2.47 | 2.47 | 0.14 | 0.16 |
| RH pars opercularis | 2.43 | 2.44 | 0.14 | 0.16 |
| LH pars triangularis | 2.30 | 2.30 | 0.13 | 0.15 |
| RH pars triangularis | 2.29 | 2.29 | 0.14 | 0.16 |
| LH superior temporal | 2.61 | 2.62 | 0.18 | 0.19 |
| RH superior temporal | 2.66 | 2.66 | 0.16 | 0.19 |

ANIMALS is centered around 20 (roughly symmetric). The six thickness variables are tightly clustered between ~2.3–2.7mm with similar spread across regions and hemispheres, consistent with them being correlated measures of the same underlying language network.

## 8. Plots (Task 8)

![Distribution of ANIMALS](../../figures/phase1/animals_hist.png)

*Figure 1. Distribution of semantic fluency (ANIMALS) — roughly bell-shaped, centered near 20.*

![Distribution of LH superior temporal thickness](../../figures/phase1/lh_superiortemporal_hist.png)

*Figure 2. Distribution of left superior temporal cortical thickness (mm) — roughly symmetric, centered near 2.6mm.*

![Group counts](../../figures/phase1/group_counts_bar.png)

*Figure 3. Number of participants per diagnostic group — clearly unbalanced (Normal ≫ MCI > Dementia).*

![ANIMALS vs age](../../figures/phase1/animals_vs_age_scatter.png)

*Figure 4. Semantic fluency vs. age — weak negative trend (r ≈ -0.21); age alone explains little variation.*

## 9. Descriptive Group Comparison (Task 9)

| Group | n | Mean ANIMALS | SD | Median |
|---|---|---|---|---|
| Normal | 843 | 22.32 | 5.43 | 22.0 |
| MCI | 250 | 17.85 | 5.56 | 17.0 |
| Dementia | 126 | 12.27 | 5.26 | 12.0 |

![ANIMALS by group](../../figures/phase1/animals_by_group_boxplot.png)

*Figure 5. Semantic fluency by diagnostic group.*

Mean ANIMALS drops steadily across groups, consistent with worsening semantic fluency across diagnostic stages. This is a purely descriptive pattern — no p-value or significance claim is made here; that is reserved for Phase 3 (inference).

## 10. Joint Summary: ANIMALS and MRI (Task C.5)

![ANIMALS vs LH superior temporal thickness](../../figures/phase1/animals_vs_lh_superiortemporal_scatter.png)

*Figure 6. Semantic fluency vs. left superior temporal thickness.*

| Thickness quartile | n | Mean ANIMALS | SD |
|---|---|---|---|
| Q1 (thinnest) | 303 | 17.90 | 6.74 |
| Q2 | 304 | 20.50 | 6.10 |
| Q3 | 305 | 20.78 | 6.03 |
| Q4 (thickest) | 307 | 22.25 | 5.74 |

ANIMALS and left superior temporal thickness are weakly positively correlated (r = 0.206). The quartile breakdown shows a monotonic pattern: mean ANIMALS rises from 17.9 in the thinnest quartile to 22.2 in the thickest. This is only a descriptive association — adjustment for age/sex/education and formal inference are left to later phases. Correlation here does not imply causation.

## 11. Limitations

1. **Non-random sample:** NACC participants are volunteers and clinic referrals; results describe research-center participants, not the general population.
2. **Imputed values:** the UDS file was imputed by the provider; imputed values cannot be distinguished from measured ones. A sensitivity check excluding likely-imputed rows is planned for Phase 5.
3. **Cross-sectional, observational data:** one visit per participant, so group differences across diagnostic stages reflect different people, not change over time, and cannot show cause.
4. **Unknown UDS–MRI timing:** the time gap between the clinical visit and the MRI scan is not given in the files.
5. **Small groups:** the excluded "impaired, not MCI" group had only n = 7; the dementia group (n = 131) is also notably smaller than normal (n = 847), reducing power for that group's regression.
6. **Left/right collinearity:** raw left and right thickness are highly correlated; handled in later phases by using a mean and an asymmetry term instead of entering both raw values in one regression.
7. **Range restriction:** diagnosis is partly based on cognitive tests, so ANIMALS scores within the dementia group cover a narrower range, which can itself make within-group slopes look weaker.

## 12. Finalized Question (Task 10)

Is semantic fluency (ANIMALS) associated with left-hemisphere language-region cortical thickness (pars opercularis, pars triangularis, superior temporal), after adjusting for age, sex and education — and does the strength of this association differ across diagnostic groups (normal, MCI, dementia), with the right-hemisphere association becoming relatively stronger in the impaired groups, a pattern consistent with right-hemisphere compensation (HAROLD model: Hemispheric Asymmetry Reduction in OLDer adults)?
