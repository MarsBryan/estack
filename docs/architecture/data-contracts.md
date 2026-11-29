# Data Contracts 1.0.0

V0.2.0 implementation detail under ADR-002/003/007/008. JSON Schema Draft 2020-12; validate using jsonschema and PyYAML (requirements.txt). Independent contract version 1.0.0 is not eStack VERSION.

| Contract | Instance | Purpose |
| --- | --- | --- |
| project | .estack/project.yaml | Fixed eStack ref, domains, platform, commands, constraints |
| state | .estack/tasks/<task-id>/state.json | Identity, phase, risk, context, gates, required checks, blocker and next action |
| evidence | .estack/evidence/<evidence-id>.json | One verification observation, linked by task/check ID |

## Version and compatibility

Every instance has schema_version (exact string 1.0.0). The bundled schemas accept only that version, reject absent/unknown versions and unknown fields; no silent coercion, migration or fallback. Future changes require an explicit compatibility/migration design and tests; preserve old data, migrate a copy and revalidate before replacing. Even a different patch version is rejected until explicitly supported. eStack ref is separately pinned to a full lowercase 40-character commit or exact vX.Y.Z tag; prefer immutable commit IDs. A null ref is a draft, not a resolved version. Resolution and verification of that ref is future integration work.

## Initialization and readiness

Copy templates/AGENTS.md (merge existing), project.yaml, task.md and state.json as needed. R0/R1 default no task persistence; R2 task.md; R3 additionally state.json. Template null fields, empty lists and CREATED are structurally legal but not ready for execution. Fill target platform, project name, ref and necessary tool commands before executing. A tool is null or a nonempty argv list, never a shell string. cwd is relative to target project root by convention; confinement, executable trust, authorization and null-command blocking must be enforced by the execution layer. flash_requires_approval cannot be disabled. Existing run.py uses its separate legacy JSON config; this contract validator does not invoke it or convert configuration.

Task state enums: CREATED, PLANNED, EXECUTING, VERIFYING, COMPLETED, BLOCKED, PARTIAL. FAIL is a verification/execution result, not a task phase. Gate enums: PENDING, PASS, FAIL, BLOCKED, NOT_APPLICABLE. Verification enums: PASS, FAIL, NOT_RUN, BLOCKED, NOT_APPLICABLE. Gate NOT_APPLICABLE and unexecuted verification statuses require reasons. Non-CREATED state requires ID/type/risk; BLOCKED requires blocker and next action. These are structural conditions, not the state-transition graph.

Evidence is per observation; required_checks identify mandatory checks by ID, level and criterion. Gate evidence_ids reference evidence IDs, not file contents. Evidence includes source, timestamp, expected/actual, refs and context. PASS/FAIL require actual result and references; TOOL PASS requires command and zero exit status, which alone does not prove success. HUMAN records identify operator/source; references are project-relative by convention. Context hashes (Git commit, worktree/config/artifact SHA-256), board and other relevant identity distinguish stale evidence. Null means unknown, not a wildcard. Hash canonicalization, required context by level, uniqueness/referential checks, path safety, gate applicability, authorization, state transitions, evidence validity and atomic updates belong to stage 5. A schema-valid COMPLETED or PASS can still be semantically invalid; never use validation alone as approval.

## Validation

Install dependencies in a virtual environment:

    python -m pip install -r requirements.txt
    python tools/validate.py project templates/project.yaml
    python tools/validate.py state templates/state.json
    python tools/validate.py evidence path/to/evidence.json
    python -m unittest discover -s tests -v

Read-only validator: 0 valid structure, 1 schema invalid, 2 parsing/read error. Strict UTF-8 JSON/YAML data; duplicate/non-string keys, YAML aliases, non-JSON types and non-finite numbers rejected. Dates in YAML that should be strings must be quoted. RFC 3339 date-time format checked. Errors report JSON path and failing rule rather than input values. Schemas are local with no remote references.

No changes to approved ADR direction. Dependency ranges, draft policy, exact version matching and concrete fields are implementation choices; lock resolved dependencies for reproducible distribution in integration stage.
