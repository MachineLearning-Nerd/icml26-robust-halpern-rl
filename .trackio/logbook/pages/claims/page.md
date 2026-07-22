# Claims


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_947d2f67da14", "created_at": "2026-07-22T20:57:00+00:00", "title": "Claims to reproduce"}
-->
## Claims to reproduce

1. Robust Halpern Iteration (RHI) achieves a sample complexity of tilde-O(S A H^2 / epsilon^2) for computing an epsilon-optimal robust policy in model-free robust average-reward RL, without requiring prior knowledge of the robust bias span H (Section 5, Theorem 5.3).
2. The reduction-to-discounted-MDP approach analyzed in the paper requires knowledge of the bias span H and yields a worse sample complexity of tilde-O(S A H^2 / epsilon^4) (Section 4, Theorem 4.2).
3. Lemma 5.1 bounds the sub-optimality of a greedy policy relative to Q by the span seminorm of the residual, 0 <= g*_P - g^pi_P(s) <= Sp(T_P(Q) - Q) (Section 5, Lemma 5.1).
4. Theorem 5.2 establishes that RHI's iterates converge exactly, with Sp(T_P(Q_k) - Q_k) approaching 0 as k goes to infinity (Section 5, Theorem 5.2).
5. Instead of a multi-level Monte Carlo estimator (noted to induce unbounded sample complexity in this setting), RHI uses a recursive sampling scheme that estimates successive differences T_P(Q_k) - T_P(Q_{k-1}) (Section 5, Algorithm 1).
6. The paper's sample complexity result is claimed to be the first finite-sample guarantee for model-free robust average-reward MDPs, covering both contamination and l_p-norm uncertainty sets (Section 5, Theorem 5.3).
