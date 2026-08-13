# Claims

The six checks below are finite or algebraic proxies. A passing proxy is not
treated as verification of the corresponding paper theorem or algorithmic
guarantee.

| Claim | Paper target | Evidence produced | Status |
| --- | --- | --- | --- |
| C1 | RHI has an approximately `SAH^2/epsilon^2` model-free sample-complexity rate. | One Bellman-estimation slope is `-0.445` over five sample sizes. | FINITE_SAMPLING_RATE_PROXY |
| C2 | The discounted reduction has an `epsilon^-4` scale versus RHI's `epsilon^-2` scale. | Hand-written powers give ratio `2500` at epsilon `0.02`. | SCALING_ALGEBRA_PROXY |
| C3 | Robust policy suboptimality is bounded by a Bellman-residual span. | One scalar stationary gain gap `0.2542` is below span `1.1483`. | FINITE_SCALAR_SPAN_PROXY |
| C4 | RHI residual spans converge to zero. | Discounted finite Halpern residual decreases `1.4179 -> 0.000679`. | DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY |
| C5 | The paper's recursive or multi-level sampling construction has controlled finite sampling behavior. | Independent fixed-budget resampling variance is bounded in one run. | INDEPENDENT_VARIANCE_PROXY |
| C6 | A model-free finite-sample procedure returns an epsilon-optimal robust average-reward policy. | Exact-model policy gap is `0.0000` on one instance. | DETERMINISTIC_POLICY_GAP_PROXY |

The canonical machine-readable ledger is `outputs/verdict.json`. It records
`paper_claim_verified: false` for every claim and lists each proxy's
limitations and production path.
