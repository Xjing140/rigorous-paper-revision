# Theory and Algorithm Implementation Audit

**Scope rule:** Use this reference only for relevant reviewer obligations or material central-claim risks. Optional improvements are not mandatory actions; follow `scope-and-stop.md` and stop at the agreed round boundary.

## 1. Proof audit checklist

For each theorem/proposition, record:

| Item | Questions |
|---|---|
| Statement | What exact variable is bounded/convergent? In what norm and over what index set? |
| Assumptions | Are they explicit, nonempty, and compatible with the implemented parameter domain? |
| Algebra | Are signs, coefficients, matrix products, and inequalities correct? |
| Quantifiers | Is the result for all initial states, almost surely, in expectation, or only for one initialization? |
| Time variation | Are gains, references, random draws, and forcing terms fixed or time-varying? |
| Boundary handling | Is clipping/projection included in the proof? |
| Implementation match | Do update order, resets, dimensions, and random variables match the code? |
| Scope | Does the result imply only internal boundedness, or actual state/population convergence? |

### Common invalid leaps

- Assuming `|a_t| < 1` when the formula implies `a_t >= 1` for the stated parameter domain.
- Treating a local/fixed-reference recursion as a proof for a changing best-so-far archive.
- Dropping stochastic fusion, projection, or a branch term from the analysis while leaving them in the algorithm.
- Treating a bounded observer/control state as proof that the population converges to an optimum.
- Treating a non-increasing best-so-far archive as proof of global optimality. It is only a monotonicity property of the archive update.
- Treating small tracking error to a current reference as proof that the reference is optimal.
- Treating a random or transient term as a restart/mutation mechanism when it vanishes with the relevant error.

### Correct response pattern when a proof fails

1. Acknowledge the precise contradiction.
2. Withdraw the invalid proposition or theorem; do not preserve it with an unverified assumption.
3. Derive an exact identity or a weaker statement that actually follows.
4. State all assumptions, parameter values, and scope.
5. Update every downstream claim in abstract, introduction, discussion, conclusion, and response letter.

## 2. Implemented algorithm audit

Write a single per-coordinate update before prose polishing. For population algorithms, specify:
- population shape `N × D`;
- archive/reference shape `1 × D` and broadcast rules;
- every internal state and random matrix shape;
- whether random factors are per individual or per coordinate;
- initialization of every state and previous input;
- whether states reset when the archive/reference changes;
- order of filter, observer, feedback, random fusion, clipping, evaluation, and archive update;
- whether the initial population evaluation is counted in the iteration/FEs;
- boundary projection and discrete-variable decoding.

Do not accept ambiguous labels such as “core”, “exploration-only”, or “without module” unless the replacement rule is explicit.

## 3. Ablation design

A clean component ablation changes one defined mechanism while retaining the same:
- initial population or data split;
- training/evaluation budget;
- hyperparameters not under test;
- projection/constraint handling;
- archive/selection rule;
- random-seed policy or paired seed protocol.

State the exact intervention, not only its name. If removing a module changes model capacity, optimization dynamics, or training cost, disclose that confound. Interpret component-level causality cautiously.

## 4. Mathematical notation and reproducibility

- Define symbols immediately after first use.
- Keep the same symbol for the same object throughout.
- Distinguish actual tracking error from observer innovation and filtered-reference error.
- State whether equations are continuous-time prototypes or the discrete implementation.
- Specify discretization method and step size.
- Check equation dimensions and units.
- Ensure pseudocode and code use the same update order.
- Verify equation labels, cross-references, and rendered symbols in the PDF.

## 5. Complexity claims

Distinguish:
- asymptotic update complexity;
- objective-evaluation cost;
- memory for current state vs stored trajectories/history;
- implementation runtime;
- number of actual objective-function evaluations.

A linear update complexity does not by itself establish faster wall-clock performance. Runtime depends on implementation, vectorization, objective cost, and hidden evaluations.
