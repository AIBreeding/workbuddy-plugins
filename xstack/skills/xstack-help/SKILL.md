---
name: xstack-help
description: Recommend the right xstack playbook, skill, or principle for a breeding AI research or engineering task and return a ready-to-run prompt. Use for /xstack-help or when unsure which xstack command fits.
disable-model-invocation: true
---

# xstack Help

Help the researcher pick the exact playbook or skill inside `xstack` without dumping the whole catalog.

## Steps

1. Identify the user's goal (literature scan, single-paper deep read, wiki ingest, experiment reproduction, innovation gap scan, GS modeling, GWAS gene mining, proposal critique, metric hillclimb, pipeline engineering, wiki/memory lint, or session harvest).
2. Read `../xstack-mode/SKILL.md` to confirm the exact playbook or standalone skill name.
3. Reply with:
   - **Recommended entry:** one slash command (`/xstack-mode ...` or a standalone skill such as `/paper-triage`, `/wiki-reason`, `/gs-benchmark-audit`, `/critique-proposal`, `/repro-tracker`).
   - **Why it fits:** one sentence tied to their concrete task.
   - **Ready-to-paste prompt:** one concise prompt specifying direction/dataset/date window/acceptance gate where needed.
   - **Workspace check note:** mention `/setup-xstack` only if they have not verified `breeding-ai-workspace` readiness yet.
