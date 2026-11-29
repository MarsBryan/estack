# eStack repository instructions

Reusable embedded engineering workflows, not product firmware.

- Skill/playbook changes: follow [agent-writing rules](docs/agent-writing.md) and preserve accepted [ADRs](docs/adr/README.md).
- Knowledge changes: follow [knowledge index](knowledge/README.md).
- Data or CLI changes: consult [contracts](docs/architecture/data-contracts.md) and [execution](docs/architecture/execution-layer.md).
- Before delivery, install requirements.txt in an isolated environment; run `python tools/check.py` and `python -m unittest discover -s tests -v`. Report actual results; simulation is not hardware evidence. Keep secrets out of Git.
