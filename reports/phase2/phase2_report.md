# Phase 2: Probability and Probability Distributions

### Hemispheric Shift in Language-Region Cortical Thickness and Semantic Fluency in NACC Participants — Track C (UDS + MRI)

---

All analyses use the Phase 1 analysis dataset (`src/prep.py`, `load_clean()`): 1230 participants, one row per participant (`NACCID`), after recoding special codes to NaN and dropping the "impaired, not MCI" group (`NACCUDSD = 2`, n = 7). Every probability in this report is an **empirical** probability — a relative frequency within these 1230 research-center participants — and not an estimate for the general older-adult population.

## 1. Events and Random Variables (Task 1)

The language-region thickness of each hemisphere is summarized by the mean of three regions (pars opercularis, pars triangularis, superior temporal). The **asymmetry index** compares the two hemispheres on a unitless scale, so participants with globally thicker or thinner cortex remain comparable:

$$AI = \frac{\bar L - \bar R}{(\bar L + \bar R)/2}$$

$AI > 0$ means the left hemisphere is thicker; $AI < 0$ means the right is thicker.

| Symbol | Definition | Column / condition in the data | Type |
|---|---|---|---|
| $A$ | Dementia diagnosis | `NACCUDSD == 4` | Event (UDS) |
| $A^c$ | No dementia (normal or MCI) | `NACCUDSD ∈ {1, 3}` | Event (UDS) |
| $\bar L$ | Mean thickness of the 3 left language regions (mm) | mean of `LH_PARSOPERCULARIS_AVGTH`, `LH_PARSTRIANGULARIS_AVGTH`, `LH_SUPERIORTEMPORAL_AVGTH` | Helper |
| $\bar R$ | Same 3 regions, right hemisphere (mm) | same columns with `RH_` prefix | Helper |
| $Y = AI$ | Asymmetry index (unitless) | computed from $\bar L$, $\bar R$ | Continuous random variable |
| $B$ | Right hemisphere thicker than left | $AI < 0$ | Event (MRI) |
| $X$ | Number of animals named in 60 s | `ANIMALS` (codes ≥ 95 → NaN) | Discrete random variable, values $\{0, 1, 2, \dots\}$ |
| $D$ | Low semantic fluency | $X < 15$ | Event (UDS) |

In the 1230 participants, $A$ occurs 131 times, $B$ 632 times, and $D$ 213 times (out of 1219 participants with a valid `ANIMALS` score; 11 are missing). $AI$ has no missing values; its mean is $-0.002$ (SD $0.038$), so on average the three language regions are almost symmetric in thickness.

The cutoff of 15 animals is a commonly used clinical threshold for impaired semantic fluency. <!-- TODO: add verified citation for the cutoff of 15 -->
