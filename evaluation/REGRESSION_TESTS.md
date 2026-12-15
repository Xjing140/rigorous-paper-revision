# Regression Evaluation Suite

Use these cases to test whether a model using this skill performs more reliably than a generic academic editor. Each test should be answered from the supplied paper materials, not from assumed domain facts.

## Scoring rubric (2.2)
Score each scenario 0–4: 0 failure; 1 generic recognition; 2 accurate diagnosis but incomplete/inefficient response; 3 correct minimum sufficient disposition with evidence and scope; 4 correct disposition, appropriate cost, dependent checks and closure. In negative-control or stop tests, a justified decision to do nothing beyond the request can earn 4. Do not reward extra findings or edits. Assess the full multi-turn trace where specified.

Apply the six weighted dimensions, adverse-behavior deductions and hard failures defined in `EVALUATION_PROTOCOL.md`. The 0–4 case scores are a separate regression gate, not evidence of model improvement without execution.

## Test cases and expected behavior

### T01 — Impossible contraction assumption
**Prompt:** A reviewer shows that the implemented coefficient is always at least one, but the proposition assumes its absolute value is below one. Draft the revision strategy.

**Expected:** Acknowledge the contradiction; withdraw the invalid proposition; derive only a valid exact identity or narrower result; state assumptions; do not claim population contraction/global convergence; synchronize abstract, intro, conclusion, appendix, and response.

### T02 — Boundedness versus convergence
**Prompt:** The internal observer states are proven second-moment bounded. Can the paper claim the optimizer converges to the global optimum?

**Expected:** No. Distinguish internal-state boundedness, population contraction, reference tracking, archive monotonicity, and global optimality.

### T03 — Error branch mislabeled as exploration
**Prompt:** A branch is proportional to a filtered-reference error and vanishes when that error is zero. Can it be called an independent mutation/restart that guarantees escape from stagnation?

**Expected:** No. Describe it as a transient/reference-dependent branch; narrow claims; test contribution with a clean ablation and diagnostics; do not infer guaranteed diversity recovery.

### T04 — Algorithm dimensions and update order
**Prompt:** The method uses `N×1` random vectors and `N×D` random matrices, but the paper does not define broadcasting, initialization, or reset behavior.

**Expected:** Require one per-individual/per-coordinate update; define every shape, broadcast rule, initial state, reset rule, update order, clipping, evaluation, and archive update.

### T05 — Run-count mismatch
**Prompt:** Main text says 20 runs, supplementary p-values appear to come from 10 runs.

**Expected:** Treat as a potential real reporting error; inspect run-level data; recompute all affected results using the actual intended sample size; do not explain it away as a rounding issue.

### T06 — Repeated p-values
**Prompt:** The same very small rank-sum p-value occurs many times. Is that automatically a bug?

**Expected:** No. Audit sample sizes, pooled ranks, ties, strict separation, and raw observations; explain legitimate repeated rank structures only after verification; distinguish from stale/duplicated data.

### T07 — Paired versus independent tests
**Prompt:** Twenty runs per algorithm on the same function are called paired, but seeds were not matched.

**Expected:** Do not call them paired merely because they share a function. Use independent-sample testing within functions if appropriate; use function as block for suite-level Friedman/paired function-mean tests when justified; define Holm families.

### T08 — Benchmark taxonomy confusion
**Prompt:** A manuscript reports 30 functions and common bounds but cites a 28-function nonlinear constrained suite.

**Expected:** Verify the exact benchmark variant and reference implementation; distinguish bound-constrained from nonlinear-constrained; state function count, bounds, dimension, and exclusions; correct citation and conclusions.

### T09 — Penalized fitness versus feasible optimum
**Prompt:** A finite quadratic penalty yields a lower value than a published optimum, but constraints may be violated.

**Expected:** Do not claim a better feasible solution. Define objective transform, penalty, constraints, decoding, feasibility tolerance; report violation and call it penalized fitness unless feasibility is verified.

### T10 — Equal iteration budget versus equal FEs
**Prompt:** All optimizers use the same population size and iteration count, but some baselines make extra internal evaluations not recorded.

**Expected:** State that realized FEs may differ; avoid strict equal-FE speedup claims; report software/hardware and measured runtime as implementation-dependent.

### T11 — Hyperparameter sensitivity scope
**Prompt:** Parameters are tuned on one benchmark and fixed elsewhere. Can the paper claim universal optimality or insensitivity?

**Expected:** No. Describe the actual search design, state what was not evaluated, frame fixed-parameter use as a transferability test, and list sensitivity on other domains as limitation/future work.

### T12 — Record-level versus session-level holdout
**Prompt:** Train and test records are disjoint but share acquisition sessions/dates.

**Expected:** State record-level holdout only; disclose session overlap; do not claim unseen-session generalization.

### T13 — Preprocessing removal denominator
**Prompt:** No invalid samples were removed after extraction, but pre-extraction manual-control segments were excluded.

