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

## 2. Marginal, Joint and Conditional Probabilities of $A$ and $B$ (Task 2, C.3)

$A$ comes from UDS (diagnosis) and $B$ from MRI (asymmetry), so this table also links the two modalities (C.3).

**Counts**

| | $B$: right thicker | $B^c$: left thicker | Total |
|---|---|---|---|
| $A$: dementia | 77 | 54 | 131 |
| $A^c$: no dementia | 555 | 544 | 1099 |
| Total | 632 | 598 | 1230 |

**Empirical probabilities** (each cell ÷ 1230)

| | $B$ | $B^c$ | Marginal |
|---|---|---|---|
| $A$ | 0.063 | 0.044 | 0.107 |
| $A^c$ | 0.451 | 0.442 | 0.893 |
| Marginal | 0.514 | 0.486 | 1.000 |

$\hat P(A) = 0.107$ and $\hat P(B) = 0.514$: about one in ten participants has dementia, and right-thicker asymmetry is almost as common as left-thicker. Both events occur together in $\hat P(A \cap B) = 0.063$ of participants.

Conditioning on diagnosis changes the probability of $B$:

$$\hat P(B \mid A) = \frac{77}{131} = 0.588, \qquad \hat P(B \mid A^c) = \frac{555}{1099} = 0.505$$

Right-thicker asymmetry is about 8 percentage points more frequent among participants with dementia. This fits the hemispheric-shift idea, but a lower $AI$ can also come from more left-hemisphere atrophy rather than right-hemisphere compensation; $B$ cannot separate the two. The dementia group is small (131), so the difference is descriptive only and is tested formally in Phase 3.

## 3. Conditional Probabilities (Task 3, C.1)

**Dementia given asymmetry quartile** (grouping built from MRI, C.1)

| $AI$ quartile | $n$ | $\hat P(A \mid \text{quartile})$ |
|---|---|---|
| Q1 (lowest $AI$, right-thicker) | 308 | 0.149 |
| Q2 | 307 | 0.098 |
| Q3 | 307 | 0.065 |
| Q4 (highest $AI$, left-thicker) | 308 | 0.114 |

Compared with the overall $\hat P(A) = 0.107$, dementia is most frequent in the most right-thicker quartile and least frequent in Q3, but it rises again in the most left-thicker quartile. The pattern is U-shaped rather than monotone: dementia is more common at both extremes of asymmetry. Atrophy is rarely perfectly symmetric, so strong asymmetry in either direction may mark a damaged cortex, not only a right-hemisphere shift.

**Low fluency given diagnostic group** (grouping built from UDS)

| Group | $n$ (valid `ANIMALS`) | $\hat P(D \mid \text{group})$ |
|---|---|---|
| Normal | 843 | 0.063 |
| MCI | 250 | 0.296 |
| Dementia | 126 | 0.683 |

$\hat P(D)$ rises more than tenfold from normal to dementia, so low fluency depends strongly on diagnosis in this sample. Both results are descriptive. Fluency tests are part of how impairment is judged clinically, so part of this dependence is built in.

## 4. Independence of $A$ and $B$ (Task 4)

$A$ and $B$ are independent if $P(A \cap B) = P(A)\,P(B)$, or equivalently $P(B \mid A) = P(B)$.

| Quantity | Value |
|---|---|
| $\hat P(A \cap B)$ (observed) | 0.0626 |
| $\hat P(A)\,\hat P(B)$ (expected under independence) | 0.0547 |
| Ratio | 1.14 |

| | Observed: $B$ | Observed: $B^c$ | Expected: $B$ | Expected: $B^c$ |
|---|---|---|---|---|
| $A$: dementia | 77 | 54 | 67.3 | 63.7 |
| $A^c$: no dementia | 555 | 544 | 564.7 | 534.3 |

The observed joint probability is about 14% higher than independence predicts: about 10 more participants than expected have both dementia and right-thicker asymmetry. The data are therefore not exactly consistent with independence; $A$ and $B$ show a mild positive association. The departure is small, and exact equality is never expected in a finite sample even for truly independent events, so whether this gap exceeds chance variation is left to the formal test in Phase 3. By contrast, low fluency and diagnosis (Section 3) are clearly dependent, with $\hat P(D \mid \text{group})$ ranging from 0.063 to 0.683.
