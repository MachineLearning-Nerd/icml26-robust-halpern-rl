# Claim-to-evidence contract

Every row is a bounded diagnostic, not a paper-level verification. The
machine-readable source keeps all paper_claim_verified fields false.

| ID | Paper statement | Producer and output | Status | Boundary |
|---|---|---|---|---|
| C1 | RHI has an approximately SAH^2/epsilon^2 model-free sample-complexity rate. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c1 | FINITE_SAMPLING_RATE_PROXY | One finite TV instance and one Bellman-error slope do not establish policy sample complexity |
| C2 | Discounted reduction has epsilon^-4 scale versus RHI epsilon^-2 scale. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c2 | SCALING_ALGEBRA_PROXY | Hand-written powers are not an implemented reduction |
| C3 | Robust average-reward policy gap is bounded by a Bellman residual span. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c3 | FINITE_SCALAR_SPAN_PROXY | One scalar gap does not establish the general pointwise theorem |
| C4 | RHI residual spans converge to zero. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c4 | DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY | One discounted contraction is not model-free average-reward RHI |
| C5 | The recursive or multi-level sampling construction controls finite sampling. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c5 | INDEPENDENT_VARIANCE_PROXY | Fixed-budget resampling is not the recursive or thresholded estimator |
| C6 | A model-free finite-sample procedure returns an epsilon-optimal policy. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c6 | DETERMINISTIC_POLICY_GAP_PROXY | Exact transitions and a generous threshold are not finite-sample evidence |

## How each claim is produced

~~~text
finite tabular robust-Bellman inputs
  -> repro/src/robust_halpern.py
       finite operator, iterations, residuals, and policy helpers
  -> repro/src/verify_halpern.py
       six bounded diagnostics
  -> outputs/verdict.json
       authoritative six-claim record
  -> repro/src/finalize_gate.py
       metadata-only status, count, and manifest validation
  -> outputs/gate.json and publication_gate.json
       conservative gate; publication_allowed=false
  -> verify_final.py
       final repository-state audit
~~~

The standardization pass did not execute the scientific producer. Existing
finite values are historical repository evidence.
