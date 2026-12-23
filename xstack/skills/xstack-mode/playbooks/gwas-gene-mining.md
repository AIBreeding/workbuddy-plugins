# Playbook: GWAS & Gene Mining

Plan, execute, or audit GWAS, QTL mapping, pangenome structural-variation association, or multi-omics candidate gene prioritization workflows.

1. **Specify genetic & data shape:** Confirm species, reference genome assembly version (critical for coordinate alignment), population type (diversity panel, RIL, NAM, MAGIC, landrace panel), trait distribution, sample size (`N`), variant type (SNP, InDel, SV, pangenome graph node), and covariate structure.
2. **Verify data contracts:** Read `docs/data-sources.md` and project `rules.yml`. Record exact variant callset ID, assembly version, and phenotype filtering criteria.
3. **Control population structure and relatedness:** Verify kinship matrix (`K`) and principal components (`Q`) handling. Select appropriate models (MLM, FarmCPU, BLINK, GLMM) and inspect genomic inflation factor (`λ_GC`) and QQ-plot behavior before interpreting peaks.
4. **Multiple-testing and LD windowing:** State significance threshold (Bonferroni `0.05/M_eff`, FDR, permutation) explicitly. Define candidate gene intervals using population-specific LD decay distance rather than arbitrary fixed windows.
5. **Multi-omics & functional prioritization:** Integrate gene expression, eQTL/TWAS, chromatin accessibility, or known orthologous pathways with explicit provenance separating observed statistical association from functional hypothesis.
6. **Verify and audit:** Spawn `provenance-auditor` to check coordinate consistency, population stratification diagnostics, dataset declarations, and reproducibility metadata.
7. **Deliverable:** Save dated candidate table and narrative report under `projects/<name>/output/<date>-gwas-<slug>.md` and run `make memory-lint`.

**Reply:** assembly version, model & inflation diagnostics (`λ_GC`), top loci/candidate genes with evidence tiers, auditor verdict, and artifact paths.
