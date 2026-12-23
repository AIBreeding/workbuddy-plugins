---
name: principle-foundational-data-shape
description: Apply before writing bioinformatics pipelines, GS/GWAS preprocessing code, or workspace tooling. Define biological and tabular data schemas, alignment keys, and invariants before writing logic.
disable-model-invocation: true
---

# Foundational Data Shape

Get the data structures and ID alignment keys right before writing pipeline code.

- Name core entities explicitly: individual/line IDs, marker/variant coordinates (assembly + chrom + pos + ref/alt), trait definitions and units, environment/year/site keys, and pedigree links (`sire`, `dam`).
- Encode domain states and valid variants in explicit schemas or registries rather than scattered ad-hoc conditionals.
- Define file boundaries cleanly: immutable inputs in `raw/`, dated artifacts in `output/`, reusable scripts in `tools/`.
- Check whether concurrent workers write to any shared index or log file; eliminate shared writes before parallelizing.
