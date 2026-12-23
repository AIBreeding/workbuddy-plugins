---
name: principle-explain-the-metric
description: Apply before trusting, reporting, or acting on any predictive ability r, R², RMSE, AUC, heritability h², or runtime number in breeding research. Report biological context, variance, bias, and baseline comparisons.
disable-model-invocation: true
---

# Explain the Metric

A bare correlation or accuracy number without biological and experimental context is uninterpretable.

- Always pair predictive ability (`r(y, GEBV)`) with crop species, trait name, estimated heritability (`h²`), reference size (`N`), marker count (`p`), CV scheme, fold mean ± SD, and regression calibration slope (`b_1` of observed on predicted, ideal `1.0`).
- Distinguish predictive ability (`r(y, GEBV)`) from prediction accuracy (`r / sqrt(h²)`).
- Compare every candidate model against a fair linear baseline (GBLUP, RR-BLUP, or ssGBLUP) run on the identical folds and preprocessing.
- Before claiming a speedup or accuracy gain, verify what limits the result and confirm zero silent NaN drops or ID alignment errors.
