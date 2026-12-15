# Contributing

Thank you for your interest in improving Rigorous Paper Revision.

The goal of this project is to improve scientific judgment, identify genuine research problems, and reduce unnecessary author workload — not to maximize the number of findings or revision tasks.

Contributions that improve scientific reliability, evidence-based reasoning, decision quality, and disciplined stopping are especially welcome.

## 1. Ways to Contribute

You can contribute by:

- Reporting incorrect or inconsistent skill behavior.
- Identifying missed material scientific issues or false-positive findings.
- Improving scientific auditing and evidence verification rules.
- Improving revision prioritization and workload control.
- Adding well-designed regression test scenarios.
- Improving documentation, examples, and usability.

## 2. Reporting Issues

When opening an issue, please provide:

- The relevant skill version.
- A clear description of the observed behavior.
- The expected behavior.
- A minimal reproducible synthetic example.
- The scientific or practical impact of the issue.

Please distinguish genuine scientific errors from optional improvements, subjective preferences, and reasonable research limitations.

## 3. Research Confidentiality and Data Protection

**Do not upload or include confidential or unpublished research materials in public issues, pull requests, discussions, or examples.**

This includes, but is not limited to:

- Unpublished manuscripts and revised manuscripts.
- Response-to-reviewers documents.
- Confidential reviewer comments and editorial correspondence.
- Author, reviewer, or editor personal information.
- Submission IDs, private email addresses, and confidential identifiers.
- Unpublished experimental data, proprietary datasets, and research attachments.
- Figures, tables, or supplementary materials that have not been authorized for public distribution.

Use synthetic, generalized, or explicitly authorized examples when demonstrating problems or proposing improvements.

Removing names alone does not necessarily make research material safe to publish. Distinctive combinations of experimental conditions, numerical results, figures, and research details may still identify unpublished work.

Contributors are responsible for ensuring that submitted materials do not violate confidentiality obligations, intellectual property rights, or third-party permissions.

## 4. Contribution Principles

We prefer focused, evidence-based improvements over unnecessary expansion.

Please follow these principles:

- Prefer one targeted rule change over broad rewrites.
- Include regression scenarios when changing important behavioral rules.
- Test both false positives and missed material issues.
- Preserve independent scientific judgment.
- Preserve minimum sufficient revision and workload control.
- Respect historical decisions and established stopping conditions.
- Avoid introducing rules that encourage repetitive reviews or endless revision cycles.

A contribution should improve the quality of decisions, not simply increase the number of checks or instructions.

## 5. Testing and Validation

Before submitting a pull request, run:

```bash
python scripts/validate.py
```

When modifying regression tests or evaluation rules:

- Update the relevant test scenarios.
- Maintain consistent test identifiers.
- Update the evaluation protocol when necessary.
- Clearly distinguish structural validation from actual model-performance evaluation.

Passing the repository validation script does not establish scientific correctness or prove model-level performance improvements.

Claims about improved model performance must be supported by recorded runs and appropriate independent evaluation.

## 6. Pull Request Guidelines

Please keep pull requests focused and explain:

1. What problem is being addressed?
2. Why does it matter?
3. What changes have been made?
4. What evidence supports the change?
5. Which regression scenarios were added or modified?
6. What possible side effects or limitations remain?

Avoid including confidential research materials in pull request descriptions or attachments.

## 7. License and Contribution Terms

This project is distributed under the MIT License. See the `LICENSE` file in the repository root.

By intentionally submitting a contribution for inclusion in this repository, you agree that your contribution may be distributed under the repository's MIT License, unless a separate written agreement states otherwise.

You confirm that you have the necessary rights and permissions to submit the contribution and that it does not knowingly violate third-party intellectual property rights or confidentiality obligations.

Contributors retain their respective copyright ownership, subject to the license granted for their contributions.

## 8. Final Principle

The project values scientific rigor, practical judgment, and responsible use of research resources.

The ability to identify many potential problems does not imply an obligation to fix all of them.

Discover broadly. Verify carefully. Prioritize scientifically. Revise efficiently. Stop at the right time.
