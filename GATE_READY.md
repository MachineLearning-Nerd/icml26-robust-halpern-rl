# Publication gate

This repository is publication-ready as an **honest finite-proxy audit**. It
is not marked as a full reproduction of the paper.

## Gate decision

- Overall status: `INCONCLUSIVE`
- Finite or algebraic diagnostics passed: 6/6
- Paper claims independently verified: 0/6
- Full paper reproduction: `false`
- Gate: `PASS` for the stated audit scope

Expected claim statuses:

- C1 `FINITE_SAMPLING_RATE_PROXY`
- C2 `SCALING_ALGEBRA_PROXY`
- C3 `FINITE_SCALAR_SPAN_PROXY`
- C4 `DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY`
- C5 `INDEPENDENT_VARIANCE_PROXY`
- C6 `DETERMINISTIC_POLICY_GAP_PROXY`

Run:

~~~bash
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/verify_halpern.py
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/finalize_gate.py
~~~

The gate validates that the mixed scope is documented consistently. PASS does
not mean that the paper's algorithm or theorems were proved.
