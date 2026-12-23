---
name: principle-prevent-data-leakage
description: Apply whenever splitting breeding datasets, preprocessing genotypes or multi-omics features, or auditing GS/GWAS predictive performance. Prevent train-test leakage and enforce realistic breeding splits.
disable-model-invocation: true
---

# Prevent Data Leakage

Genomic and breeding datasets contain hidden relatedness, repeated environments, and sequential generations that make naive random splits overestimate accuracy.

- Fit marker QC (MAF, missingness, HWE), genotype imputation, feature scaling, PCA, feature selection, and target normalization strictly inside each training fold.
- Choose CV schemes that match deployment reality: leave-family-out, CV1 (untested lines in tested environments), CV2 (incomplete field trials), leave-environment-out, or forward-generation holdout. Disclose full-sib or clonal overlap explicitly if random K-fold is used.
- Keep final holdout generations or test trials completely untouched during hyperparameter tuning and model hillclimbing.
