# ICML 2026 — Robust Halpern Iteration

Independent evidence audit for *Model-Free Robust Average-Reward
Reinforcement Learning with Sample Complexity Analysis* by Zachary Roch,
George Atia, and Yue Wang.

- Repository: https://github.com/MachineLearning-Nerd/icml26-robust-halpern-rl
- Legacy repository: icml26-repro-GMIHHrJ6Wp-robust-halpern-rl
- Paper: https://arxiv.org/abs/2505.12462
- Audit record: arXiv 2505.12462v3
- OpenReview: https://openreview.net/forum?id=GMIHHrJ6Wp
- Collection anchor: GMIHHrJ6Wp

This is an independent bounded audit, not the authors' implementation. It
preserves finite diagnostics while making their algorithmic boundaries
explicit.

## Current result

| Boundary | Result |
|---|---:|
| Finite or algebraic diagnostics | 6/6 pass |
| Scoped evidence points | 10/12 supported |
| Paper-level claims independently verified | 0/6 |
| Complete paper reproduction | false |
| Current score claim | false |
| publication_allowed | false |
| Overall status | INCONCLUSIVE |

All six local checks pass as finite diagnostics, but none reproduces the
paper-level theorem or algorithmic guarantee. C5 is an independent fixed-
budget variance diagnostic, not the recursive or thresholded estimator. C6
uses exact transitions and a generous deterministic policy-gap threshold.
Every paper_claim_verified field is false.

The standardization pass did not invoke repro/src/verify_halpern.py,
repro/src/robust_halpern.py, the author implementation, or any scientific
runner. The committed outputs/verify_run.log and outputs/verdict.json remain
historical evidence.

## What the paper does

The paper develops Robust Halpern Iteration for model-free robust
average-reward reinforcement learning. It studies robust transition
uncertainty, sampling oracles and multi-level estimators, and
sample-complexity guarantees for epsilon-optimal policies.

## Claim-to-evidence ledger

| ID | Paper statement | Evidence production path | Status | Boundary |
|---|---|---|---|---|
| C1 | RHI has an approximately SAH^2/epsilon^2 model-free sample-complexity rate. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c1 | FINITE_SAMPLING_RATE_PROXY | One six-state TV instance and one Bellman-estimation slope do not establish policy sample complexity |
| C2 | Discounted reduction has epsilon^-4 scale versus RHI epsilon^-2 scale. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c2 | SCALING_ALGEBRA_PROXY | Hand-written powers are not an implemented reduction or sampled RL experiment |
| C3 | Robust average-reward policy gap is bounded by a robust Bellman residual span. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c3 | FINITE_SCALAR_SPAN_PROXY | One scalar stationary gap does not establish the general pointwise theorem |
| C4 | RHI residual spans converge to zero. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c4 | DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY | One discounted contraction is not model-free average-reward RHI |
| C5 | The finite-sample construction controls sampling through recursive or multi-level estimation. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c5 | INDEPENDENT_VARIANCE_PROXY | Fixed-budget resampling does not implement coupling, recursion, thresholding, or sample-count analysis |
| C6 | A model-free finite-sample procedure returns an epsilon-optimal robust average-reward policy. | repro/src/robust_halpern.py and repro/src/verify_halpern.py → outputs/verdict.json:claims.c6 | DETERMINISTIC_POLICY_GAP_PROXY | Exact transitions, one instance, and a generous threshold are not finite-sample evidence |

## How each claim is produced

~~~text
finite tabular robust-Bellman inputs
  -> repro/src/robust_halpern.py
       Bellman operator, value iteration, Halpern iteration, and helpers
  -> repro/src/verify_halpern.py
       six bounded diagnostics
  -> outputs/verdict.json
       authoritative six-claim evidence record
  -> repro/src/finalize_gate.py
       metadata-only status, count, and manifest checks
  -> outputs/gate.json and publication_gate.json
       conservative gate; publication_allowed=false
  -> verify_final.py
       repository, branch, identity, and documentation checks
~~~

A passing gate means the bounded evidence is internally consistent. It does
not prove a theorem, sample-complexity guarantee, or official experiment.

## Repository map

- repro/src/robust_halpern.py — finite tabular robust-Bellman primitives.
- repro/src/verify_halpern.py — historical six-diagnostic producer.
- outputs/verdict.json — authoritative claim-level evidence record.
- outputs/verify_run.log — historical bounded-run log.
- outputs/gate.json — generated structural gate result.
- publication_gate.json — root-level gate summary.
- .trackio/logbook — synchronized historical evidence notes.
- CLAIM_EVIDENCE.md — claim-to-evidence contract.
- SOURCE_AUDIT.md — paper-version and source boundary.
- ENVIRONMENT.md — execution boundary.
- EVIDENCE_MANIFEST.json — scoped evidence inventory.
- claims.json and reproduction_verdicts.json — machine-readable summaries.
- REPORT.md — standardized audit report.
- verify_final.py — dependency-light final-state verifier.

## Branch and attribution policy

The canonical repository is icml26-robust-halpern-rl and the canonical
branch is main; it is the sole published branch. The legacy transition is
documented in BRANCH_AUDIT.md.

Reachable commits are normalized to:

~~~text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
~~~

This identifies collection-maintenance commits and does not claim paper
authorship.

## Citation

~~~bibtex
@article{roch2025robust,
  title = {Model-Free Robust Average-Reward Reinforcement Learning with Sample Complexity Analysis},
  author = {Roch, Zachary and Atia, George and Wang, Yue},
  journal = {arXiv preprint arXiv:2505.12462},
  year = {2025},
  doi = {10.48550/arXiv.2505.12462}
}
~~~

The machine-readable citation is in CITATION.cff.

## Thank you

Thank you to Zachary Roch, George Atia, and Yue Wang for developing Robust
Halpern Iteration and sharing a robust average-reward reinforcement-learning
perspective for study. This independent audit is for learning and evidence
tracking, not an official implementation or endorsement.

## License and attribution

The repository-level audit code is maintained by MachineLearning-Nerd. The
paper, terminology, figures, and scientific claims remain the authors' work.
Consult the paper and any upstream source for licensing terms.
