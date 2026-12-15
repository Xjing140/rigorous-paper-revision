# Statistics, Benchmarks, Constraint Handling, and Fairness

**Scope rule:** Use this reference only for relevant reviewer obligations or material central-claim risks. Optional improvements are not mandatory actions; follow `scope-and-stop.md` and stop at the agreed round boundary.

## 1. Define the experimental unit first

Before choosing a test, identify what one observation represents:
- independent optimizer run;
- paired run under the same seed/instance;
- function/benchmark instance;
- participant, subject, patient, vessel, session, voyage, or record;
- time point nested within a record.

Do not create pairing after the fact. Two independently initialized runs on the same function are not a matched pair simply because they share the function name.

## 2. Common nonparametric procedures

| Question/design | Typical test | Key condition |
|---|---|---|
| Two independent samples (e.g. 20 runs per algorithm, no matched seeds) | Mann–Whitney U / Wilcoxon rank-sum | Independent observations |
| Two genuinely paired samples | Wilcoxon signed-rank | Meaningful within-pair matching |
| More than two methods over the same blocked functions/instances | Friedman | Function/instance is the block |
| Post-hoc pairwise comparisons after Friedman | Signed-rank or appropriate post-hoc procedure + Holm | State comparison family |

Always report sidedness, sample size, tie handling, continuity correction if used, exact/asymptotic method, alpha, and correction family. Do not use one test as a universal default.

### Multiplicity and p-values

- State whether correction is within each function, across all methods, across endpoints, or across the whole study.
- Holm adjustment controls family-wise error and should be described with its comparison family.
- Repeated raw p-values can occur when rank configurations, sample sizes, ties, and rank sums are identical. Do not label repeated values a bug without inspecting ranks and raw samples.
- Conversely, repeated p-values can expose duplicated/stale data. Verify source runs and sample counts.
- A p-value does not measure effect magnitude or practical relevance.

### Ranking checks

- Recompute ranks from the exact result matrix used in the table.
- Lower-is-better or higher-is-better direction must be explicit.
- Use average ranks for exact ties.
- Verify mean-rank sums and final rank ordering before rounding.
- Check that abstract, text, table, supplement, and response all use the same dataset version.

## 3. Optimization benchmark identity

For every benchmark suite record:
- exact suite name and variant (unconstrained, bound-constrained, nonlinear constrained, mixed-integer, etc.);
- source/report/version;
- number of functions and dimension;
- bounds per function or common bounds;
- excluded functions and why;
- objective convention and known optimum/reference value;
- stopping rule and function-evaluation budget.

Benchmark labels are not sufficient. Similar names may refer to materially different suites (e.g. a 30-function bound-constrained suite versus a 28-function nonlinear-constrained suite). Verify the technical report and implementation.

If a separate strong-baseline comparison excludes a function (e.g. F2), report that as a different protocol and do not combine its aggregate rank/runtime with the full-suite result without explanation.

## 4. Constraint handling and engineering objectives

Define every part of the evaluation:

`penalized fitness = transformed objective + penalty(inequality violations, equality residuals)`

Then specify:
- objective minimization/maximization sign convention;
- each inequality/equality and its sign convention;
- scaling/normalization of constraints;
- penalty coefficient and how selected;
- bound clipping, repair, projection;
- discrete-variable decoding/rounding;
- feasibility tolerance and feasibility rate;
- whether reported values are raw objective, penalized fitness, or feasible objective.

A finite quadratic penalty can rank an infeasible candidate favorably if the penalty is insufficient. Therefore:
- do not call a penalized value a feasible optimum;
- do not compare it directly with a best-known feasible value unless formulations and feasibility rules match;
- report constraint violations or feasible-run fraction when feasibility is part of the claim.

For mixed discrete/continuous design, document the decoding rule and whether optimization occurs in encoded or decoded space.

## 5. Fair algorithm comparisons

Report separately:
- same population size;
- same iteration/generation limit;
- same number of independent runs;
- same initialization protocol;
- same objective function and constraint treatment;
- same hardware and software environment;
- hyperparameter provenance (paper defaults, author implementation, tuned here, or fixed config);
- tuning/search budget;
- actual objective-function evaluations (FEs);
- runtime and timing aggregation.

Equal population size × iteration count does not guarantee equal realized FEs if algorithms make extra evaluations internally. If exact FEs were not recorded, say so and interpret runtime as empirical performance under the tested implementations, not a strict equal-FE speedup.

An error bar over benchmark functions is not the same as an error bar over independent runs. Caption the aggregation precisely.

## 6. Reporting minimum

For each result table, state:
- n and what n counts;
- mean/median and standard deviation/IQR as appropriate;
- best/worst if meaningful;
- units and metric definition;
- record/function aggregation rule;
- statistical test and correction, if inferential claims are made;
- feasibility and constraint violations, if applicable.

For each figure, state whether curves/bands summarize runs, functions, records, or time points, and whether center/spread is mean±SD, median/IQR, or another statistic.

## 7. Design the evaluation before running it

Before computing results, write a one-page evaluation plan:
1. **Primary hypothesis** — one main claim and the metric/contrast that tests it.
2. **Experimental unit** — what counts as an independent observation and what is nested/repeated.
3. **Primary/secondary endpoints** — prevent selective emphasis after seeing results.
4. **Sample-size rationale** — power analysis or a transparent practical/benchmark convention where appropriate; if no power analysis exists, do not claim that the study is powered to detect a specified effect.
5. **Data split and leakage controls** — group by the true deployment unit and freeze the test set.
6. **Baselines and tuning** — define which methods receive tuning, the search budget, and the source of fixed settings.
7. **Ablations and controls** — specify one intervention per ablation and any negative/positive controls.
8. **Metrics and aggregation** — define equations, units, horizon, weighting, and missing-data treatment before comparison.
9. **Statistical plan** — choose tests from the dependence structure and define the multiplicity family.
10. **Reproducibility artifacts** — seeds, config files, data manifests, software/hardware, raw per-run results, scripts, and plots.

Separate confirmatory analyses (predefined to test the main hypothesis) from exploratory diagnostics (useful for mechanism interpretation but not independent proof of the main claim).
