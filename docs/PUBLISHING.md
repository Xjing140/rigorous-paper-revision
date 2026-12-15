# GitHub publishing checklist / 发布指南

1. Review the public bundle for confidentiality, ownership and third-party rights. Case examples are generalized, but automated validation cannot establish permission.
2. Create a repository named `rigorous-paper-revision`. Keep it private until review is complete. An existing remote README/license may cause a non-fast-forward push; create an empty repository for the commands below.
3. Decide the license. If you own or are authorized to license all included material and choose MIT, fill the copyright owner in `LICENSE-MIT.template`, copy it to the repository root as `LICENSE`, and update the README license note/badge and contribution guidance. Otherwise retain the pending-license state; public visibility alone is not an open-source license.
4. Extract this package and upload the **contents** of the `rigorous-paper-revision` folder, including hidden `.github` and `.gitignore`, into the repository root. Alternatively, in that folder run:

```bash
python scripts/validate.py
git init
git add .
git commit -m "Initial public release of Rigorous Paper Revision 2.2.0"
git branch -M main
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/rigorous-paper-revision.git
git push -u origin main
```

Replace the username placeholder with your actual GitHub username. Authenticate using GitHub's supported method; do not put tokens in the repository. If the repository already exists, clone it and copy these files into its working tree instead of overwriting history.

5. After inspecting the committed files and successful structural CI, optionally publish a release/tag `v2.2.0`. Do not describe structural checks as model benchmark results.

**Suggested description:** Independent scientific peer review and cost-aware paper revision: evidence-first audits, minimal sufficient changes, decision continuity, and disciplined stopping.

**Suggested topics:** `agent-skills`, `academic-writing`, `peer-review`, `research`, `scientific-writing`, `latex`, `prompt-engineering`, `evaluation`.

No raw research files are required by the repository itself. Provide them privately to the assistant when working on an actual manuscript.
