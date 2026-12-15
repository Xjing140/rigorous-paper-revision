# Publishing and Maintenance Guide

This document describes the procedures for maintaining, validating, and publishing releases of Rigorous Paper Revision.

Repository: https://github.com/Xjing140/rigorous-paper-revision

## 1. Project and License Information

- Project: Rigorous Paper Revision
- Current release: v2.2.0
- Default branch: `main`
- License: MIT License
- License file: `LICENSE`

The MIT License in the repository root governs the distribution of this project.

Before publishing new materials, ensure that you own or have obtained the necessary permissions for all included content.

Do not use outdated license templates or retain contradictory license statements in project documentation.

## 2. Pre-Publication Confidentiality Review

Before uploading changes or publishing a new release, review the complete set of files being added or modified.

In particular, check for:

- Unpublished manuscripts and revised manuscript files.
- Response-to-reviewers documents.
- Reviewer reports and editorial correspondence.
- Personal information, private email addresses, and submission identifiers.
- Unpublished experimental data and proprietary datasets.
- Unauthorized figures, tables, supplementary files, and third-party materials.
- Credentials, access tokens, passwords, and other secrets.

Check both filenames and actual file contents.

Common research file extensions requiring attention include:

- `.pdf`
- `.docx`, `.doc`
- `.tex`, `.bib`
- `.xlsx`, `.csv`
- `.mat`, `.h5`, `.pkl`
- `.eml`

These extensions are not inherently prohibited. They require review to determine whether their contents are appropriate for public distribution.

Generalized or anonymized examples should not be assumed safe automatically. Distinctive research details may still identify confidential work.

Automated validation cannot establish confidentiality clearance, ownership, or permission to redistribute third-party materials. Human review remains necessary.

## 3. Repository Validation

Before committing changes, run the following commands from the repository root:

```bash
python scripts/validate.py
git diff --check
git status --short
```

Review the output and inspect all added, modified, and deleted files.

For important changes, also review:

```bash
git diff --stat
git diff
```

Ensure that:

- All required skill modules are present.
- Markdown references and internal links are valid.
- Regression test identifiers are consistent.
- Documentation matches the actual repository structure.
- No obsolete templates or contradictory instructions remain.

## 4. Evaluation and Quality Assurance

Repository validation and scientific performance evaluation are different activities.

Structural validation checks the organization and consistency of repository files.

Model-level evaluation requires actual recorded model runs.

When making claims about improved scientific reasoning, revision quality, or model performance, provide appropriate evaluation evidence.

For substantial behavioral changes:

- Run relevant regression scenarios.
- Check for false positives and missed material issues.
- Evaluate whether the changes increase unnecessary revision workload.
- Verify that historical decisions and stopping conditions remain respected.
- Document important limitations and unresolved issues.

Do not describe successful structural validation as proof that all regression scenarios or model-level evaluations have passed.

Refer to `evaluation/EVALUATION_PROTOCOL.md` and `evaluation/REGRESSION_TESTS.md` for the evaluation framework.

## 5. Documentation and Version Management

When preparing a new release:

- Update `CHANGELOG.md`.
- Update the version information in relevant documentation.
- Ensure that the English and Chinese README files are consistent.
- Verify that the LICENSE information is correct.
- Remove obsolete instructions and outdated references.
- Document significant behavioral changes and known limitations.

Use semantic versioning where appropriate:

- MAJOR: incompatible changes to the skill architecture or behavior.
- MINOR: substantial new capabilities or compatible feature additions.
- PATCH: corrections, documentation updates, and compatible refinements.

Keep version numbers consistent across the README, changelog, release tag, and relevant metadata.

## 6. Publishing a New Release

After completing validation and review, publish a new release through GitHub.

Recommended procedure:

1. Commit the reviewed changes to `main`.
2. Confirm that GitHub Actions validation succeeds.
3. Review the final repository contents.
4. Update the changelog.
5. Create a version tag, such as `v2.3.0`.
6. Create a GitHub Release associated with that tag.
7. Include a concise description of changes, evaluation evidence, and known limitations.

Example Git commands:

```bash
git add .
git commit -m "Prepare release v2.3.0"
git push origin main

git tag -a v2.3.0 -m "Rigorous Paper Revision v2.3.0"
git push origin v2.3.0
```

Replace the example version number with the actual release version.

Do not create a release solely because documentation or repository metadata has changed. Use a release when there is a meaningful versioned update.

## 7. Handling Accidental Disclosure

If confidential research material, personal information, credentials, or unauthorized third-party content is discovered in the public repository:

1. Assess the exposed material immediately.
2. Restrict public access temporarily if necessary.
3. Remove the exposed material from the repository.
4. Review the Git history, not just the current branch.
5. If credentials were exposed, revoke or rotate them immediately.
6. Follow GitHub's documented procedures for removing sensitive information from repository history.
7. Assess whether forks, cached copies, or other distributions may retain the material.
8. Document the incident and preventive measures.

Deleting a file in a new commit does not remove its contents from previous Git commits.

Do not assume that changing repository visibility or deleting the current file alone permanently eliminates previously exposed information.

## 8. Maintenance Philosophy

The objective is to maintain a reliable, useful, and scientifically responsible research assistant.

Avoid unnecessary complexity and documentation expansion.

Prioritize:

- Scientific reliability.
- Evidence-based decisions.
- Confidentiality and responsible data handling.
- Minimum sufficient revision.
- Reproducible evaluation.
- Long-term maintainability.

Discover broadly. Prioritize carefully. Revise efficiently. Stop at the right time.
