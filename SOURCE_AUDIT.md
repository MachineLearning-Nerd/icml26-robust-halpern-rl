# Source and version audit

## Paper identity

- Title: Model-Free Robust Average-Reward Reinforcement Learning with Sample
  Complexity Analysis
- Authors: Zachary Roch; George Atia; Yue Wang
- arXiv: 2505.12462
- Audit record: v3
- OpenReview: GMIHHrJ6Wp

The arXiv record has multiple versions. This audit preserves the committed
paper reference and does not claim version-complete reproduction.

## Repository source boundary

The repository contains a small tabular robust-Bellman implementation,
historical six-diagnostic output, and synchronized notes. The main iteration
uses an exact transition model and a discounted contraction on one instance.

It does not contain model-free Robust Halpern Iteration with sampled
transitions, recursive or thresholded multi-level Monte Carlo, full
average-reward communicating robust-MDP assumptions, uncertainty-model
sweeps, or end-to-end finite-sample experiments.

The standardization pass added documentation, machine-readable summaries, and
metadata gates. It did not run the verifier, author code, or experiments.
outputs/verdict.json remains authoritative.

## Pre-edit recovery

The source tip before this pass was:

~~~text
80ebcbdf08e62886eef8bb349b5b1cb0629d14e2
~~~

The recovery bundle is:

~~~text
/tmp/icml26-robust-halpern-before-history.jcRTxr/icml26-robust-halpern-before-history.bundle
~~~

Its SHA-256 is:

~~~text
85b4586e2573dcc95e4f88d750133f2a2491d6739c5b416c9819b0449e67e17a
~~~

## Attribution

Reachable commits are normalized to:

~~~text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
~~~

This is collection-maintenance attribution, not paper authorship.
