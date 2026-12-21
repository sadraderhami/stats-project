# Semantic fluency and brain asymmetry across diagnostic groups

*Phase 3 · Sampling, estimation and statistical inference · Track C*

## How much of what we observed in Phases 1 and 2 can we confidently generalize beyond our sample?

In Phase 1, participants in the Normal group named about ten more animals in a minute than participants in the Dementia group. In Phase 2, we found that a thicker right side in the selected language regions was more common among participants with dementia. Would both patterns hold in another group of people recruited under similar conditions?

**The evidence is strongest for fluency.** Diagnosis accounted for about 27% of the observed variation in fluency, compared with less than 1% of the variation in signed brain asymmetry. The estimated difference in how often the right side was thicker was too imprecise to establish which group has the higher population proportion.

#### Table 1. What changed when we accounted for sampling uncertainty?

| Earlier observation | What Phase 3 adds |
|---|---|
| Fluency averages differed across the three diagnostic groups. | The data strongly support a difference in at least one group mean. Individual scores still overlap across groups. |
| Average left and right thickness looked almost equal. | The interval for the mean paired difference includes zero. People with opposite patterns can cancel each other out. |
| A thicker right side was more common in Dementia. | The sample gap was 8.28 percentage points. The interval allows both equal rates and a considerably higher rate in Dementia. |

### Which population do these conclusions describe?

The National Alzheimer’s Coordinating Center (NACC) combines records from US research centers. Volunteers and clinic referrals may differ from other older adults. Our estimates apply most directly to people who would enter a similar study and meet the same data and diagnostic criteria.

> The project asks whether the relationship between thickness and fluency differs by diagnosis. Group comparisons give us a reason to investigate that question within each group. They cannot establish that the right hemisphere compensates for changes on the left.

---

## Who contributes to each estimate?

*Study population and estimates · Tasks 1, 3, C.1 and C.2*

We linked the Uniform Data Set (UDS) clinical records to the MRI measurements by participant ID. All 1,237 people appeared in both files. We used the UDS diagnosis and excluded the seven people in the separate “impaired, not MCI” category. The three groups we compare are Normal, mild cognitive impairment (MCI) and Dementia. This left **1,230 distinct participants**, each contributing one linked record.

We treated fluency codes of 95 or higher and education code 99 as missing. Eleven people lacked a valid fluency score. Their MRI measurements still inform the imaging estimates. For the Montreal Cognitive Assessment (MoCA), we excluded nine scores outside 0 to 30 and retained 241 fractional scores within that range. The provider filled in some missing UDS values by imputation.

### How we measure asymmetry

For each hemisphere, we averaged cortical thickness across the pars opercularis, pars triangularis and superior temporal cortex. We then divided each person’s left-minus-right difference by their average thickness across the two sides. This gives a unitless **asymmetry index (AI)**. Positive values indicate a thicker left side and negative values a thicker right side.

#### Table 2. Estimated means among comparable participants with valid measurements

| Measure | Valid n | Sample mean | 95% confidence interval |
|---|---:|---:|---:|
| Fluency (animals in 60 s) | 1,219 | 20.36 | 20.01 to 20.72 |
| MoCA (points) | 1,221 | 24.38 | 24.13 to 24.63 |
| Left thickness (mm) | 1,230 | 2.4578 | 2.4505 to 2.4650 |
| Right thickness (mm) | 1,230 | 2.4618 | 2.4551 to 2.4685 |
| Signed AI (unitless) | 1,230 | −0.00193 | −0.00404 to 0.00018 |

*Each sample mean estimates the corresponding population mean. We used two-sided 95% Student’s t intervals and treated participants as independent.*

The average AI corresponds to a rightward difference of about 0.19% of bilateral mean thickness. The interval extends just above zero. A population with no average directional preference remains compatible with these observations.

> A near-zero mean can arise in two very different ways. Everyone could be nearly symmetric, or people could have substantial differences in opposite directions. A signed mean alone cannot distinguish the two.

---

## How precise is a mean of 20.36 animals?

*Sampling and uncertainty · Tasks 2, 3 and C.2*

Individual fluency scores varied by about 6.35 animals around the sample mean, measured by their standard deviation (SD). The estimated standard error (SE) of the mean was only 0.18 animals. The first number describes differences between people. The second describes how much the mean would vary across repeated samples.

![Sampling distributions for groups of 30, 100 and 500](../../figures/phase3/sampling_distribution.png)

*Figure 1. Each panel contains 10,000 sample means drawn with replacement from the 1,219 valid scores. The dashed line marks 20.36 animals. All three panels use the same axes.*

The centers barely move as the sample size increases. The histograms narrow because an unusually high or low score has less influence on a larger sample mean. The simulated SE fell from 1.150 animals at 30 participants to 0.637 at 100 and 0.284 at 500. Treating the observed scores as the population for this experiment predicts almost the same values (1.159, 0.635 and 0.284).

### What the 95% interval covers

Using all 1,219 valid scores gives a margin of error of about 0.36 animals. If we repeatedly sampled 1,219 independent participants under the same model and built an interval each time, about 95% of those intervals would contain the population mean. Individual scores can fall well outside 20.01 to 20.72, as the group distributions on page 6 illustrate.

