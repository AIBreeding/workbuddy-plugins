---
name: principle-reproducibility-by-default
description: Apply to every experiment, paper reproduction, data query, or analysis report. Pin seeds, environment lockfiles, input checksums, dataset contracts, and exact rerun commands.
disable-model-invocation: true
---

# Reproducibility by Default

An analysis that cannot be rerun from its logged artifacts is not finished.

- Record repository commit SHA, Python/R version, lockfile (`uv.lock` or package versions), hardware specs, random seeds, and exact CLI invocation.
- Track binary raw files (PDFs, genotype dumps) through immutable `raw/` storage plus SHA256 pointers (`wiki/raw/manifest.yml` or checksum manifests) rather than ad-hoc local copies.
- Separate immutable inputs (`raw/`) from dated deliverables (`output/<YYYY-MM-DD>-<type>-<slug>.<ext>`) and reusable library code (`tools/`).
