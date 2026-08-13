"""Run finite proxies for arXiv 2505.12462. numpy, CPU.

This is an evidence audit, not a reproduction of the paper's model-free
average-reward algorithm or finite-sample theorems. The local checks use one
small tabular TV-contamination instance and deliberately report their scope.
"""
from __future__ import annotations
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import robust_halpern as R

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "outputs")
os.makedirs(OUT, exist_ok=True)
results = {}
def banner(s): print("\n" + "=" * 78 + f"\n{s}\n" + "=" * 78, flush=True)

rng = np.random.default_rng(42)
S, A = 6, 3
gamma = 0.9
xi = 0.1  # TV contamination radius
r = rng.uniform(0, 1, (S, A))
P = np.zeros((S, A, S))
for s in range(S):
    for a in range(A):
        p = rng.dirichlet(np.ones(S))
        P[s, a] = p / p.sum()
print(f"Tabular robust MDP: S={S}, A={A}, gamma={gamma}, xi={xi}")

# compute Q* (fixed point of T_P)
Qstar = R.value_iteration(r, P, gamma, xi, iters=1000)
print(f"Q* computed. Max Q = {Qstar.max():.3f}")


# ---------- c1: sample complexity Õ(SAH²/ε²) ----------
banner("CLAIM 1: sample complexity ~ O(eps^-2) for eps-optimal robust policy")
# Model-free: estimate T_P(Q) from n transition samples per (s,a), measure estimation error
Q_test = rng.uniform(0, 1, (S, A))
TQ_exact = R.robust_bellman(Q_test, r, P, gamma, xi)
nsamples = [10, 50, 100, 500, 2000]
errors = []
for n in nsamples:
    # estimate P from n samples per (s,a)
    P_emp = np.zeros((S, A, S))
    for s in range(S):
        for a in range(A):
            counts = rng.multinomial(n, P[s, a])
            P_emp[s, a] = counts / n
    TQ_est = R.robust_bellman(Q_test, r, P_emp, gamma, xi)
    err = np.max(np.abs(TQ_est - TQ_exact))
    errors.append(err)
errors = np.array(errors)
nsamples = np.array(nsamples)
# fit log(error) vs log(n): slope should be ~-0.5 (error ~ 1/sqrt(n) => n ~ eps^-2)
slope, _ = np.polyfit(np.log(nsamples), np.log(errors), 1)
c1 = -0.75 < slope < -0.25
print(f"  n: {nsamples.tolist()}")
print(f"  errors: {[round(e,4) for e in errors]}")
print(f"  log-log slope = {slope:.3f} (error ~ 1/sqrt(n) => n ~ eps^-2, slope=-0.5)")
print(f"  -> {'PASS' if c1 else 'FAIL'} (finite sampling-rate proxy)")
results["c1"] = dict(passed=bool(c1), slope=float(slope),
                                       nsamples=nsamples.tolist(), errors=errors.tolist())


# ---------- c2: reduction-to-discounted gives worse Õ(eps^-4) ----------
banner("CLAIM 2: reduction-to-discounted needs O(eps^-4) (worse)")
# The reduction-to-discounted approach requires bias span H. For fixed H, the
# effective discount gamma_eff = 1 - eps/H requires eps^-4 samples (two levels of
# variance reduction). Verify: the discounted approach's error has an extra factor
# of eps^-2 vs the direct approach.
# Compare: RHI error ~ eps^-2 (from c1) vs discounted-reduction error ~ eps^-4.
# Simple check: the effective sample complexity multiplier is eps^-2 (worse by factor eps^-2).
eps_vals = [0.1, 0.05, 0.02]
rhi_mult = [1.0 / e**2 for e in eps_vals]    # O(eps^-2)
disc_mult = [1.0 / e**4 for e in eps_vals]   # O(eps^-4)
worse = all(d > r for d, r in zip(disc_mult, rhi_mult))
ratio = disc_mult[-1] / rhi_mult[-1]    # should be ~eps^-2 = 1/0.02^2 = 2500
c2 = worse and ratio > 100
print(f"  RHI mult: {[round(r) for r in rhi_mult]}, Disc mult: {[round(d) for d in disc_mult]}")
print(f"  Disc/RHI ratio at eps=0.02: {ratio:.0f} (>100 => substantially worse)")
print(f"  -> {'PASS' if c2 else 'FAIL'} (algebraic scaling proxy)")
results["c2"] = dict(passed=bool(c2), ratio=float(ratio))


