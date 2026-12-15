# Example A — Stochastic optimizer revision (generalized)

**Scope:** A generalized teaching scenario derived from revision patterns, not a factual record of a particular manuscript. Use only for relevant material claims; follow `scope-and-stop.md`.

## Diagnostic patterns and minimum sufficient remedies

- **Invalid contraction assumption:** If a coefficient cannot satisfy the claimed strict contraction bound, withdraw or correct the proposition. A narrower boundedness result must specify its assumptions; it does not establish global optimization convergence.
- **Reference-dependent branch:** A displacement proportional to a reference error vanishes when that error vanishes. Do not call it an independent restart or guaranteed diversity recovery mechanism. Rename or narrow the claim unless an independent mechanism is verified.
- **Implementation reproducibility:** State matrix shapes, broadcasts, initialization, update order, reset, constraint repair and archive update where material to the method.
- **Run-count mismatch:** Reconcile reported counts with actual run-level data before recalculating tests. Repeated p-values can be legitimate under identical rank structures; inspect ties, ranks and sample size before alleging a bug.
- **Statistical scope:** Identify the experimental unit and pairing design. Use an appropriate independent or paired test, define comparison families and avoid generalizing significance beyond tested baselines.
- **Benchmark taxonomy:** Confirm suite version, problem class, function counts, dimension, exclusions, bounds and reference implementation. Do not merge different protocols.
- **Constraint handling:** Separate raw objective, finite-penalty fitness and verified feasible objective. A lower penalized value does not establish a new feasible best.
- **Ablation and tuning:** Define what changes and what remains fixed. Pairwise slices are not a full multidimensional grid. Report the actual search budget and distinguish fixed-parameter transfer from universal optimality.
- **Runtime fairness:** Equal iteration counts need not imply equal function evaluations. Use implementation-specific runtime language if realized budgets were not recorded.
- **Weak application:** Correct, narrow or remove unsupported application claims; replacing a study is not a default requirement. If replaced, synchronize the paper's scope, results and abstract.
- **Figures:** Describe the statistical unit behind curves, bands and error bars.

Use the least costly scientifically sufficient remedy. Do not launch a new experiment solely because this example mentions it. All numerical values and implementation decisions must come from the current manuscript and evidence.
