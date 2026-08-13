# Verification run

Run from the repository root:

~~~bash
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/verify_halpern.py
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/finalize_gate.py
~~~

The canonical result is:

~~~text
FINITE PROXIES: 6/6
PAPER CLAIMS VERIFIED: 0/6
OVERALL: INCONCLUSIVE
c1: FINITE_SAMPLING_RATE_PROXY
c2: SCALING_ALGEBRA_PROXY
c3: FINITE_SCALAR_SPAN_PROXY
c4: DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY
c5: INDEPENDENT_VARIANCE_PROXY
c6: DETERMINISTIC_POLICY_GAP_PROXY
~~~

The gate passes only the consistency of this scoped evidence record; it does
not assert that RHI, the sampling estimator, or the paper's theorems were
reproduced.
