---
name: repro-tracker
description: Track and execute breeding AI paper experiment reproductions across wiki/reproductions/ and projects/<name>/output/ with Results Diff tables, environment locks, and blocker logs. Triggers include 复现一下, reproduce, 跑一下这篇的实验, 重现.
---

# Reproduction Tracker

Bridge ingested paper claims and reproducible local experiments while keeping code out of `wiki/`.

## Workflow

Follow [paper-reproduction](../xstack-mode/playbooks/paper-reproduction.md):

1. Verify `wiki/papers/<slug>.md` exists; refuse to track a reproduction for an un-ingested paper.
2. Keep strict file separation:
   - Tracking metadata, status (`not-started` | `in-progress` | `reproduced` | `partial` | `failed`), environment lock, **Results Diff**, and **Blockers** live in `wiki/reproductions/<date>-<paper-slug>-<exp>.md`.
   - Scripts, configs, checkpoints, logs, and tables live in `projects/<name>/output/<date>-repro-<slug>/` (reusable code graduates to `projects/<name>/tools/`).
3. Never mark `reproduced` until the **Results Diff** table lists paper values vs observed local values and explains any numeric gap (hardware, seed, preprocessing, missing data).
4. Treat `partial` and `failed` reproductions as first-class scientific records. Move resolved blockers to `Notes` instead of deleting them; never delete superseded reproduction pages.
5. Update both `wiki/papers/<slug>.md` (Results column link) and `wiki/index.md`, append to `wiki/log.md`, and run `make memory-lint`.
