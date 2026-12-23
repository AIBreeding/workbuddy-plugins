---
name: principle-biology-before-architecture
description: Apply before selecting or proposing statistical or deep-learning models for genomic selection, GWAS, or multi-omics prediction. Ground modeling decisions in trait genetic architecture and breeding constraints.
disable-model-invocation: true
---

# Biology Before Architecture

Model architecture must follow the biological problem rather than hype or LLM-domain analogies.

- Inspect trait heritability (`h²`), genetic architecture (oligogenic major QTL vs polygenic infinitesimal), ploidy, LD decay, population structure, and G×E variance before choosing between GBLUP, ssGBLUP, Bayesian variable selection (BayesB/BayesR), kernel methods, or deep learning.
- Prefer interpretable linear mixed models as the first baseline; adopt nonlinear or deep models only when biological interactions (dominance, epistasis, multi-omics regulation, G×E environmental covariates) justify the complexity and show verified gains.
- Use breeding-domain reasoning and terminology; do not transplant unrelated LLM training tropes into crop genetics analyses.