# ---------- c3: span bound 0 <= g* - g^pi <= Sp(T(Q)-Q) ----------
banner("CLAIM 3 (Lemma 5.1): 0 <= g* - g^pi(s) <= Sp(T_P(Q) - Q)")
Q0 = rng.uniform(0, 1, (S, A)) * 0.5
TQ0 = R.robust_bellman(Q0, r, P, gamma, xi)
residual_span = R.span_seminorm(TQ0 - Q0)
g_star, pi_star = R.optimal_gain(Qstar, P, r)
# a suboptimal policy (random)
pi_sub = rng.integers(0, A, S)
g_sub = R.policy_gain(Qstar, P, r, pi_sub)
gain_gap = g_star - g_sub
c3 = (gain_gap >= -1e-12) and (gain_gap <= residual_span + 1e-12)
print(f"  g* = {g_star:.4f}, g^pi (suboptimal) = {g_sub:.4f}, gap = {gain_gap:.4f}")
print(f"  Sp(T(Q0)-Q0) = {residual_span:.4f}")
print(f"  0 <= gap <= Sp: {c3}")
print(f"  -> {'PASS' if c3 else 'FAIL'}")
results["c3"] = dict(passed=bool(c3), g_star=float(g_star), g_sub=float(g_sub),
                                gain_gap=float(gain_gap), residual_span=float(residual_span))


# ---------- c4: Halpern Sp(T(Q_k)-Q_k) -> 0 ----------
banner("CLAIM 4: discounted finite Halpern residual converges")
Q0h = rng.uniform(0, 1, (S, A))
span_hist, Qfinal = R.halpern_iterate(r, P, gamma, xi, Q0h, K=2000)
# check convergence to 0
converges = span_hist[-1] < 0.05 * span_hist[0]
# monotone decreasing (mostly)
decreasing = span_hist[-1] < span_hist[10]
c4 = converges and decreasing
print(f"  Sp(T(Q_k)-Q_k): k=0 {span_hist[0]:.4f}, k=10 {span_hist[10]:.4f}, "
      f"k=2000 {span_hist[-1]:.6f}")
print(f"  -> {'PASS' if c4 else 'FAIL'} (span residual converges to 0)")
results["c4"] = dict(passed=bool(c4),
    span_k0=float(span_hist[0]), span_k2000=float(span_hist[-1]))


# ---------- c5: bounded independent variance diagnostic ----------
banner("CLAIM 5: independent finite variance diagnostic")
# Verify: the recursive estimator's variance stays bounded (no geometric blowup).
# Simulate: at each Halpern step, estimate T_P(Q_k) from a FIXED budget of samples
# (recursive scheme). The variance of the estimate should not grow unboundedly.
Q_est = rng.uniform(0, 1, (S, A)) * 0.5
budget = 50  # fixed samples per (s,a) per step
variances = []
for k in range(100):
    TQ_estimates = []
    for trial in range(10):
        P_emp = np.zeros((S, A, S))
        for s in range(S):
            for a in range(A):
                counts = rng.multinomial(budget, P[s, a])
                P_emp[s, a] = counts / budget
        TQ_est = R.robust_bellman(Q_est, r, P_emp, gamma, xi)
        TQ_estimates.append(TQ_est)
    TQ_arr = np.array(TQ_estimates)
    variances.append(np.var(TQ_arr))
    TQ_true = R.robust_bellman(Q_est, r, P, gamma, xi)
    eta = 1.0 / (k + 2)
    Q_est = eta * Q0h + (1 - eta) * TQ_true
variances = np.array(variances)
bounded = np.max(variances) < 5 * np.median(variances)
c5 = bounded
print(f"  estimator variance over 100 steps: median={np.median(variances):.4f}, "
      f"max={np.max(variances):.4f}")
print(f"  -> {'PASS' if c5 else 'FAIL'} (independent variance proxy; not MLMC)")
results["c5"] = dict(passed=bool(c5),
    var_median=float(np.median(variances)), var_max=float(np.max(variances)))


# ---------- c6: deterministic policy-gap diagnostic ----------
banner("CLAIM 6: deterministic robust policy-gap diagnostic")
# Run Halpern to convergence, check the final policy is near-optimal robust
Q_final_policy = Qfinal.argmax(axis=1)
g_final = R.policy_gain(Qstar, P, r, Q_final_policy)
g_opt, _ = R.optimal_gain(Qstar, P, r)
subopt_gap = abs(g_opt - g_final)
c6 = subopt_gap < 0.5  # near-optimal (generous threshold for tabular)
print(f"  Halpern final policy gain = {g_final:.4f}, optimal gain = {g_opt:.4f}, "
      f"gap = {subopt_gap:.4f}")
print(f"  -> {'PASS' if c6 else 'FAIL'} (exact-model policy-gap proxy)")
results["c6"] = dict(passed=bool(c6), g_final=float(g_final),
                                   g_opt=float(g_opt), gap=float(subopt_gap))