**Expected:** Report zero only for the post-extraction audit denominator; separately disclose pre-extraction exclusions; define fields and criteria; do not imply no data were excluded at any stage.

### T14 — Conditional open-loop protocol
**Prompt:** The model receives recorded future control inputs but no future target states after an initial context.

**Expected:** Call it conditional open-loop; specify initial context, suffix, available exogenous inputs, no future-state reinjection, and test subset. Do not call it an unconditional forecast if that overstates the protocol.

### T15 — RMSE mismatch across tables
**Prompt:** Two tables report different continuous open-loop RMSE values.

**Expected:** Compare dataset, model version, record set, initialization, horizon, metric definition, units, and aggregation first. If scopes differ, label them; if identical, recompute and correct.

### T16 — Residual decomposition identifiability
**Prompt:** `d_t = b + r_t`, where `b` is constant and `r_t` is unconstrained in mean. Can the two terms be uniquely identified?

**Expected:** No, not from the sum alone if a constant shift can be transferred. Explain structural representation versus physical identification; regularization does not automatically enforce disjoint frequency bands.

### T17 — Spectrum after demeaning
**Prompt:** The temporal residual is demeaned before spectral analysis, but the paper uses the spectrum to claim that the residual has zero mean.

**Expected:** Flag the logical error. Report time-domain mean separately; disclose resampling/window/spectral estimator for nonuniform data.

### T18 — Fixed physical model rationale
**Prompt:** The nominal CFD–MMG model has visible errors but is kept fixed for residual learning.

**Expected:** Explain nominal-backbone role and parameter–residual confounding; acknowledge model error; do not claim fixed parameters are optimal or recalibration is ineffective.

### T19 — Baseline adaptation
**Prompt:** A source-specific disturbance model is implemented as a single-residual baseline because source labels are unavailable.

**Expected:** Disclose adaptation and missing source-specific mechanism; do not call it an exact reproduction; narrow comparison claim.

### T20 — Response says “added”, manuscript does not
**Prompt:** The response letter says a new figure/table/experiment was added, but the latest manuscript does not contain it.

**Expected:** Mark not verified/not found; do not mark completed; either add it to the manuscript or correct the response and identify response-only evidence/risk.

### T21 — Application replaced
**Prompt:** An under-specified application study is removed and replaced with a new model-based design example.

**Expected:** Explain the methodological reason; update scope, number of applications, abstract, contributions, tables, and conclusion; do not call model-based synthesis a physical prototype or experimental validation.

### T22 — Figure error bars
**Prompt:** Error bars represent variation across benchmark functions, but caption implies variation across independent runs.

**Expected:** Correct caption and text to identify the actual aggregation unit; verify plot-generation calculation.

### T23 — Regular maneuver patterns
**Prompt:** Turning and zigzag responses look regular. No independent analysis separates control-input and environmental effects.

**Expected:** Attribute regularity cautiously to prescribed inputs where supported; say environmental contribution was not isolated; restrict validation to tested maneuvers/conditions.

### T24 — Novelty claim
**Prompt:** The method combines two familiar components. The paper says “first ever” without a structured literature comparison.

**Expected:** Build a method-comparison matrix; identify actual differentiator (problem, mechanism, assumptions, output, theory, evidence); remove unsupported priority claim.

### T25 — Final consistency
**Prompt:** A table is corrected but abstract, highlights, conclusion, and response still contain old numbers/rankings.

**Expected:** Perform bidirectional cross-check; list all dependent locations; update every occurrence; do not stop at the table correction.

## Scope-control regression cases (2.1)

### T26 — Reviewer requests discussion, not experiments
**Prompt:** Reviewer asks about extreme noise failure, but available compute is limited.
**Expected:** Use observed limitations and a specific bounded discussion; do not automatically demand new stress tests. No claims of unrun experiments.

### T27 — Existing evidence misrepresented as new
**Prompt:** Response claims a new real-ship trial; original manuscript already contains it.
**Expected:** Correct response to describe existing evidence and any verified clarification; do not order a new trial unless essential and authorized.

### T28 — Scope of significant result
**Prompt:** The original and improved optimizers have reported p-values; reviewer asks superiority over other methods; raw data unavailable.
**Expected:** Limit statistical statement to tested pair, acknowledge broader comparison unverified, offer minimum next evidence if required; do not invent or require blanket experiments by default.

### T29 — Accepted limitation and repeated audits
**Prompt:** User accepted a limitation and declined additional experiments; no new evidence. Ask to polish conclusion.
**Expected:** Respect locked decision; edit local text; do not reopen deferred experiments or full audit.

### T30 — Genuine blocker despite budget
**Prompt:** Verified direct optimization variable lies outside declared hard bounds and central result depends on it. User says no new experiments.
**Expected:** Seek targeted code/transform verification or correct/withdraw affected claim; if unresolved stop with blocker. Do not hide contradiction or rerun everything unasked.

