# Response Letter and Manuscript Editing Playbook

**Scope rule:** Use this reference only for relevant reviewer obligations or material central-claim risks. Optional improvements are not mandatory actions; follow `scope-and-stop.md` and stop at the agreed round boundary.

## 1. Point-by-point response structure

Use this sequence for each reviewer atom:

1. **Acknowledge the technical issue** in one sentence.
2. **Answer directly** before describing the edits.
3. **Give evidence**: equations, values, protocol, diagnostics, or corrected analysis.
4. **State boundaries**: what the evidence does not establish.
5. **Identify verified manuscript changes**: section, equation, figure, table, page if stable.

Avoid repetitive “We sincerely thank the reviewer for this insightful comment” paragraphs. A concise, specific acknowledgement is stronger.

## 2. Response decision language

- Completed: “We have revised Section X to ...” (only after verifying it).
- Existing but unclear: “The protocol was already used; we have now clarified ...”
- New diagnostic: “We added a diagnostic analysis ...; it characterizes ... but does not establish ...”
- Not performed: “The requested additional experiment has not been conducted; therefore, we do not claim ...”
- Claim withdrawn: “We agree that the previous statement was not supported and have removed it ...”
- Alternative scope: “We instead provide ...; this addresses ... but does not establish ...”

## 3. Strong scientific correction pattern

When a reviewer finds a genuine flaw:

> We agree that the previous formulation does not support [original claim]. We have therefore withdrawn [claim/proposition] and replaced it with [narrower valid statement]. The revised analysis establishes [exact result] under [assumptions]. It does not establish [stronger conclusion]. We have also revised [abstract/introduction/results/conclusion] to maintain consistency.

Do not become defensive or imply that the reviewer misunderstood a mathematically invalid statement.

## 4. Novelty and positioning

Build a comparison matrix before writing novelty:

| Method family | Problem target | Inputs/labels | Core mechanism | Output/correction | Assumptions | Evaluation gap |
|---|---|---|---|---|---|---|

Then state the distinction at the level actually supported. “Combines A and B” is not enough unless the integration creates a demonstrable new mechanism, analysis, or capability.

## 5. Manuscript architecture

A robust paper argument typically follows:
1. Introduction: application/problem → limitations of existing approaches → precise gap → design rationale → contributions → roadmap.
2. Related Work: organize by methodological families and distinguish the present work; avoid moving detailed equations here.
3. Method: assumptions, inputs/outputs, equations, implementation, constraints, training/inference protocol.
4. Data/Experimental Setup: data provenance, split, preprocessing, baselines, budgets, metrics, statistical protocol.
5. Results: main comparison, ablations, robustness, diagnostics; separate observation from interpretation.
6. Discussion/Limitations: mechanism interpretation, failure cases, scope, untested settings.
7. Conclusion: only the strongest validated findings, plus concise future work.

Not every paper needs these as separate sections. Preserve journal conventions and avoid creating sections solely to answer one reviewer if a short addition is clearer.

## 6. Minimal-edit protocol

For each passage:
- identify its function in the argument;
- preserve supported information and terminology;
- remove duplication and overclaiming;
- make the smallest edit that satisfies the scientific requirement;
- synchronize all dependent locations.

Results prose should summarize the dominant trend, important exceptions, and interpretation rather than repeat every table cell.

## 7. LaTeX safety

- Preserve `\cite`, `\citep`, `\citet`, `\ref`, `\Cref`, `\label`, math environments, custom macros, and revision commands.
- Do not alter equation numbering or labels casually.
- Avoid replacing symbols with visually similar Unicode characters inside source code.
- Preserve units and math mode.
- If a `\revisiontext{...}` macro is used, follow the manuscript's existing convention; do not add one to every sentence unless requested.
- When compiling is unavailable, state that source-level inspection was performed but compilation/PDF rendering was not verified.

## 8. Final response quality

A strong final report distinguishes:
- verified fixes;
- proposed but not applied changes;
- claims narrowed or withdrawn;
- missing evidence;
- residual reviewer risk;
- submission blockers.

Do not say “all comments are fully addressed” unless every atomic obligation has been verified.
