# Writing for agents

Adapted from [writing-for-agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) and [skill mechanics](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL-MECHANICS.md).

1. Identify invocation branches and authoritative sources. Write one short trigger per distinct branch. Keep the eight Skills model-invocable: embedded-mode routes autonomously.
2. Put ordered actions first, each with a checkable completion criterion. Keep universal constraints inline; link conditional reference with an explicit trigger.
3. Use Risk, Gate, Evidence, Baseline, BLOCKED and PARTIAL consistently. Prefer positive instructions; keep safety guardrails.
4. Remove duplicate rules, stale caches of CLI/schema details and no-op instructions; retain domain-specific checks.
5. Verify links, compatibility and required files. Compare actual Harness behavior against [decision cases](../tests/decision-layer-cases.md) and [knowledge cases](../tests/knowledge-cases.md). Brevity alone is not success.

## Ownership

| Concern | Authoritative source |
| --- | --- |
| Routing, risk, gates, persistence policy, exit | [embedded-mode](../skills/embedded-mode/SKILL.md) |
| Task-specific activities | [playbooks](../playbooks/) |
| Verification levels, status and evidence semantics | [verify](../skills/verify/SKILL.md) |
| Instance fields and values | [schemas](../schemas/) |
| CLI, state transitions and fingerprints | [execution layer](architecture/execution-layer.md) |
| Knowledge loading and promotion | [knowledge index](../knowledge/README.md) |
| Project commands, board, SDK, thresholds | Project .estack/project.yaml and authoritative project sources |

ADRs retain decision history. Runtime instructions reference implementation detail on demand.
