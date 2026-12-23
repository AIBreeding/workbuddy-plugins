# Playbook: Innovation Mining

Synthesize ingested papers within one research direction to surface provenance-backed research gaps and innovation opportunities.

1. Confirm a single direction tag (`gene-mining`, `phenotype-prediction`, or `breeding-platform`) and date window. Do not mix multiple directions in one synthesis.
2. Read `wiki/AGENTS.md` (§Synthesis Page), `../../principle-provenance-or-bust/SKILL.md`, and `../../principle-human-owns-judgment/SKILL.md`.
3. Read `wiki/index.md` to gather all papers in that direction. If fewer than 5 ingested papers exist, stop and report insufficient coverage rather than filling gaps from training memory.
4. Read prior synthesis pages for this direction (append-only; reference or supersede old syntheses, never delete them).
5. Read the direction's paper pages and linked concept/method/debate pages. Synthesize three provenance-backed sections:
   - **Established:** verified findings with `[../papers/<slug>.md] §<section>` citations.
   - **Gaps:** concrete uncovered regimes or inter-paper contradictions with explicit citations showing which papers omit or conflict on the point.
   - **Innovation Opportunities:** actionable proposals derived directly from listed gaps and aligned with team strengths.
6. Write `wiki/syntheses/<date>-<direction>-<topic>.md` with `Methodology Notes` populated and `Team Commentary` left explicitly blank for human prioritization.
7. Update `wiki/index.md`, append to `wiki/log.md`, and run `make memory-lint` plus provenance verification via `provenance-auditor`.

**Reply:** covered paper count, synthesis file path, top gaps and opportunities with citations, and auditor verdict.
