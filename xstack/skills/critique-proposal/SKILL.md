---
name: critique-proposal
description: Four-part adversarial critique for grant proposals, breeding plans, experimental designs, or manuscript drafts (Claims, Gaps, Internal Consistency, Top 3 Recommendations). Triggers include let's explore, 深挖一下, 这份方案怎么看, 这份申请书怎么看, 帮我消化一下.
---

# Critique Proposal

Run a disciplined four-part critical audit of a long proposal, breeding program plan, technical spec, or manuscript draft. Do not summarize and do not open with politeness padding.

## Required Output Structure

Output exactly these four numbered sections in order:

1. **Claims (论点核查):**
   - Extract each factual, genetic, statistical, or timeline claim.
   - Tag each `verified`, `unverified`, or `assumption`.
   - Quote the exact source excerpt rather than paraphrasing loosely.
2. **Gaps (缺口分析):**
   - List concrete questions the document fails to answer.
   - Name the exact stakeholder (e.g., NSFC/MOST reviewer, field breeding director, bioinformatician, data custodian) and their specific question (sample size power, G×E validation sites, seed cost, marker platform, baseline GBLUP comparison, data ownership).
3. **Internal Consistency (内部一致性):**
   - Surface direct contradictions across sections (conflicting sample sizes, marker counts, trait definitions, timelines, budgets, or statistical assumptions).
   - Quote both conflicting passages side by side.
4. **Recommendation (优先修改建议):**
   - One focused paragraph naming the **3 highest-leverage fixes** required before the document is shared with its next reader. State directly what is wrong and why.

## Rules

- No performative praise ("This is a solid draft, just a few thoughts").
- No vague hedging ("you might consider"). State concrete defects directly.
- Never dump 15 minor edits into section 4; pick the 3 changes that move the decision most.
