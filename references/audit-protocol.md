# Audit Protocol: Sources, Evidence, and Reviewer Obligations

Apply the mandatory scope governor in `scope-and-stop.md` first. Use these tables only to the depth needed for the current round; do not turn every potential finding into an action.

## 1. Source register

| ID | File | Type | Version/date | Authority for | Known limitations | Status |
|---|---|---|---|---|---|---|
| S1 | | Original reviewer comments | | Reviewer requirements | May contain compound requests | |
| S2 | | Latest editable manuscript | | Text, equations, references | May differ from rendered PDF | |
| S3 | | Latest rendered PDF | | Actual rendered submission | Extraction may garble symbols/tables | |
| S4 | | Latest response letter | | Author's explanation and claimed changes | Not proof that changes exist | |
| S5 | | Code/run manifest/raw data | | Numerical results and implementation | May be incomplete or stale | |
| S6 | | Original manuscript | | Revision history | Not current evidence | |

Never collapse two conflicting versions into one. Record the exact source for every disputed number.

## 2. Atomic reviewer-obligation matrix

| ID | Exact reviewer request | Atomic obligation | Request type | Evidence needed | Current evidence/location | Status | Action | Priority | Response location |
|---|---|---|---|---|---|---|---|---|---|
| R2.1-a | Quote exact phrase | Define symbol | Clarification | Equation + prose | Sec. X, Eq. Y | Verified / Partial / Unverified / Contradicted / N/A | Add definition | P1 | Response 2.1 |

A numbered comment can create multiple rows. Keep the original comment ID plus suffixes (`R2.1-a`, `R2.1-b`) so no sub-request disappears.

## 3. Evidence ledger

| Claim ID | Exact claim | Source and location | Evidence type | Scope/conditions | Contradictions | Permitted wording | Next action |
|---|---|---|---|---|---|---|---|
| C-01 | | file, page, section/table/figure/equation | Direct / Recomputed / Indirect / Author-reported / Inferred / Absent / Contradicted | split, horizon, units, aggregation | | shows / suggests / not established | |

Evidence types:
- **Direct**: visible in source data, code, log, equation, table, or figure.
- **Recomputed**: independently derived from supplied source values with reproducible method.
- **Indirect**: supports but does not establish the claim.
- **Author-reported**: stated in response or narrative but underlying evidence is unavailable.
- **Inferred**: reasonable interpretation, not directly demonstrated.
- **Absent**: no evidence supplied.
- **Contradicted**: source material conflicts with the claim.

## 4. Decision tree for reviewer requests

1. Is the request scientifically valid and relevant?
   - No: explain precisely why, and state residual risk.
   - Yes: continue.
2. Does existing evidence already answer it?
   - Yes: clarify the protocol and add a precise manuscript location.
   - No: continue.
3. Can the requested experiment/analysis be performed with available resources?
   - Yes: first check whether existing clarification, a narrowed claim, or a justified rebuttal suffices; obtain user authorization for costly expansion, then define protocol before running it; preserve raw results and version.
   - No: continue.
4. Can the claim be narrowed to match existing evidence?
   - Yes: withdraw the excess claim and state the narrower result.
   - No: explicitly acknowledge the unresolved request; do not claim completion.
5. Is the current experiment fundamentally misleading or invalid?
   - Yes: correct/recompute/remove it and synchronize abstract, tables, conclusion, and response.

## 5. Cross-document verification ledger

| Response statement | Claimed manuscript location | Found in latest source? | PDF-rendered correctly? | Numbers match? | Verdict |
|---|---|---|---|---|---|
| “We have added ...” | Sec. 3.2 | Yes/No | Yes/No/Not checked | Yes/No | Verified / Not found / Contradicted |

Special checks:
- “We have added a new experiment” requires actual experiment description and results plus an original-to-revised delta establishing novelty. Previously existing evidence may be clarified, not described as newly conducted.
- “We have clarified” requires the clarification to appear in the manuscript if the reviewer asked for manuscript revision.
- “We have corrected all values” requires checking all affected values claimed to have been corrected, not just a changed sentence; no unrelated audit.
- “The test set was independent” requires checking the correct grouping unit, not just checking that record IDs differ.

## 6. Conflict handling

When values disagree, report:
1. both values and their sources;
2. whether the values refer to different datasets, windows, horizons, metrics, model versions, or aggregation rules;
3. whether the difference is explainable or remains a contradiction;
4. the exact source needed to resolve it;
5. conditional replacement wording only if useful.

Never choose the value that favors the proposed method.

## 7. Minimal-change planning table

| Priority | Target | Action | Reviewer atom | Evidence required | Dependent locations | Verification |
|---|---|---|---|---|---|---|
| P0 | Eq. (x), Appendix A | Withdraw invalid proposition | R4.7-a | Re-derivation/code match | Abstract, intro, conclusion, response | Re-derive + source diff |
| P1 | Sec. 4.1 | Clarify split and horizon | R3.3-b | Split manifest | Table 1, Fig. 9 caption | Verify values |
| P2 | Fig. 5 caption | Define error bars | R5.7-c | Plot-generation script | Results prose | PDF inspection |
