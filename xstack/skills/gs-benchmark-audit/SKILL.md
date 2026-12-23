---
name: gs-benchmark-audit
description: Audit Genomic Selection, GWAS, and multi-omics benchmark metrics before trusting or reporting them. Checks data leakage, CV realism, kinship/population confounding, GBLUP baseline fairness, calibration bias, variance, and dataset provenance.
---

# GS & Breeding Benchmark Audit

Apply this checklist before reporting or acting on any model accuracy (`r`), `R²`, RMSE, AUC, GWAS hit count, heritability (`h²`), or runtime speedup.

## Mandatory Checks

1. **Leakage check (`../principle-prevent-data-leakage/SKILL.md`):**
   - Were SNP filtering (MAF, missing rate, HWE), genotype imputation, PCA, feature selection, and scaling fit strictly inside each training fold?
   - For multi-environment (G×E) or multi-generation prediction, does the split prevent target-line or target-year leakage (CV1 vs CV2 vs leave-environment-out vs forward-generation)?
   - Are full-sibs or near-clones leaking across random folds without being disclosed?
2. **Baseline fairness:**
   - Is a properly tuned linear baseline (GBLUP / RR-BLUP, or ssGBLUP when pedigree exists) evaluated on the identical folds, traits, and preprocessing?
   - Were hyperparameter budgets and marker sets comparable between baseline and candidate model?
3. **Metric completeness (`../principle-explain-the-metric/SKILL.md`):**
   - Report crop species, trait name, phenotype unit, `h²`, sample size `N`, marker count `p`, CV scheme, mean ± SD across folds/repeats, and calibration slope (`b_1` of observed on GEBV, ideal `1.0`).
   - Check whether predictive ability (`r(y, GEBV)`) is confused with prediction accuracy (`r / sqrt(h²)`).
4. **Statistical & error sanity:**
   - Confirm zero silent NaN drops, silent sample mismatches between genotype and phenotype IDs, or non-converged REML/MCMC runs.
   - Check paired fold differences or statistical significance rather than comparing single-split point estimates.
5. **Governance & provenance:**
   - Confirm dataset IDs match `docs/data-sources.md`, date windows and aggregation rules are stated, and exact rerun commands plus seeds are logged.

## Verdict

Output `VERIFIED`, `NOT VERIFIED`, or `INCONCLUSIVE` with one line of observed evidence per check.
