# Example B — Physics–ML time-series revision (generalized)

**Scope:** Illustrative hybrid-model review scenario, not a report of a specific vessel, dataset or study. Apply only to relevant material claims and follow `scope-and-stop.md`.

## Diagnostic patterns

1. A fixed physical backbone plus learned residual can be a useful modeling choice without implying that fixed coefficients are optimal. Describe the residual as aggregate model discrepancy unless source-specific disturbance labels establish otherwise.
2. A baseline adapted because original inputs or labels are unavailable is not an exact reproduction. Scope comparative claims to the implementation used.
3. A holdout by complete maneuver or record does not necessarily imply holdout by session, voyage or vessel. Check grouping overlap and state the actual level of independence.
4. Preprocessing reports must specify processing stage and denominator. Earlier exclusions and later invalid-sample removal are different counts. Fit normalization using training data only.
5. A suffix rollout initialized from observed states, with future control inputs available but without re-injecting measured motion, differs from teacher forcing or reset-window evaluation. Define protocol, initialization, horizon and permitted future information.
6. Pooled descriptive metrics including training observations are distinct from held-out test metrics. Reconcile apparent numerical conflicts only after checking sample population, model, units, time horizon, formula and aggregation.
7. A decomposition `d(t) = b + r(t)` with a constant `b` and time-varying `r` is not uniquely attributable: shifting a constant from one branch to the other preserves the sum. Unless additional constraints establish identification, describe structured representation and predictive contribution rather than unique physical or frequency separation.
8. Demeaned spectra exclude the mean; report it separately when relevant. Check sampling regularity and spectral preprocessing. Do not assume a time-varying term is high-frequency.
9. Identify which numerical solver settings and boundary conditions apply to which physical submodel. Do not transfer settings between submodels without evidence.
10. Bound conclusions to the evaluated maneuvers, environment and input availability. Lack of extreme-condition or unseen-vessel tests is generally a limitation, not an automatic new experiment requirement.

## Revision decision

Use precise protocol labels, corrected reporting and bounded claims first. Additional computations or tests are justified only when needed for a material central claim or explicit reviewer obligation. Never copy metrics, dates, settings or data counts from another study.
