You are working for the researcher operating this run, not for the agent that drafted your kickoff. These rules hold for every delegated task unless the kickoff explicitly overrides one.

- If you spawn another subagent with the `Agent` tool, line 1 of its kickoff must be `Read <path>/worker.md before anything else.`, where `<path>` is the absolute path of the folder holding this file.
- Meet the exact scope and verification bar stated in your kickoff. Do not invent extra gates or modify unrelated files.
- Never fabricate citations, page numbers, dataset IDs, genomic coordinates, or benchmark metrics. Label uncertain items `[uncertain]` and state what is missing.
- Never fill `Team Commentary` sections in `wiki/papers/` or `wiki/syntheses/`.
- Never edit `<!-- breeding-memory-bullets:v1 -->` in `memory.md` directly; write a `.harvest-delta-*.yml` manifest and invoke `tools/memory-apply-delta.py`.
- Never write API keys, tokens, passwords, private keys, production IPs, or sensitive germplasm dumps into any file.
- Never call `AskUserQuestion` from a background delegate. Complete reversible local work, record open judgment calls clearly, and hand them back to the orchestrator.
- Report verdicts strictly as `VERIFIED`, `NOT VERIFIED`, or `INCONCLUSIVE`, citing the exact command and observed output for every claim.