### Why the MRI intervals look so narrow

A width of 0.00423 AI units looks tiny beside 0.713 animals. Dividing each width by its own SD puts both near **0.112 SD**. For these t intervals, the SD cancels after this division. The remaining small difference comes from the sample sizes. The MRI estimate gains no special precision simply because its raw numbers are smaller.

> The simulation holds the source of the data fixed. Drawing larger samples from a research center can make an estimate more precise while leaving the center’s recruitment bias intact.

---

## Does one side tend to be thicker?

*Independent and paired comparisons · Tasks 4, 5, 6 and C.3*

We examined three exploratory comparisons. For each, the null hypothesis is a zero population difference and the alternative allows a difference in either direction. We used a 5% threshold per test. We assume independent participants and preserve the pairing between the two hemispheres of the same person. Table 4 on page 7 gives the estimates and intervals together.

### 1. Do the Normal and Dementia groups differ in mean AI?

![Mean AI and 95% confidence intervals by group](../../figures/phase3/ai_by_diagnosis.png)

*Figure 2. The dots are group means and the bars are 95% confidence intervals. The vertical line marks equal average thickness on both sides. The horizontal axis is unitless.*

The Dementia group is smaller (131 versus 847) and more variable (SD 0.048 versus 0.031). Its mean is therefore less precise. Welch’s test allows each group its own variance. The direct interval for Normal minus Dementia runs from −0.00414 to 0.01287, so the population gap could go either way. This interval answers the comparison more directly than the overlap of the two bars.

### 2. Within a person, is the left side thicker on average?

We subtracted right thickness from left thickness for each person before taking the mean. This preserves the link between the two measurements. Across all 1,230 pairs, the left side averaged 0.00404 mm thinner. The paired t interval includes zero. In the notebook’s quantile plots, the most negative differences fall well below the reference line. A few participants therefore have an outsized influence on the average.

### 3. Is a thicker right side more common in dementia?

The right side was thicker in 77 of 131 participants with dementia (58.78%) and 555 of 1,099 without dementia (50.50%). Here we combine Normal and MCI, as in Phase 2. Pearson’s chi-square test assesses independence between diagnosis and the sign of AI. All expected counts exceeded 63. The 95% interval for the proportion gap extends from −0.78 to 16.86 percentage points. Counting signs discards the size of each difference, so this question can yield a different answer from comparing means.

---

## Does the choice of average matter?

*Participant-level bootstrap · Tasks 7 and C.5*

An unusually negative AI can pull a group mean downward while barely changing the middle-ranked score. In the Normal group, the lowest AI was −0.386, more than twelve group SDs below the mean. We retained the observation and asked how the comparison would look if we summarized each group by its median.

![Intervals for the Normal minus Dementia differences in mean and median AI](../../figures/phase3/bootstrap_intervals.png)

*Figure 3. Each dot is the Normal minus Dementia difference in unitless AI. The horizontal bars show 95% intervals. The dashed line marks a gap of zero. Compare the two rows for each statistic first.*

### Changing the interval method makes little difference

For the mean gap of 0.00436, the bootstrap interval (−0.00390 to 0.01297) closely matches Welch’s interval. Both cross zero. For the median gap of 0.00850, the percentile interval (0.00097 to 0.01543) and the normal approximation using the bootstrap SE (0.00070 to 0.01631) both sit just above zero.

### Changing what we measure matters more

The data suggest a higher population median AI in the Normal group. The result is exploratory because we examined several comparisons and the lower limit is close to zero. A higher midpoint can coexist with uncertainty about the mean when the two distributions have different tails.

**How we resampled.** Each of 10,000 repetitions drew 847 Normal and 131 Dementia participants with replacement within their groups. Each draw kept the person’s diagnosis and MRI measurements together. The middle 95% of the resampled gaps gives the percentile interval. This is especially helpful for the median, whose standard error depends on how densely values cluster near the midpoint.

---

## How much do the three groups overlap?

*One-way analysis of variance · Tasks 8 and C.4*

For each outcome, a one-way analysis of variance (ANOVA) tested whether all three population means were equal against the alternative that at least one differed. We used a 5% level per test. Each participant belonged to one group. We checked the distributions and compared their spreads before interpreting the tests.

![Fluency and AI distributions across three diagnostic groups](../../figures/phase3/anova_groups.png)

*Figure 4. Each box spans the middle half of the scores. Its center line marks the median. Dots beyond the whiskers show individual extremes. The left panel shows animals named in 60 seconds and the right shows unitless AI.*

#### Table 3. Counts, means and within-group standard deviations

| Diagnosis | Fluency n | Mean (SD), animals | AI n | Mean (SD), AI |
|---|---:|---:|---:|---:|
| Normal | 843 | 22.32 (5.43) | 847 | 0.00013 (0.03051) |
| MCI | 250 | 17.85 (5.56) | 252 | −0.00765 (0.05119) |
| Dementia | 126 | 12.27 (5.26) | 131 | −0.00423 (0.04778) |

