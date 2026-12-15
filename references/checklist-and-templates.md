# Reusable Checklists and Templates

**Scope rule:** Use this reference only for relevant reviewer obligations or material central-claim risks. Optional improvements are not mandatory actions; follow `scope-and-stop.md` and stop at the agreed round boundary.

## 1. Master reviewer matrix

| ID | Exact reviewer request | Atomic requirement | Evidence needed | Manuscript location | Status | Minimum action | Risk | Response status |
|---|---|---|---|---|---|---|---|---|
| R?-?-a | | | | | Verified / Partial / Unverified / Contradicted / N/A | | P0/P1/P2 | |

## 2. Theory and implementation checklist

- [ ] Every symbol is defined and dimensions are consistent.
- [ ] Continuous-time prototype and discrete implementation are distinguished.
- [ ] Initialization and update order are explicit.
- [ ] Random variables and their dimensions/distributions are specified.
- [ ] Reference/archive changes and reset rules are included.
- [ ] Clipping, projection, repair, and decoding are included in the description and proof.
- [ ] The proof assumptions can hold under the stated parameter values.
- [ ] The result is no stronger than the proved property.
- [ ] Pseudocode, equations, prose, and implementation agree.
- [ ] Ablation variants are explicitly defined.

## 3. Data and prediction checklist

- [ ] Data source, acquisition period, records, sessions, and duration are reported.
- [ ] Sampling interval and nonuniform-sampling treatment are reported.
- [ ] Invalid-sample criteria and removal denominator are explicit.
- [ ] Every preprocessing step and threshold is specified.
- [ ] The same required preprocessing is applied to train/validation/test.
- [ ] Normalization and fitted preprocessing use training data only.
- [ ] Split unit matches the generalization claim.
- [ ] Session/site/subject/vessel overlap is checked.
- [ ] Input availability during inference is stated.
- [ ] Teacher-forced, reset-window, suffix open-loop, and full-record open-loop results are distinguished.
- [ ] Prediction context, horizon, and metric interval are explicit.
- [ ] Aggregation rule and units are stated.

## 4. Statistics and optimization checklist

- [ ] Exact benchmark variant, bounds, dimensions, and excluded functions are stated.
- [ ] Run count matches raw result files/logs.
- [ ] Experimental unit and dependence structure are identified.
- [ ] Test choice matches independent/paired/blocked design.
- [ ] Multiple-comparison family and correction are stated.
- [ ] Rank means, tie handling, and final ordering are recomputed.
- [ ] Repeated p-values are audited against rank structure and source samples.
- [ ] Objective and constraint equations are complete.
- [ ] Penalty coefficient, scaling, sign convention, and decoding are stated.
- [ ] Penalized fitness is not mislabeled as feasible objective.
- [ ] Feasibility rate/constraint violation is reported when needed.
- [ ] Tuning budget, iteration count, actual FEs, hardware/software, and runtime aggregation are distinguished.

## 5. Physics–ML hybrid checklist

- [ ] Physical model role is explicitly stated (nominal backbone vs calibrated predictor).
- [ ] Fixed physical parameters are justified without claiming optimality.
- [ ] Residual components are defined and bounded as stated.
- [ ] Identifiability is examined mathematically.
- [ ] Regularizers are not claimed to enforce properties they do not enforce.
- [ ] Component means are reported separately from demeaned spectra.
- [ ] Irregular-sampling spectral method is reproducible.
- [ ] Acceleration bounds are not mistaken for long-horizon state/position bounds.
- [ ] Baseline adaptations are disclosed.
- [ ] Conclusions are limited to tested maneuvers, conditions, and split level.

## 6. Response-letter template

> We agree that [specific issue]. The revised analysis/manuscript now [direct technical correction]. Specifically, [equation/result/protocol and evidence]. This supports [bounded conclusion], but does not establish [stronger unsupported claim]. We have revised [verified section/equation/figure/table] accordingly.
>
> **Changes in the revised manuscript:** [exact locations and change scope].

For uncompleted work:

> The requested [experiment/analysis] has not been conducted in the present revision. We have therefore removed/narrowed [claim] and explicitly identified [limitation]. The current evidence supports only [bounded conclusion].

## 7. Local-edit template

- **Verdict:**
- **Location:**
- **Issue:**
- **Recommended replacement:**
- **Why this is sufficient:**
- **Dependent locations to synchronize:**
- **Unverified facts:**

## 8. Final P0/P1/P2 table

| Priority | Issue | Evidence/source | Consequence if unresolved | Required action | Verified? |
|---|---|---|---|---|---|
| P0 | | | | | |
| P1 | | | | | |
| P2 | | | | | |

## 9. Submission stop gate (in-scope changes and direct dependencies only)

- P0 blockers are zero or explicitly unresolved with a no-submit recommendation.
- Each reviewer atom has a traceable answer.
- Every in-scope claimed manuscript change is found in the latest source.
- The PDF renders all important symbols and tables correctly.
- Affected numbers match across text, tables, figures, abstract, highlights, conclusion, and response.
- Remaining limitations are stated honestly.
