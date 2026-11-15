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

The cutoff of 15 animals was chosen as roughly one standard deviation below the sample mean of ANIMALS (20.4 − 6.3 ≈ 14); sensitivity to this choice is examined in Phase 5.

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

## 5. Discrete Distribution and the Binomial Model (Task 5)

A count is $\text{Binomial}(n, p)$ if it is the number of successes in a fixed number $n$ of independent success/failure trials that all share the same success probability $p$.

**Event and design.** The event is $D$ (low fluency, $X < 15$). The 1219 participants with a valid `ANIMALS` score were shuffled (fixed random seed) into $k = 23$ equal-size subsamples of $n = 53$ participants, and the number of $D$ cases was counted in each.

![Low-fluency cases per subsample vs. binomial](../../figures/phase2/binomial_fit.png)

| Quantity | Observed (23 subsamples) | Binomial, $\hat p = 0.1747$ |
|---|---|---|
| Mean | 9.26 | $n\hat p = 9.26$ |
| Variance | 8.57 | $n\hat p(1-\hat p) = 7.64$ |

The observed mean equals $n\hat p$ automatically, because $\hat p$ comes from the same data, so it is not evidence for the model. The informative quantity is the variance: 8.57 versus 7.64 (ratio about 1.12), which with only 23 subsamples is consistent with a binomial shape.

**Why it works here, and where it would not.** Random shuffling makes each subsample a simple random sample from this file. Drawing without replacement from a finite group gives a hypergeometric count, whose variance is smaller by $(N-n)/(N-1) \approx 0.96$; the binomial approximates it well because $n = 53$ is small relative to $N = 1219$. The assumptions hold for random draws from this file, not for the research-center population: participants are clinic-referred volunteers, and a single $p$ hides that $P(D)$ ranges from 0.06 (normal) to 0.68 (dementia). If subsamples had different diagnostic mixes, the "same $p$ for every trial" assumption would fail and counts would be more spread out than a binomial predicts.

## 6. Distribution, Expectation and Variance of $X$ and $Y$ (Tasks 6, 7, C.2)

$X$ = `ANIMALS` is a discrete random variable (a count); $Y = AI$ is continuous. $E[\cdot]$ and $\mathrm{Var}(\cdot)$ are estimated by the sample mean and variance. Outliers are values beyond $1.5 \times \text{IQR}$ from the quartiles.

| | $X$ = ANIMALS | $Y = AI$ |
|---|---|---|
| $n$ | 1219 | 1230 |
| Mean | 20.37 | −0.002 |
| Variance | 40.31 | 0.0014 |
| SD | 6.35 | 0.038 |
| Min / Max | 1 / 43 | −0.451 / 0.258 |
| Skewness | 0.06 | −3.26 |
| Excess kurtosis | 0.16 | 37.45 |
| Outliers (1.5 IQR) | 15 | 31 |

![Histograms and normal QQ plots of ANIMALS and AI](../../figures/phase2/distributions.png)

**Meaning in context.** A typical participant names about 20 animals in 60 s ($E[X] \approx 20.4$), and most are within about 6 of that (SD 6.35). On average the two hemispheres are equally thick ($E[Y] \approx -0.002$), and a typical participant differs by a few percent in either direction (SD 0.038).

**Normal approximation.**
- **ANIMALS:** roughly reasonable. Skewness and excess kurtosis are near 0 and the QQ points lie almost on the line; the highest values (above 38) sit slightly above it. Because $X$ is a discrete count, the normal curve is an approximation.
- **AI:** reasonable only for the central part. The QQ plot is straight between about −2 and 2 theoretical SDs, but there is a heavy left tail (skewness −3.3, excess kurtosis 37, lowest value −0.45, i.e. right hemisphere about 45% thicker). The normal curve is visibly too wide in the center and misses these extreme values, so it is not appropriate for the tails, and the mean and SD of $AI$ are pulled by a few extreme participants.

