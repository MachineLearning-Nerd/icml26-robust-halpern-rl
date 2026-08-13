# Branch and attribution audit

## Historical state

Before normalization, the repository was:

- Name: `icml26-repro-GMIHHrJ6Wp-robust-halpern-rl`
- Remote: `MachineLearning-Nerd/icml26-repro-GMIHHrJ6Wp-robust-halpern-rl`
- Default branch: `master`
- Historical tip: `5b7c4aa6b60f838fc8b2425c705bd1c243082736`
- Branches observed: `master` only

The historical commit used `DineshAI / dinesh.ai.bot@gmail.com` and included
a Claude co-author trailer. Its `6/6 PASS` message described paper claims
without recording the finite-proxy limitations; the normalized history
replaces that overclaiming message.

## Canonical state

- Proposed repository: `MachineLearning-Nerd/icml26-robust-halpern-rl`
- Canonical branch: `main`
- Legacy `master` branch: removed after publication
- Expected branch count: one

All reachable published commits must use:

~~~text
MachineLearning-Nerd
37579156+MachineLearning-Nerd@users.noreply.github.com
~~~

No Claude co-author trailer is permitted in the canonical history.

## Verification checklist

The final publication check must confirm:

1. GitHub metadata uses the canonical repository name and `main` as default.
2. The only remote branch is `main`.
3. `main` contains `README.md`, `STATUS.md`, `GATE_READY.md`, this file, the
   canonical verdict, and the publication gate.
4. Paginated commit attribution reports MachineLearning-Nerd for every
   reachable commit.
5. No reachable commit contains the old Claude co-author trailer.

## Live verification

The final remote audit confirmed repository name `icml26-robust-halpern-rl`, default branch `main`, sole remote branch `main`, canonical paper homepage, README and gate publication, and MachineLearning-Nerd as both author and committer on all reachable commits.
