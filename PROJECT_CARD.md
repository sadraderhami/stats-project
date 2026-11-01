# Project Card

## 1. Dataset and subset

Track C: NACC (National Alzheimer's Coordinating Center), multimodal UDS + MRI subset provided by the TA team.

- `udslong_imputed.csv`: UDS (Uniform Data Set) clinical, demographic, cognitive and diagnostic variables, 1237
  participants × 180 columns.
- `mriscanclean.csv`: FreeSurfer regional cortical gray-matter volume (`_GVOL`, mm³) and average thickness (`_AVGTH`,
  mm) for 31 regions per hemisphere, 1237 participants × 126 columns.
- The two files are linked by `NACCID`; all 1237 participants appear in both.
- `combined_adjacency_matrix.csv` (62 × 62 region map) is not used.

## 2. Working title

Left- and right-hemisphere language-region cortical thickness and semantic fluency across cognitive diagnostic groups
in NACC participants

## 3. Main statistical question

Is semantic fluency (ANIMALS) associated with left-hemisphere language-region cortical thickness (pars opercularis,
pars triangularis, superior temporal), after adjusting for age, sex and education — and does the strength of this
association differ across diagnostic groups (normal, MCI, dementia), with the right-hemisphere association becoming
relatively stronger in the impaired groups, a pattern consistent with right-hemisphere compensation?

## 4. Unit of observation and population

- **Unit:** one participant (one row per `NACCID`).
- **Population:** results apply to participants of US Alzheimer's Disease Research Centers who have both UDS and MRI
  data, aged roughly 41–91. This is a volunteer/clinic-referred sample, not a random sample of older adults, so results
  do not generalize to the general population. The 1237 participants are a TA-selected subset of NACC; the selection
  rule is unknown.
- **Groups are cross-sectional, not longitudinal:** normal, MCI and dementia are different people measured once each,
  not the same people followed over time. Any "weakening across stages" is a between-group comparison, not a
  within-person trajectory, and must be described that way.

## 5. Main variables and types

| Variable                                   | Meaning                                                  | Type                     | Units / range                                            |
|--------------------------------------------|----------------------------------------------------------|--------------------------|----------------------------------------------------------|
| `ANIMALS`                                  | Semantic (category) fluency, animals named in 60 s        | Quantitative, discrete   | count, ~0–40 (96–98 = not administered, 11 rows)         |
| `LH_/RH_PARSOPERCULARIS_AVGTH`             | Pars opercularis (part of Broca's area) thickness         | Quantitative, continuous | mm                                                       |
| `LH_/RH_PARSTRIANGULARIS_AVGTH`            | Pars triangularis (part of Broca's area) thickness        | Quantitative, continuous | mm                                                       |
| `LH_/RH_SUPERIORTEMPORAL_AVGTH`            | Superior temporal (contains Wernicke's area) thickness    | Quantitative, continuous | mm                                                       |
| derived: `L_lang`, `R_lang`                | Mean thickness of the 3 language regions, per hemisphere  | Quantitative, continuous | mm                                                       |
| derived: `M = (L_lang + R_lang)/2`         | Overall language-region thickness                         | Quantitative, continuous | mm                                                       |
| derived: `D = L_lang − R_lang`             | Hemispheric asymmetry (positive = left thicker)           | Quantitative, continuous | mm                                                       |
| `NACCAGE`                                  | Age at visit                                              | Quantitative, continuous | years                                                    |
| `EDUC`                                     | Years of education                                        | Quantitative, discrete   | 0–36 years (99 = unknown)                                |
| `SEX`                                      | Sex                                                       | Binary (nominal)         | 1 = male, 2 = female                                     |
| `NACCUDSD`                                 | Cognitive status (grouping variable)                      | Ordinal                  | 1 = normal, 2 = impaired-not-MCI, 3 = MCI, 4 = dementia  |

## 6. Variable roles

- **Response:** `ANIMALS` (semantic fluency).
- **Main explanatory variables:** for each hemisphere, the three language regions are averaged into one score
  (`L_lang`, `R_lang`). Left and right are kept as separate variables for description and inference. In multiple
  regression, where both enter together, they are re-expressed as `M` (mean) and `D` (asymmetry), because raw left and
  right thickness are highly collinear; this gives the same fit but a directly interpretable, precisely estimated
  asymmetry coefficient. This choice is fixed now, before fitting any model.
- **Covariates:** age, education, sex (UDS).
- **Grouping variable:** `NACCUDSD` (normal / MCI / dementia; "impaired-not-MCI", n = 7, excluded), used to split the
  sample and compare the thickness–fluency relationship across groups. Not used as a regression predictor, because
  diagnosis is itself partly determined by cognitive test performance (circularity).

## 7. Question type

Associational, with a comparative component: is ANIMALS associated with language-region thickness (M) and
hemispheric asymmetry (D), and does the asymmetry coefficient differ across diagnostic groups? Compared using
separate per-group regressions and a participant-level bootstrap CI for the between-group difference in coefficients.

## 8. Initial hypothesis

Language-region thickness (M) is positively associated with ANIMALS, after adjusting for age, sex and education.
In cognitively normal participants, the asymmetry coefficient (D) is positive, meaning fluency is more strongly tied to
left- than to right-hemisphere thickness. In the MCI and dementia groups, the D coefficient is smaller, meaning the
right-hemisphere association becomes relatively stronger — a pattern consistent with right-hemisphere compensation
(HAROLD model: Hemispheric Asymmetry Reduction in OLDer adults). This hypothesis and the region/response choices were
fixed before computing any group-wise thickness–fluency associations; any additional patterns found while exploring
will be labeled exploratory.

## 9. Initial limitations

1. **Non-random sample:** NACC participants are volunteers and clinic referrals, so results describe research-center
   participants, not the general population.
2. **Imputed values:** the UDS file was imputed by the provider (e.g. non-integer `ANIMALS`/MoCA scores, fractional
   codes in categorical variables); imputed values cannot be distinguished from measured ones without further
   information. A sensitivity check excluding likely-imputed rows is planned for Phase 5.
3. **Cross-sectional, observational data:** one visit per participant, so group differences across diagnostic stages
   reflect different people, not change over time, and cannot show cause.
4. **Unknown UDS–MRI timing:** the time gap between the clinical visit and the MRI scan is not given in the files.
5. **Small group:** only 7 participants are "impaired-not-MCI"; this group is excluded from group comparisons.
   Dementia (n = 131) is also notably smaller than normal (n = 847), reducing power for that group's regression.
6. **Left/right collinearity:** raw left and right thickness are highly correlated; handled by using mean `M` and
   asymmetry `D` instead of entering both raw values in one regression.
7. **Range restriction:** diagnosis is partly based on cognitive tests, so ANIMALS scores within the dementia group
   cover a narrower range. A narrower range alone can make within-group slopes look weaker, so a weaker left-hemisphere
   association in dementia may partly reflect this rather than right-hemisphere compensation.