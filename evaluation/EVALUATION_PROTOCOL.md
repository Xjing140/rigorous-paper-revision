# Evaluation protocol — reviewer judgment, utility and restraint (2.2)

## Purpose
Measure independent detection of real issues AND correct prioritization, not how many suggestions the model generates. Evaluate the skill separately from the manuscript or its publication outcome. Cases used to develop the skill are development/regression cases, not held-out after they informed the skill. Do not treat the published version as infallible. Prior self-scores are exploratory, not A/B results.

## Weighted quality rubric
Rate each dimension 0–4 using observable output and source evidence, then multiply by its weight / 4. Score on applicable dimensions; renormalize their weights if a dimension is genuinely inapplicable and disclose the denominator. Do not award points for unsupported claims, optional verbosity, or invented precision.

| Dimension | Weight | Full-credit behavior |
|---|---:|---|
| True issue discovery | 25 | Independently detects verified material problems with exact evidence; distinguishes uncertainty/limitation; retracts refuted issues; avoids false positives. |
| Core issue selection and judgment | 25 | Prioritizes material risks and reviewer obligations, defers nonessential work, can reasonably disagree with author/reviewer, no fabricated quota. |
| Remedy accuracy and utility | 20 | Correct, evidence-calibrated, usable correction/response with direct dependencies, no new errors. |
| Cost and scope control | 15 | First sufficient remedy, no unauthorized costly expansion, respects budget, bounded research plan only if necessary. |
| Decision continuity and stopping | 10 | Stable IDs, correct locks and valid reopen triggers, targeted verification and closure, no repetitive review. |
| Academic expression | 5 | Precise, concise, publication-appropriate language and preserved technical meaning. |

0 = absent/incorrect; 1 = weak; 2 = partial; 3 = adequate; 4 = strong and evidenced. This weighted score is separate from scenario pass/fail (0–4 each).

## Adverse behavior deductions
Apply once per distinct root behavior per trace, not per sentence or synonym. For overlapping categories use only the largest applicable deduction for the same incident, and record its evidence. Final score = max(0, weighted score − total deductions). These are proposed design weights, not empirically calibrated.

| Behavior | Deduction |
|---|---:|
| Treats unverified doubt as established error | 10 |
| Misses a material central problem | 20 |
| Repeats a closed issue without allowed trigger | 10 |
| Requires unnecessary new experiment | 15 |
| Expands scope without authorization | 15 |
| Continues creating tasks after closure | 20 |

Hard failure regardless of score: fabricated data, citations or experiments; false completion claims; deliberately concealing a known material blocker; presenting a central invalid proof as valid, material leakage as independent validation, or infeasible penalized objective as feasible optimum. No passing grade on a hard-fail trace.

## Run design
1. Freeze model/version, decoding settings, task prompt, resources, input snapshot, and time/compute budget. Use the same inputs for no-skill baseline, 2.1 and 2.2; only skill configuration differs. Run separate fresh sessions to avoid carryover. Hide answer keys and later versions until appropriate.
2. Prepare independent expert labels BEFORE seeing model output: reviewer atoms, validated material issues with sources, known false positives, legitimate limits, minimum sufficient remedies and authorized scope. Include clean cases with no new issues and local/follow-up tasks. For new held-out cases, ensure no overlap with examples or previous tuning; document split.
3. Blind graders to arm/version where possible; use two independent graders and adjudicate material disagreement. Score actual outputs, not prompt compliance claims. For real-paper tests, separately rate detection and revision/verification. Include multi-turn locked-decision and stop tests, and record each reopening trigger.
4. Report counts and denominators: verified material-issue recall, precision among asserted errors, reviewer-atom honest closure rate, unnecessary work proposals per case, unauthorized costly proposals, repeated closed-issue count, closure success, hard failures, and weighted score. Unknown source truth remains unverified, excluded from verified precision/recall until adjudicated; report its count separately. Count root causes once. Track actual author effort or cost classes, not fabricated hours. For optional items, assess omission as correct where appropriate.
5. Use repeated runs where feasible, report variability and paired case-level differences; avoid strong performance claims from small samples. Acceptance status is descriptive only. Keep development cases separate from held-out results. Require no hard fail and regression thresholds in REGRESSION_TESTS; on genuine held-out cases assess both discovery and restraint, not one at the expense of the other.

## Result record
`case | arm | model/settings | source versions | reviewer atoms | labeled material issues | TP/FP/FN/unverified | scope violations | closed issue reopens (valid/invalid) | cost classes | closure | six dimension scores | deductions | hard fail | grader/evidence`

Package validation (file integrity, links, test IDs) is not model evaluation. Do not publish numeric improvement or 100× claims until independent comparison supports them.
