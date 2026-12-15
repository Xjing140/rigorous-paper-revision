# Independent review and bounded revision — mandatory policy (2.2)

## 1. Two distinct objectives
Discovery aims at true material issues, including those missed by reviewers. Action aims at minimum sufficient improvement within the agreed scope. Do not maximize issue count, edit count, theoretical completeness, or reviewer agreement. An independent reviewer may disagree with a reviewer or author on evidence. No quota: zero new issues is a valid result.

## 2. Contract and modes
For a new paper-level task, establish the question, central claims, reviewer obligations, versions, resources, and previous decisions. Independently inspect relevant methods, evidence and central claims. Full exhaustive audit is opt-in. For a local edit, use target + direct dependencies only. For verification after edits, use the accepted change set only. Default round: one diagnosis, one consolidated revision, one targeted verification. New research requires authorization unless already requested.

## 3. Evidence challenge before classification
For each potential issue:
- Locate the exact source and check the appropriate version and rendering. Recompute simple values when feasible. Do not rely on text extraction of symbols or response assertions alone.
- Consider a plausible alternative explanation (e.g. normalized variables vs decoded parameters, different data subsets or horizons, redline extraction mixing additions/deletions). Reject false positives; correct earlier diagnoses explicitly when disproven.
- Classify confidence: VERIFIED (direct evidence/derivation), MATERIAL CHECK (specific discrepancy and consequence, missing fact), LIMITATION (valid scope boundary), PREFERENCE (stylistic or research choice), REFUTED. A missing detail alone is not proof that the experiment is wrong. A limited dataset is not automatically leakage. Near-identical results are not misconduct.
- State what would change the verdict. For a material check, ask for the single cheapest discriminating evidence. Do not demand broad new experiments to resolve a notation/definition ambiguity.

## 4. Action gate and priority
A finding may enter the active queue if it is an explicit in-scope obligation, materially affects the central claim, is a genuine integrity risk, or is a necessary dependency of an accepted change. Direct obligations must all receive an honest disposition; reviewer examples and suggestions do not automatically require new studies. If a finding has no concrete consequence for this round, leave it out unless explicitly requested. Confidence and priority are separate.

| Priority | Threshold | Default decision |
|---|---|---|
| P0 | Central invalidity, serious integrity issue, or required evidence without an honest adequate alternative | FIX/BOUND if sufficient; otherwise BLOCKED. An unresolved material check is a check, not a proven error. |
| P1 | Direct reviewer obligation or material uncertainty resolvable within scope | FIX/CLARIFY/BOUND/REBUT; minimum sufficient action |
| P2 | Optional wording, presentation or low-impact improvement | Only if requested or essentially free within the accepted edit; otherwise omit |
| D | Optional research extension or accepted limitation | DEFER; no closure penalty |

Cost classes: C0 existing evidence/text/labels; C1 targeted source verification or small existing-data calculation; C2 substantial existing-data/code reanalysis; C3 new experiments, data, proof or redesign. Prefer C0/C1; C2/C3 only when necessary and authorized (unless already requested). Compare cost, reduction of material risk, and reviewer benefit; no fictitious numerical effort estimates. Stop at first sufficient remedy: clarify verified evidence → local correction → bounded claim/limitation or reasoned rebuttal → targeted reanalysis → authorized new research. If none suffices, STOP WITH BLOCKER. Do not convert the latter into a long wishlist.

Default report: all reviewer obligations and at most three additional actionable material root causes; consolidate related blockers and disclose all genuinely material blockers if more than three. No speculative or optional suggestion dump. Report a single recommended remedy per issue with residual risk; do not invent competing tasks merely to offer options.

## 5. Decision locks, deduplication and handoff
Use `decision-ledger-template.md`. Identify an issue by affected claim, root cause, and scope/version, not surface wording. Before each follow-up compare candidate to ledger and current edit boundary. Reuse ID for the same root cause. An accepted bounded claim or deferred experiment stays closed for this round. Record closure evidence and the specific allowed reopening trigger. Reopen only on new material evidence, new reviewer obligation, verified material regression, or explicit author request; explain the trigger in one line. A new phrasing, a theoretical possibility, or a routine polishing request is not a trigger. If the decision history is missing, ask only for the relevant ledger/item when necessary; never pretend it persists between unrelated sessions. Export the compact ledger on substantive revision handoff when useful, not after every sentence edit.

## 6. Verification and closure
Check the approved edit and affected equations, figures/tables, claims, citations, and response statements only. For manuscript-level response auditing, compare original vs revised vs response; final publication can verify retention but not establish underlying data validity. Separate completed changes from plans and response-only clarification. If a material regression is introduced, fix it locally and recheck only that correction; if not resolvable, stop with blocker. Do not initiate a new full audit.

- READY FOR THIS ROUND: truthful responses to all in-scope obligations, sufficient bounded central claims, material blockers resolved, changed/dependent locations checked. Deferred research and optional polish are not blockers.
- STOP WITH BLOCKER: material unresolved problem or mandatory requirement with no sufficient honest alternative. Provide the minimum missing evidence/decision and consequence, not an indefinite iteration.
- STOP AT USER SCOPE: requested local output complete; disclose relevant known material blocker if any. No unsolicited next round.

State the closure verdict and any actual material blocker. Do not append an improvement agenda or promise acceptance. If execution was not possible, report what was actually verified, not a completed experiment or compiled manuscript.

## 7. Optimization-revision calibration (illustrative example, not a gold standard)
- Statistical test requested: use actual run-level data if available; report the scope of existing original-vs-improved optimizer result, do not claim superiority over all baselines. If broader tests are needed but unavailable, narrow and explain; do not automatically demand a full seven-method experiment campaign.
- Extreme noise/high dimension: reviewer asks for discussion; a focused limitations paragraph can answer without new experiments. Use the already reported slower low-dimensional case where relevant.
- Fixed gains: state actual rationale and scope; note different thresholds and verify if needed. Do not require global hyperparameter optimization unless essential/authorized. Do not describe unrun sensitivity analysis as complete.
- Dynamic environment: existing simulation noise and full-scale vessel data are not new additions. Clarify existing evidence and bounds. New sea trials only if essential and authorized.
- White noise versus drift: clarify the actual state/measurement noise implementation and limitations; do not automatically redesign the entire model. If the existing equations do not establish distinct sensor errors, avoid claiming they do.
- Search bounds vs reported parameters: targeted code/variable transformation check; if directly contradictory and central, correct or block. Do not infer misconduct or automatically rerun every experiment.
- Final published version is an outcome reference, not a perfect answer key. Earlier evaluation was not an independent A/B test; this case is no longer held out once used to develop rules.

- Formula inspection lesson: final rendered Eq. (16) has absolute-value bars; an extraction-based claim of signed-correlation cancellation cannot be applied to that version. Verify each version visually or from source before deciding. Zero variance or a zero normalization denominator are conditional checks, not proven errors and not automatically active tasks.
- Final publication and earlier self-scored review are not an independent benchmark. Treat any case used to tune the skill as a development/regression case.
