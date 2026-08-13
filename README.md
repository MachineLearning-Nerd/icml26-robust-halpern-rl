# ICML 2026 — Robust Halpern Iteration

Independent evidence audit for **Model-Free Robust Average-Reward
Reinforcement Learning with Sample Complexity Analysis** by Zachary Roch,
George Atia, and Yue Wang.

## Result

**Overall status: INCONCLUSIVE**

- 6/6 finite or algebraic diagnostics pass.
- 0/6 paper-level claims are independently verified.
- This is not a full reproduction of the paper's model-free average-reward
  algorithm or finite-sample theorems.

This repository is the normalized copy of
`icml26-repro-GMIHHrJ6Wp-robust-halpern-rl`. The proposed canonical name is
`icml26-robust-halpern-rl`.

## Paper

The paper develops Robust Halpern Iteration (RHI) for model-free robust
average-reward reinforcement learning. It studies finite-sample learning with
robust transition uncertainty, a sampling oracle/multi-level estimator, and
sample-complexity guarantees for epsilon-optimal policies.

- Authors: Zachary Roch, George Atia, and Yue Wang
- arXiv: https://arxiv.org/abs/2505.12462
- Version cited for this audit: https://arxiv.org/abs/2505.12462v3
- OpenReview: https://openreview.net/forum?id=GMIHHrJ6Wp

The arXiv record identifies the work as accepted by ICML 2026 and describes
RHI's model-free robust average-reward setting, sampling construction, and
stated sample-complexity rate. The record has multiple versions; this audit
does not claim version-complete reproduction.

## What this repository contains

- `repro/src/robust_halpern.py` implements a small tabular robust Bellman
  operator for a TV-contamination model, value iteration, Halpern iteration,
  span seminorms, and stationary policy-gain helpers.
- `repro/src/verify_halpern.py` creates one seeded six-state, three-action
  instance and runs six finite diagnostics.
- `outputs/verdict.json` is the canonical claim-level evidence record. It
  separates `finite_proxy_passed` from `paper_claim_verified`.
- `repro/src/finalize_gate.py` validates the evidence record and writes
  `outputs/gate.json` and `publication_gate.json`.
- `.trackio/logbook` contains synchronized overview, claim, evidence, run,
  and conclusion notes.

The implementation is not the paper's complete model-free RHI/T-MLMC
algorithm. In particular, it uses an exact transition model for the main
iteration and a discounted contraction with `gamma=0.9`; the finite-sample
average-reward guarantee is therefore not reproduced.

## Claim-to-evidence ledger

| Claim | Paper target | Evidence produced here | Status |
| --- | --- | --- | --- |
| C1 | RHI has an approximately `SAH^2/epsilon^2` model-free sample-complexity rate. | Bellman-estimation error slope `-0.445` over five sample sizes on one finite TV instance. | `FINITE_SAMPLING_RATE_PROXY` |
| C2 | The discounted reduction has an `epsilon^-4` scale versus RHI's `epsilon^-2` scale. | Hand-written powers of epsilon give a discounted/RHI ratio of `2500` at epsilon `0.02`. | `SCALING_ALGEBRA_PROXY` |
| C3 | A robust average-reward policy gap is bounded by the span of a Bellman residual. | One stationary average-reward gap `0.2542` is below one residual span `1.1483`. | `FINITE_SCALAR_SPAN_PROXY` |
| C4 | RHI residual spans converge to zero. | The finite Halpern residual decreases from `1.4179` to `0.000679` after 2,000 iterations. | `DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY` |
| C5 | The paper's recursive or multi-level sampling construction has controlled finite sampling behavior. | Independent fixed-budget transition resampling has median variance `0.0758` and maximum `0.0840`. | `INDEPENDENT_VARIANCE_PROXY` |
| C6 | A model-free finite-sample procedure returns an epsilon-optimal robust average-reward policy. | Exact-model Halpern and value-iteration policies have observed gain gap `0.0000` on one instance. | `DETERMINISTIC_POLICY_GAP_PROXY` |

Every row is a bounded diagnostic, not a proof of the paper claim. The
machine-readable verdict marks all six `paper_claim_verified` values as
`false` and records the limitations for each check.

## How each claim is produced

~~~text
repro/src/robust_halpern.py
        |
        v
repro/src/verify_halpern.py
        |
        v
outputs/verdict.json
        |
        v
repro/src/finalize_gate.py
        |
        +--> outputs/gate.json
        +--> publication_gate.json
~~~

Run from the repository root:

~~~bash
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/verify_halpern.py
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/finalize_gate.py
python3 -m json.tool outputs/verdict.json
python3 -m json.tool outputs/gate.json
~~~

The publication gate means that the scoped evidence record is internally
consistent. It does not mean that any theorem, sample-complexity guarantee,
or official experiment has been reproduced.

## Important limitations

- The audit has one small tabular instance, not a scale or confidence sweep.
- C1 estimates one Bellman-error slope; it does not run sampled RHI or measure
  policy sample complexity.
- C2 is an algebraic scaling comparison, not an implemented reduction.
- C3 checks one scalar stationary gain gap, not the general pointwise theorem.
- C4 uses a discounted finite contraction rather than the paper's complete
  model-free average-reward setting.
- C5 does not implement the paper's recursive/thresholded multi-level
  estimator, coupling, or sample-count analysis.
- C6 uses exact transitions and a generous deterministic gap threshold; it is
  not finite-sample evidence.
- KL, chi-square, and other uncertainty-model coverage and the paper's full
  experiments are absent.

## Branch policy

The historical repository had one branch, `master`. The normalized repository
has one canonical branch, `main`; legacy branch names are removed after
publication. See `BRANCH_AUDIT.md` for the migration and attribution record.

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

## Thank you

Thank you to Zachary Roch, George Atia, and Yue Wang for developing RHI and
for making the paper's robust average-reward perspective available for study.
This independent audit is for learning and evidence tracking, not an
official implementation or endorsement.

## License and attribution

The repository-level audit code is maintained by MachineLearning-Nerd. The
paper, terminology, figures, and scientific claims remain the authors' work.
Consult the paper and any upstream source for licensing terms.
