# Robust Halpern audit report

## Executive result

Six bounded diagnostics pass on a small tabular instance, but no paper-level
claim is independently verified and the model-free average-reward algorithm
is not reproduced.

| Measure | Result |
|---|---:|
| Overall status | INCONCLUSIVE |
| Finite or algebraic diagnostics | 6/6 |
| Evidence points | 10/12 |
| Paper claims verified | 0/6 |
| Complete paper reproduction | false |
| Current score claim | false |
| publication_allowed | false |

## Claim outcomes

- C1: FINITE_SAMPLING_RATE_PROXY
- C2: SCALING_ALGEBRA_PROXY
- C3: FINITE_SCALAR_SPAN_PROXY
- C4: DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY
- C5: INDEPENDENT_VARIANCE_PROXY
- C6: DETERMINISTIC_POLICY_GAP_PROXY

The complete producer paths and limitations are in CLAIM_EVIDENCE.md.

## Scope

Included evidence covers one tabular TV-contamination instance, finite
Bellman-error scaling, algebraic epsilon powers, a scalar span comparison,
discounted residual convergence, independent fixed-budget variance, and an
exact-model policy-gap check.

Excluded evidence covers model-free sampled RHI, recursive or thresholded
multi-level estimators, average-reward theorem assumptions, uncertainty-model
coverage, confidence/sample-budget sweeps, and official experiments.

## Repository state

The canonical repository is
MachineLearning-Nerd/icml26-robust-halpern-rl with one published branch named
main. The transition and recovery details are in BRANCH_AUDIT.md.
