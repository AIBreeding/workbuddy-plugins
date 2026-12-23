# Playbook: Paper Deep Dive

Deliver a five-module breeding-focused deep read of one paper in conversation without writing files to disk.

1. Acquire and read the paper source (local PDF, URL, arXiv/DOI, `wiki/papers/<slug>.md`, or user-pasted text).
2. Read `../../paper-triage/SKILL.md` (Deep Read section) and `../../principle-biology-before-architecture/SKILL.md`.
3. Produce the five numbered sections in fixed order using plain text math (no LaTeX; write `h²`, `r(GEBV, TBV)`, `σ²_G`, `G×E`):
   - **1. Task & Challenge:** formal input/output definition and breeding-specific bottlenecks (marker density, population structure, G×E, reference size, `h²`, inbreeding, compute).
   - **2. Insight & Methodology:** first-principles question behind the idea plus 1-3 structured innovations (`[Problem] -> [Mechanism] -> [Why it works]`).
   - **3. Engineering Pragmatism:** reproduction cost (compute, reference panel, field phenotyping, multi-omics dependencies), plug-and-play fit into GS/GWAS pipelines, and open-source code/data status.
   - **4. Limitations & Low-Hanging Fruits:** failure regimes (out-of-distribution environments, small/inbred panels, complex polygenic traits, polyploidy) plus 2-3 concrete micro-innovation directions, explicitly naming the highest-leverage one. Mark speculative extensions `[inferred]`.
   - **5. Takeaway:** one sentence naming the single design idea most worth adopting.
4. Keep output in chat only. Do not create files in `wiki/` or `projects/`. If the user asks to archive the paper afterward, switch to [paper-wiki-ingest](./paper-wiki-ingest.md).

**Reply:** the five numbered sections directly, with zero filler.