**Fluency.** The average gap between Normal and Dementia is about ten animals, roughly twice a typical within-group SD. The group spreads are similar, as the median-centered Levene test also suggests. The ANOVA provides strong evidence that the means differ somewhere. The overlapping scores caution against inferring a person’s diagnosis from their score alone.

**Asymmetry.** The boxes overlap near zero. MCI has the lowest mean and a long left tail. Its SD is about 1.7 times that of the largest group, Normal. Levene’s test gives strong evidence against equal variances. With such different group sizes, the classical ANOVA can overstate the evidence for a difference. We treat the AI result as exploratory.

---

## How large are the differences?

*Statistical evidence and practical importance · Tasks 5, 6, 8, 9 and C.3*

The clearest contrast in the results is between the last two rows. Both ANOVA tests give p-values below 0.05. Yet the differences between group means account for more than a quarter of the variation in fluency and less than one hundredth of the variation in signed AI.

#### Table 4. Hypothesis tests, effect estimates and 95% confidence intervals

| Comparison | Test statistic | Effect | 95% interval | p-value |
|---|---|---:|---:|---:|
| AI, Normal minus Dementia | Welch t = 1.014 | 0.00436 | −0.00414 to 0.01287 | 0.3124 |
| Thickness, left minus right | Paired t = −1.658 | −0.00404 mm | −0.00882 to 0.00074 | 0.0976 |
| Right thicker, dementia minus no dementia | Pearson χ² = 3.211 | 8.28 pp | −0.78 to 16.86 | 0.0731 |
| Fluency by diagnosis | F(2, 1216) = 220.60 | 26.62% | 22.56% to 30.46% | <0.001 |
| AI by diagnosis | F(2, 1227) = 4.42 | 0.71% | 0.034% to 1.84% | 0.0123 |

*The first two effects are mean differences. The third is a difference in percentage points (pp), with a Newcombe interval using Wilson limits. For ANOVA, eta squared measures the share of variation associated with diagnosis. Its intervals use the noncentral F distribution at the observed group proportions. The AI interval shares the equal-variance limitation on page 6.*

### How surprising is the observed AI gap?

For the first row, if population mean AI were equal, about 31% of repeated samples under the Welch model would yield a test statistic at least this extreme in either direction. A result like ours is quite plausible under that assumption. Under the corresponding null hypotheses, differences at least as extreme as those observed would occur about 9.8% of the time for paired thickness and 7.3% for the comparison of proportions.

### Why does the three-group test give a smaller p-value?

Welch’s test compares Normal with Dementia only. The ANOVA adds MCI, the group with the lowest average AI. It asks whether any mean differs, without identifying which pair differs. Its sensitivity to unequal variances gives us a further reason to be cautious.

### Is a gap of 0.00436 large?

Dividing by the pooled within-group SD of 0.03333 gives **Cohen’s d of 0.131**, about one eighth of an SD. The 95% bootstrap interval runs from −0.117 to 0.395. The interval includes zero and allows a larger positive gap. We recalculated both the gap and the pooled SD in each resample. The larger group contributes more to this reference scale, so we retain Welch’s separate variances for testing. These data alone cannot establish clinical importance.

---

## What can we carry forward?

*Discussion, limitations and the next research question*

**For similarly recruited participants, the strongest conclusion concerns fluency.** The group differences are large relative to the spread of scores and remain clear after allowing for sampling uncertainty. Cognitive performance also contributes to diagnosis. Some of this separation may therefore reflect how the groups were defined.

The evidence on brain asymmetry is more limited. We can estimate the overall signed mean quite precisely, yet the gap in how often the right side is thicker could be negligible or substantial. These estimates concern different features of the same measurements. Reporting only one would hide that distinction.

### Why a small group difference leaves the main question open

Consider two groups with the same average AI. In one group, people with relatively thicker left language regions might consistently name more animals. In the other, fluency might be unrelated to the left-right balance. Comparing the two average AI values would miss that difference entirely.

Phase 1 found a weak positive correlation between left superior temporal thickness and fluency (r = 0.206). In Phase 2, people with a thicker or equally thick left side averaged 20.99 animals, compared with 19.77 for those with a thicker right side. Both comparisons pooled the diagnoses. Given the large fluency differences on page 6, the mix of diagnoses could influence both observations.

### What would narrow the uncertainty?

Phase 4 will compare the thickness-fluency relationship within diagnostic groups, accounting for age, sex, education and average thickness across both sides. At a fixed average thickness, does a greater left-side advantage accompany better fluency? We will compare that association directly across groups. The smaller Dementia sample may limit how precisely we can estimate the differences.

Each participant contributed a single linked record. We cannot observe an individual shifting from left to right over time. The UDS file also contains imputed values that we treated as fixed, which may make some intervals too narrow. Resampling cannot correct for recruitment bias or recover the uncertainty in those values.

> Even a stronger right-sided association in an impaired group could reflect greater left-sided thinning. Establishing compensation would require evidence about how brain activity and performance change together.

*Sources and reproducibility. Course-provided NACC UDS and MRI subset. Earlier observations come from the Phase 1 and 2 reports. See notebooks/phase3.ipynb for the analysis and diagnostics. Resampling used seed 42.*
