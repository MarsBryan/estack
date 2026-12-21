# eStack repository instructions

This repository maintains reusable embedded engineering workflows, not product firmware. Keep Skills concise, independent of vendor SDKs, and consistent with playbooks and the hierarchical knowledge index (knowledge/README.md). Use evidence-based verification. Install requirements.txt in an isolated environment; run `python tools/check.py` and `python -m unittest discover -s tests -v` before delivery. Do not add secrets or pretend a simulated flash is a hardware test.

## Engineering behavior

Apply these principles proportionately to task complexity and risk.

### Think before coding

- Identify relevant assumptions, platform constraints, and unknowns before implementation.
- Resolve material ambiguity with the user; explain consequential tradeoffs rather than silently choosing.
- Inspect existing code, knowledge, and workflows before introducing a solution.

### Simplicity first

- Implement only what the task requires. Prefer existing mechanisms and the smallest sufficient design.
- Avoid speculative features, configuration, abstractions, and dependencies.
- Preserve necessary safety checks and documented hardware constraints.

### Surgical changes

- Keep each change traceable to the requested outcome and follow existing conventions.
- Avoid unrelated refactoring, formatting, or cleanup.
- Remove unused elements introduced by your own changes; report unrelated findings separately.

### Goal-driven execution

- Define observable acceptance criteria before substantial implementation. For multi-step tasks, pair each step with a verification method.
- Reproduce defects where feasible, verify fixes, and check relevant regressions.
- Use existing gates, tools, and evidence collection where applicable; iterate within the authorized scope and report blockers rather than claiming success.
- Distinguish source inspection, build, simulation, and physical hardware evidence. Report unexecuted checks explicitly.

## Inspiration

The four principles are adapted in original wording for embedded engineering from [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/skills/karpathy-guidelines/SKILL.md), published under MIT according to its skill metadata. These are behavioral instructions, not runtime enforcement.
