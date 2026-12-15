# Physics–ML Hybrid Models and Time-Series Evaluation

**Scope rule:** Use this reference only for relevant reviewer obligations or material central-claim risks. Optional improvements are not mandatory actions; follow `scope-and-stop.md` and stop at the agreed round boundary.

## 1. Data provenance and split hierarchy

Report:
- acquisition source and period;
- number of raw sessions/voyages/subjects/sites/vessels;
- number of extracted records/conditions and duration distribution;
- sampling interval distribution, missingness, duplicates, and invalid-sample rules;
- exact train/validation/test counts at the complete independent unit;
- whether sessions or higher-level groups overlap across subsets.

A record-level split only establishes record-level holdout. If records from the same acquisition session/date appear in training and testing, do not claim unseen-session generalization. State the overlap and the narrower valid scope.

## 2. Preprocessing audit

For every operation specify:
- the field affected;
- the criterion/threshold;
- whether it changes features, labels, or only time alignment;
- whether it is applied consistently to train/validation/test;
- whether any fitted statistic is learned only from training data;
- number and proportion of removed samples/records, with denominator and stage clearly named.

Common checks:
- non-finite required fields;
- timestamp sorting and duplicate removal;
- resetting time origin;
- retaining actual nonuniform sampling intervals;
- angle unwrapping;
- dead-zone threshold and units;
- resampling/interpolation;
- normalization and quality weights;
- manual-control or non-target segment exclusion.

Do not report “zero samples removed” without defining whether the denominator is raw voyages, extracted segments, or retained maneuvering records. Distinguish pre-extraction exclusions from post-extraction invalid-sample removal.

## 3. Leakage and causal availability

For each input, identify whether it is available at prediction time. Distinguish:
- observed initial context;
- recorded exogenous controls/environmental inputs available during rollout;
- future target states that must not be re-injected;
- post-hoc quality labels or diagnostics unavailable online.

Check that test suffix data are not used for normalization, model updates, residual initialization, hyperparameter selection, early stopping, or calibration unless explicitly part of the stated protocol.

## 4. Prediction protocol vocabulary

Use exact terms:
- **Teacher-forced / one-step**: true previous states are supplied at every step.
- **Reset-window**: each window starts from a measured state; errors do not accumulate across windows in the same way as one long rollout.
- **Continuous open-loop**: initialize once, then recursively propagate without injecting future measured target states.
- **Suffix open-loop**: use an initial context, then score the remaining suffix.
- **Full-record open-loop**: initialize from the record start and propagate across the full record.
- **Conditional open-loop**: controls/environmental inputs remain supplied during rollout, but future target states are not.

For every result state:
- context length and physical duration;
- prediction horizon and scoring interval;
- state reset policy;
- input availability during rollout;
- whether parameters are updated;
- dataset subset and number of records;
- aggregation rule.

## 5. Metrics and aggregation

These are not interchangeable:
- mean of per-record RMSEs;
- RMSE pooled over all samples;
- first-N-second trajectory RMSE;
- suffix trajectory RMSE after initialization;
- reset-window RMSE;
- full-record continuous state RMSE.

Name the exact metric and interval in equations, text, captions, and tables. Reconcile apparent differences by checking scope before calling them errors; if scopes are identical, recompute.

## 6. Fixed physical backbone

If the physical model is fixed, explain whether it is:
- a nominal dynamic backbone;
- a calibrated predictor;
- a feature generator;
- a physical prior/constraint;
- a common reference for residual learning.

A defensible rationale for fixing parameters may be to avoid confounding between physical-parameter updates and learned residual corrections. This does not imply the original parameters are optimal or that recalibration is ineffective.

For CFD-derived parameters, report the solver, governing equations, turbulence closure, near-wall treatment, free-surface model, boundary conditions, grids/motion treatment, numerical schemes, time integration, pressure–velocity coupling, propulsion treatment, and which settings apply to hull versus propeller. Do not transfer a propeller turbulence model to the hull without evidence.

## 7. Residual decomposition and identifiability

Suppose `d_t = b + r_t`, where `b` is condition-wise constant and `r_t` varies with time.

Check whether a constant shift `c` can be moved between components:

`d_t = (b + c) + (r_t - c)`.

If both representations remain admissible, the decomposition is not uniquely identifiable from the sum alone. Then:
- call it a structured parameterization/representation, not unique physical source identification;
- distinguish a constant/zero-frequency basis from a claim that the temporal branch is high-frequency or zero-mean;
- state exactly what amplitude, smoothness, and bias penalties constrain;
- do not claim strict non-overlapping frequency bands unless enforced and proven.

To characterize components empirically:
- show representative time histories of each component and their sum;
- report component means separately;
- if spectra are computed after demeaning, report the means separately because the DC component is removed;
- disclose irregular-sampling treatment, interpolation/resampling, window, spectral estimator, and frequency resolution;
- summarize across records with a stated statistic;
- keep diagnostic evidence distinct from ablation evidence of predictive contribution.

## 8. Scope and generalization

Regular turning or periodic zigzag behavior may be driven by prescribed inputs; it does not establish stable environmental conditions. If environmental contributions are not independently measured or analyzed, say they are not separated.

Limit conclusions to evaluated maneuvers, environmental conditions, data-quality grades, split unit, and input availability. Nonperiodic maneuvers, abrupt environmental changes, stronger sea states, unseen sessions, new vessels, or deployment settings remain unverified unless directly tested.

## 9. Baseline adaptation

When a baseline is adapted because its original inputs/labels are unavailable:
- describe the adaptation;
- preserve the original method's essential mechanism where possible;
- disclose which source-specific components were removed or approximated;
- do not call it an exact reproduction;
- narrow claims to the implemented reference.

## 10. Ablation interpretation

Ablation evidence supports the intervention actually performed. If removing a condition embedding, residual branch, or physical term changes model capacity or training, disclose it. A short-window metric can favor one variant while long-horizon open-loop metrics favor another; interpret the metric that matches the paper's central objective.
