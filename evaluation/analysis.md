# D. Retest before rollout

The variant produced 16 more clicks but only one more completion in this synthetic randomized experiment. Both rates use all 400 independent viewer assignments per arm.

| Outcome | Control | Variant | Difference in percentage points (95% CI) |
|---|---|---|---|
| Clicks (primary) | 28/400 (7.00%) | 44/400 (11.00%) | +4.00 (+0.043 to +7.957) |
| Completions (secondary) | 14/400 (3.50%) | 15/400 (3.75%) | +0.25 (−2.34 to +2.84) |

~~~text
Clicks per 100 assignments
Control  #######      7
Variant  ########### 11
~~~

The unpooled Wald intervals compare variant minus control without multiplicity adjustment. The click estimate (+57.1% relative, standard error 2.019 percentage points) barely clears zero at the lower confidence limit. A negligible gain remains plausible. Completions (+7.1% relative) could fall or rise appreciably.

No practical threshold was supplied. Before a fresh randomized test, specify the minimum worthwhile click gain and maximum acceptable completion loss. Size the test for both, fix the stopping rule and use equal follow-up. Roll out only if both lower confidence bounds clear their thresholds.
