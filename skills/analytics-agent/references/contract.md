# Measurement contract

Supply 1–200 cohorts in display order with id, impressions and clicks. Optional pairs are views with watch_seconds and eligible with conversions. Counts are nonnegative integers. Optional retention is a nonincreasing sequence of up to 60 counts beginning with all unique starters, at user-specified common checkpoints. Replays or platform retention percentages need a different model. A zero denominator yields null.

Output includes per-cohort watch hours and mean seconds, conversion, survival and CTR fractions, an ASCII bar chart and contrasts against the first exposed cohort. The [Wilson score interval](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) uses 95% confidence. For independent proportions B minus A, combine the lower Wilson distance of B with the upper distance of A by root sum of squares, reversing for the upper limit. This Newcombe-style interval is unadjusted. Repeated viewers and clustered samples require unit-level inference. A 95% interval does not establish causation.

Optional forecast_impressions multiplies each measured CTR by future exposure, assuming unchanged audience and response. Set equally_spaced true only for chronological periods. The reported slope weights periods equally. Missing rates suppress slope. The median absolute deviation filter is exploratory, ignores sample size and needs at least five nonmissing rates with positive dispersion.

Example groups improve from 10% to 15%, a five-point difference and 50% relative lift. Group B averages 40 seconds per view. Its lower conversion fraction deserves a guardrail check.