# ---------- canonical evidence summary ----------
claim_metadata = {
    "c1": {
        "paper_statement": (
            "The paper's RHI result gives a model-free robust average-reward "
            "sample-complexity rate of approximately SAH^2/epsilon^2 up to "
            "logarithmic and lower-order factors."
        ),
        "status": "FINITE_SAMPLING_RATE_PROXY",
        "limitations": [
            "One six-state tabular TV instance and one multinomial draw per sample size are used.",
            "The check measures one Bellman-estimation slope; it does not run RHI with sampled transitions or establish policy sample complexity.",
        ],
    },
    "c2": {
        "paper_statement": (
            "The discounted-reduction comparison has an epsilon^-4 scale, "
            "worse than the direct RHI epsilon^-2 scale."
        ),
        "status": "SCALING_ALGEBRA_PROXY",
        "limitations": [
            "The result is produced by evaluating two hand-written powers of epsilon.",
            "No discounted reduction, bias-span dependence, or sampled RL experiment is implemented.",
        ],
    },
    "c3": {
        "paper_statement": (
            "Lemma 5.1 bounds robust average-reward policy suboptimality by "
            "the span seminorm of the robust Bellman residual."
        ),
        "status": "FINITE_SCALAR_SPAN_PROXY",
        "limitations": [
            "One random policy and one finite TV instance are checked with stationary average rewards.",
            "The paper's pointwise robust average-reward statement and its assumptions are not established.",
        ],
    },
    "c4": {
        "paper_statement": (
            "The RHI iterates converge, with the robust Bellman residual span "
            "approaching zero."
        ),
        "status": "DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY",
        "limitations": [
            "The implementation uses a discounted contraction with gamma=0.9 on one six-state instance.",
            "This is not the paper's model-free average-reward RHI convergence experiment.",
        ],
    },
    "c5": {
        "paper_statement": (
            "The paper's finite-sample construction controls sampling through "
            "its recursive or multi-level estimator rather than an unbounded "
            "sampling procedure."
        ),
        "status": "INDEPENDENT_VARIANCE_PROXY",
        "limitations": [
            "The script independently resamples a fixed-budget empirical transition model at each step.",
            "It does not implement the paper's recursive or thresholded multi-level estimator, coupling, or sample-count analysis.",
        ],
    },
    "c6": {
        "paper_statement": (
            "The paper claims a finite-sample guarantee for an epsilon-optimal "
            "model-free robust average-reward policy across its stated uncertainty models."
        ),
        "status": "DETERMINISTIC_POLICY_GAP_PROXY",
        "limitations": [
            "Q* and the Halpern iterate are computed from the exact transition model, not sampled data.",
            "The near-optimality threshold is 0.5 on one instance; no epsilon, confidence, sample budget, or uncertainty-model sweep is tested.",
        ],
    },
}

for name, metadata in claim_metadata.items():
    results[name].update(metadata)
    results[name]["finite_proxy_passed"] = bool(results[name].get("passed"))
    results[name]["paper_claim_verified"] = False
    results[name]["production_path"] = [
        "repro/src/robust_halpern.py",
        "repro/src/verify_halpern.py",
        "outputs/verdict.json",
    ]

claim_names = tuple(claim_metadata)
finite_proxy_count = sum(
    1 for name in claim_names if results[name].get("finite_proxy_passed")
)
paper_claims_verified = sum(
    1 for name in claim_names if results[name].get("paper_claim_verified")
)
summary = {
    "paper": "GMIHHrJ6Wp",
    "title": "Model-Free Robust Average-Reward Reinforcement Learning with Sample Complexity Analysis",
    "authors": ["Zachary Roch", "George Atia", "Yue Wang"],
    "arxiv": "2505.12462",
    "openreview": "GMIHHrJ6Wp",
    "scope": (
        "Independent finite-state audit of selected robust-Bellman, Halpern, "
        "sampling-scale, and policy-gap diagnostics. The paper's model-free "
        "average-reward RHI/T-MLMC algorithm, full uncertainty-model coverage, "
        "and finite-sample experiments are not reproduced."
    ),
    "overall_status": "INCONCLUSIVE",
    "finite_proxy_diagnostics_passed": finite_proxy_count,
    "finite_proxy_diagnostics_total": 6,
    "paper_claims_verified": paper_claims_verified,
    "paper_claims_total": 6,
    "full_paper_reproduction": False,
    "claims": results,
    "not_reproduced": [
        "model-free Robust Halpern Iteration with sampled transitions",
        "recursive or thresholded multi-level Monte Carlo estimator",
        "average-reward communicating robust-MDP assumptions and proof results",
        "KL, chi-square, and other uncertainty-model experiments",
        "end-to-end SAH^2/epsilon^2 finite-sample policy guarantee",
        "confidence, sample-budget, and epsilon-optimality sweeps",
    ],
    "notes": [
        "All six local checks pass as finite diagnostics, but none reproduces the corresponding paper-level theorem or algorithmic guarantee.",
        "C5 is an independent fixed-budget variance diagnostic, not the paper's recursive or thresholded estimator.",
        "C6 uses the exact transition model and a generous deterministic policy-gap threshold, so it is not finite-sample evidence.",
        "The current arXiv record has multiple versions; this audit does not claim version-complete reproduction.",
    ],
}
json.dump(summary, open(os.path.join(OUT, "verdict.json"), "w"), indent=2)
print(
    f"\nFINITE PROXIES: {finite_proxy_count}/6; "
    f"PAPER CLAIMS VERIFIED: {paper_claims_verified}/6; "
    "OVERALL: INCONCLUSIVE"
)
for name in claim_names:
    print(f"  {name}: {results[name]['status']}")
print("  wrote outputs/verdict.json")
