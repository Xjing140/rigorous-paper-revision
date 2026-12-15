# Contributing

The goal is to improve scientific judgment and reduce unnecessary author workload, not maximize the number of findings.

- Open a focused issue describing the observed behavior, expected behavior, minimal reproducible synthetic input, and relevant skill version.
- Do not include confidential manuscripts, peer-review correspondence, personal data or unpublished experimental results.
- Prefer one targeted rule change with a regression scenario. Test both false positives and missed material issues; preserve scope and stopping behavior.
- Run `python scripts/validate.py` before submitting changes. If adding regression scenarios, update the expected ID range, documentation and protocol deliberately.
- Model-performance claims require actual recorded runs and independent evaluation, not package checks.

Licensing is pending owner approval. Before accepting external contributions, the repository owner should establish a license and contribution terms. Until then, do not assume that submitted code/text is licensed for redistribution.
