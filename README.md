# Rigorous Paper Revision

**Independent scientific review · Minimum sufficient revision · Disciplined closure**

[简体中文](README.zh-CN.md) · [Skill instructions](SKILL.md) · [Changelog](CHANGELOG.md) · [Evaluation](evaluation/EVALUATION_PROTOCOL.md)

![Version](https://img.shields.io/badge/version-2.2.0-blue) ![Regression scenarios](https://img.shields.io/badge/regression%20scenarios-43-blue) ![License](https://img.shields.io/badge/license-pending-lightgrey)

An evidence-first Agent Skill for manuscript review, peer-review responses, scientific auditing and academic revision. Designed for researchers with limited time and resources: independently identify real problems, then select only the work necessary for the current revision round.

> The ability to discover a hundred problems does not imply a duty to fix a hundred problems.

## What it does

- Independently challenges central claims, even when reviewers missed them.
- Separates verified errors, unverified discrepancies, legitimate limitations and preferences.
- Prioritizes material problems; prefers existing evidence, local edits and justified scope limits over new research.
- Audits mathematical proofs, algorithms, experiments, statistics, physical models and time-series/ML protocols.
- Verifies response-letter claims against manuscript changes and preserves LaTeX semantics.
- Tracks decisions with stable issue IDs, avoids reopening closed issues without new material evidence, and stops at the round boundary.

## Quick start

For a host supporting the Agent Skills directory format, clone or download the repository and install the **whole repository folder** as a skill named `rigorous-paper-revision` using the host's documented installation method. `SKILL.md` is the entry point; keep its relative reference and evaluation paths intact. Host-specific discovery, permissions and execution vary. This package is instructions and templates, not a standalone app or a trained model.

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/rigorous-paper-revision.git
cd rigorous-paper-revision
```

Replace the placeholder URL after publishing your own repository. In a chat environment without skill installation, provide `SKILL.md` and the relevant referenced modules as files, and request that the assistant follow them. Follow the host's file-access and privacy rules.

Example prompt:

```text
Use Rigorous Paper Revision 2.2 for this manuscript revision.
Independently identify material scientific issues, prioritize reviewer
obligations, and use the minimum sufficient remedy. Do not add new
experiments without authorization. Respect closed decisions and stop
once the current round is defensible. Diagnose in Chinese; draft
manuscript edits and reviewer replies in publication-ready English.
```

Supply the latest editable manuscript and rendered PDF, reviewer comments, response letter, and relevant evidence. Include the original version only when comparing changes, and the [decision ledger](references/decision-ledger-template.md) when resuming work across sessions. Never assume persistent memory.

## Workflow

```mermaid
flowchart TD
    A[Agree scope and evidence] --> B[Independent material-issue discovery]
    B --> C[Verify and deduplicate findings]
    C --> D[Select minimum sufficient remedy]
    D --> E[One consolidated revision]
    E --> F[Targeted verification]
    F --> G{Round defensible?}
    G -->|Yes| H[Ready for this round: stop]
    G -->|No; material blocker| I[Stop with blocker and minimum missing evidence]
```

Full audit is opt-in; routine local edits do not restart full review. Serious integrity issues must still be disclosed. See [scope and stop policy](references/scope-and-stop.md).

## Repository layout

```text
rigorous-paper-revision/
├── SKILL.md                      # Agent entry point
├── README.md                     # English documentation
├── README.zh-CN.md                # Chinese documentation
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── references/                   # Specialist modules and generalized examples
├── evaluation/                   # 43 scenarios and evaluation protocol
├── examples/                     # Starter task prompts
├── scripts/validate.py           # Structural checks
├── docs/                         # Publishing / licensing guidance
└── .github/                      # CI and issue templates
```

## Evaluation and limitations

The [43 regression scenarios](evaluation/REGRESSION_TESTS.md) are designed tests, not completed independent model evaluations. The [evaluation protocol](evaluation/EVALUATION_PROTOCOL.md) specifies a six-dimension weighted rubric, behavior deductions, hard failures and held-out comparison design. No measured 100× improvement, acceptance guarantee or A/B result is claimed.

Run the dependency-free structural checks with Python 3:

```bash
python scripts/validate.py
```

These checks verify required files, frontmatter, referenced paths, scenario IDs and excluded artifact types. They do not test scientific judgment or model performance. GitHub Actions runs the same checks on pushes and pull requests.

## Research privacy and licensing

The public bundle contains generalized examples rather than source manuscripts, review letters, raw results or private datasets. Review all contents for confidentiality and third-party rights before publishing. Do not submit confidential materials to issues or pull requests. See [publishing checklist](docs/PUBLISHING.md).

**License pending owner approval.** No open-source license is granted by this package. A proposed MIT template is provided in `docs/LICENSE-MIT.template`; complete it and place it at the repository root as `LICENSE` only if you have the rights and choose to grant that license. See [contributing](CONTRIBUTING.md).
