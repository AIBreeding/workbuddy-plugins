# Playbook: Genomic Selection Modeling

Design, implement, or evaluate a Genomic Selection (GS) prediction pipeline (GBLUP, ssGBLUP, RR-BLUP, BayesB, ML, or multi-omics DL) with leakage control and honest baselines.

1. **Ground the biological problem first:** Read `../../principle-biology-before-architecture/SKILL.md` and `../../principle-foundational-data-shape/SKILL.md`. Define crop species, trait(s), estimated heritability (`h²`), ploidy, genetic architecture (oligogenic vs polygenic), reference panel size (`N`), marker count (`p`), pedigree availability, and multi-environment (G×E) structure.
2. **Verify data contracts:** Check `docs/data-sources.md` and project `rules.yml` / `memory.md`. Declare dataset IDs, phenotype date windows, and aggregation methods explicitly.
3. **Lock validation design before writing model code:** Read `../../principle-prevent-data-leakage/SKILL.md`. Choose a breeding-realistic CV scheme (random K-fold, CV1/CV2 multi-environment, leave-family-out, or forward-generation split). Ensure MAF/call-rate QC, imputation, PCA, normalization, and kinship/G-matrix steps do not leak test targets or test-set statistics.
4. **Establish the GBLUP / RR-BLUP baseline first:** No complex ML/DL model ships without beating or complementing a properly tuned GBLUP (or ssGBLUP when pedigree is available) on the identical split.
5. **Implement and run:** Delegate modular code changes to `xstack-researcher` when spanning multiple files. Record seeds, environment lock, and exact CLI commands.
6. **Audit metrics and artifacts:** Run `../../gs-benchmark-audit/SKILL.md` and spawn `provenance-auditor` to inspect leakage, bias (regression slope of TBV/phenotype on GEBV), fold variance, and workspace sidecars (`.run.yml`, `.events.ndjson`).
7. **Write governed report:** Save dated report to `projects/<name>/output/<date>-gs-<slug>.md` with dataset IDs, date window, owner/open issues, and passing `make memory-lint` check.

**Reply:** data shape, CV scheme, baseline vs candidate metrics table (mean ± sd across folds + bias slope), auditor verdict, and output artifact paths.