No formal normality test is used: with $n \approx 1200$ it would reject for tiny departures, so the plots are more informative. The extreme $AI$ values are kept; whether they reflect severe asymmetric atrophy or MRI processing error is not checked here.

## 7. Two Random Variables: Scatter Plot and Covariance (Task 8, C.4)

$X$ = `ANIMALS` (cognitive, UDS) and $Y = AI$ (imaging, MRI), for the 1219 participants with both values. The sample covariance is

$$\widehat{\mathrm{Cov}}(X, Y) = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y) \approx 0.0101$$

![ANIMALS vs asymmetry index](../../figures/phase2/scatter_animals_ai.png)

| Group | $n$ | Mean ANIMALS |
|---|---|---|
| $AI \ge 0$ (left thicker) | 594 | 20.99 |
| $AI < 0$ (right thicker) | 625 | 19.77 |

**Direction.** The covariance is positive: participants whose left hemisphere is relatively thicker tend to name slightly more animals, about 1.2 more on average in the simple split above. The size of the covariance depends on the units of both variables ($Y$ is unitless and varies by only a few percent), so it cannot be judged on its own. The scatter shows the relationship is weak: the cloud is wide with no clear trend, and the few extreme negative $AI$ values have mostly average fluency (about 14 to 36 animals). Standardizing (correlation) and formal inference are left to Phase 4.

**No causal claim.** This is an association in observational data. $AI$ compares hemispheres and does not say which one is thicker or thinner in absolute terms, and age and education, which affect both thickness and fluency, are not yet accounted for.

## 8. Bayes' Theorem (Task 9)

We update the probability of dementia $A$ after observing low fluency $D$, using empirical frequencies among the 1219 participants with a valid `ANIMALS` score:

$$P(A \mid D) = \frac{P(D \mid A)\,P(A)}{P(D \mid A)\,P(A) + P(D \mid A^c)\,P(A^c)} = \frac{0.6825 \times 0.1034}{0.6825 \times 0.1034 + 0.1162 \times 0.8966} = 0.404$$

| Quantity | Value |
|---|---|
| Prior $\hat P(A)$ | 0.103 |
| $\hat P(D \mid A)$ | 0.683 |
| $\hat P(D \mid A^c)$ | 0.116 |
| Posterior $P(A \mid D)$ by Bayes | 0.404 |
| $P(A \mid D)$ counted directly (86 of 213) | 0.404 |

Learning that a participant has low fluency raises the probability of dementia from 0.103 to 0.404, about fourfold, because $D$ is about 5.9 times more common in dementia than outside it. The two computations agree.

**Sensitivity to the prior.**

| Prior $P(A)$ | Posterior $P(A \mid D)$ |
|---|---|
| 0.010 | 0.056 |
| 0.050 | 0.236 |
| 0.103 (this sample) | 0.404 |
| 0.200 | 0.595 |

**Cautions.** Low fluency is not specific to dementia: about 60% of low-fluency participants do not have it, because $A^c$ includes MCI, where low fluency is also common (0.296, Section 3). The prior reflects NACC, a research-center sample with more dementia than the general population, so 0.404 describes this sample and is not the chance of dementia in the general older-adult population.

## 9. Repeated Visits: One Observation per Participant (C.5)

Every probability, mean, variance and covariance in this report assumes each row is an independent observation. The data structure was checked directly:

| | Rows | Unique `NACCID` | Max rows per participant |
|---|---|---|---|
| UDS file | 1237 | 1237 | 1 |
| MRI file | 1237 | 1237 | 1 |
| Analysis data (after Phase 1 cleaning) | 1230 | 1230 | 1 |

**Rule.** Each participant has exactly one row, so the data are cross-sectional: one UDS visit and one MRI measurement per person, already linked in the same row. No participant appears more than once, before or after the merge and cleaning, so no index-visit selection rule is needed and repeated measurements do not violate independence between rows. Had there been several visits, one visit per person (for example the one closest in time to the MRI) would have been kept before computing any probability. Independence across *people* remains an assumption, since participants come from the same research centers.
