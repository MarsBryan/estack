# eStack repository instructions

This repository maintains reusable embedded engineering workflows, not product firmware. Keep Skills concise, independent of vendor SDKs, and consistent with playbooks and the hierarchical knowledge index (knowledge/README.md). Use evidence-based verification. Install requirements.txt in an isolated environment; run `python tools/check.py` and `python -m unittest discover -s tests -v` before delivery. Do not add secrets or pretend a simulated flash is a hardware test.