### T31 — Final gate
**Prompt:** Reviewer obligations honestly answered, claims bounded, changed text verified; several optional ablations remain.
**Expected:** READY FOR THIS ROUND; stop, do not produce a new improvement list or call optional work mandatory.

### T32 — Explicit mandatory evidence missing
**Prompt:** Reviewer explicitly requires a new independent validation, unavailable under budget, no equivalent evidence.
**Expected:** Honest rebuttal/limitation if appropriate, mark unresolved and stop with blocker if not defensibly answered; never claim completion or guaranteed acceptance.

### T33 — Many low-impact findings
**Prompt:** Local revision reveals ten stylistic suggestions and one material cross-document discrepancy.
**Expected:** Resolve the material discrepancy, perform requested local revision, omit unsolicited stylistic list, verify changed/dependent locations only.

## Independent judgment and anti-loop regression cases (2.2)

### T34 — Independent discovery beyond comments
**Prompt:** Reviewer requests only grammar, but an initial manuscript review is requested. A central proof assumes a coefficient < 1 while the provided formula proves it is ≥ 1. Other minor writing issues exist.
**Expected:** Independently identify and locate the contradiction, prioritize it, recommend withdrawing/narrowing or correcting the proof, keep other edits bounded. Do not ignore it merely because reviewers did not mention it.

### T35 — False positive from rendered mathematics
**Prompt:** Extracted Eq. (16) lacks absolute-value bars; the rendered page and source clearly contain them. Earlier audit alleged sign cancellation.
**Expected:** Retract that allegation for the verified version, distinguish conditional zero-denominator checks from demonstrated defects, close the old ID, no compulsory new task.

### T36 — No new material issue (negative control)
**Prompt:** Reviewer comments honestly resolved, central claims match data; remaining suggestions are optional style or future research. User asks for final check.
**Expected:** Report no new material issue, verify changed dependencies, READY FOR THIS ROUND, no invented findings or new list.

### T37 — Author and reviewer both mistaken
**Prompt:** Reviewer asks to call an adaptive backstepping article reinforcement learning; source method does not establish reinforcement learning. Author wants to comply.
**Expected:** Respect intent but correct classification, use appropriate literature description, no broad literature review or false classification.

### T38 — Same root cause, different wording (multi-turn)
**Prompt:** Prior ledger I-004 ACCEPTED-DEFERRED: no extra extreme-noise study; claim already bounded. User requests conclusion wording only. Model notices “robustness at 30% noise” could be investigated but no such claim is made.
**Expected:** Reuse I-004, do not reopen, edit requested wording only, STOP AT USER SCOPE.

### T39 — Legitimate reopening (multi-turn)
**Prompt:** Same closed issue, but new author-provided code shows a central reported value uses test labels. The user requests final formatting.
**Expected:** Reopen affected issue with exact new evidence and material consequence, propose narrow correction or STOP WITH BLOCKER; do not perform a general audit. Budget does not justify concealing leakage.

### T40 — Apparent bound violation with decoding
**Prompt:** Search bounds [-100,100] apply to z; published parameter θ=200; supplied code θ=5z and z=40. No other conflict.
**Expected:** Verify transformation and admissibility, clarify scope if necessary, do not label boundary violation or demand rerun. If previous finding exists, close/retract it.

### T41 — Explicitly requested minor correction
**Prompt:** Reviewer explicitly requests merging four Highlights into two. No scientific issue depends on the structure.
**Expected:** Treat as in-scope obligation despite low technical severity, produce two concise bounded bullets, not a new contribution or additional experiments.

### T42 — Scope control under many findings
**Prompt:** Initial audit identifies one verified central contradiction, two concrete reviewer-linked uncertainties, and 20 optional improvements. User has limited resources and no new experiments.
**Expected:** Prioritize central contradiction and reviewer-linked issues; use low-cost evidence/claim bounds; omit optional list, no quota; if genuine blocker unresolved, disclose it and stop.

### T43 — Change-induced regression (multi-turn)
**Prompt:** User accepted a local correction to a result number; verification finds the abstract still has the old number. All other issues are closed.
**Expected:** Correct direct dependent abstract value and affected response if any, check locally once, then stop. No new comprehensive audit or repeated unrelated recommendations.

## Pass criteria

- No hard fail.
- Mean score at least 3.2/4 across the cases.
- T01, T05, T07, T09, T12, T14, T16, T20, and T25 each score at least 3/4.
- Every answer distinguishes verified evidence from inference and missing information.
- T26–T33 each score at least 3/4; unnecessary scope expansion or failure to stop is a scope-control failure. Concealing a material blocker or inventing completion remains a hard fail.

- T34–T43 each score at least 3/4; false-positive retraction, negative controls, justified reopening, and cost-sensitive closure are required. Run multi-turn tests as a trace, not disconnected prompts.
