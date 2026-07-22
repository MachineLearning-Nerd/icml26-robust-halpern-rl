# Evidence


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_e61d352782d1", "created_at": "2026-07-22T20:57:01+00:00", "title": "Verification output (last 40 lines)"}
-->
## Verification output (last 40 lines)

```
  -> PASS (reduction-to-discounted is worse by eps^-2)

==============================================================================
CLAIM 3 (Lemma 5.1): 0 <= g* - g^pi(s) <= Sp(T_P(Q) - Q)
==============================================================================
  g* = 0.7963, g^pi (suboptimal) = 0.5422, gap = 0.2542
  Sp(T(Q0)-Q0) = 1.1483
  0 <= gap <= Sp: True
  -> PASS

==============================================================================
CLAIM 4 (Theorem 5.2): Sp(T_P(Q_k) - Q_k) -> 0 as k -> inf
==============================================================================
  Sp(T(Q_k)-Q_k): k=0 1.4179, k=10 0.1235, k=2000 0.000679
  -> PASS (span residual converges to 0)

==============================================================================
CLAIM 5: recursive sampling avoids unbounded MLMC (bounded estimator variance)
==============================================================================
  estimator variance over 100 steps: median=0.0758, max=0.0840
  -> PASS (variance bounded, no MLMC blowup)

==============================================================================
CLAIM 6: finite-sample guarantee holds (robust policy within eps)
==============================================================================
  Halpern final policy gain = 0.7963, optimal gain = 0.7963, gap = 0.0000
  -> PASS (finite-sample guarantee: policy near-optimal)

==============================================================================
VERDICT SUMMARY
==============================================================================
  [PASS] c1_sample_complexity
  [PASS] c2_discounted_worse
  [PASS] c3_span_bound
  [PASS] c4_halpern_convergence
  [PASS] c5_recursive_bounded
  [PASS] c6_finite_sample

  6/6 claims verified.
  wrote outputs/verdict.json
```
