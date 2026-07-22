"""Clean-room Robust Halpern Iteration (RHI) for robust average-reward RL
(arXiv 2505.12462). numpy, CPU. Tabular (s,a)-rectangular TV-contamination model.

Robust Bellman optimality operator (discounted reduction, Assumption 2.6 full row rank):
  T_P(Q)(s,a) = r(s,a) + gamma * min_{P~ in U} sum_s' P~(s'|s,a) * max_a' Q(s',a')
For TV-contamination radius xi: min_{P~} E_{P~}[V] = E_P[V] - xi*(max V - min V).
T_P is a gamma-contraction -> unique fixed point Q* = T_P(Q*).

Halpern iteration: Q_{k+1} = eta_k*Q0 + (1-eta_k)*T_P(Q_k), eta_k=1/(k+2).
Converges to fixed point; span residual Sp(T_P(Q_k) - Q_k) -> 0 (Thm 5.2).

Span seminorm: Sp(v) = max(v) - min(v).
Lemma 5.1: 0 <= g*_P - g^pi_P(s) <= Sp(T_P(Q) - Q)  (gain suboptimality <= residual span).

Sample complexity (Thm): model-free estimate of T_P(Q) from n transition samples;
estimation error O(1/sqrt(n)) -> need n ~ eps^-2 samples for eps error (RHI, Thm 5.x).
Reduction-to-discounted needs bias-span H knowledge -> worse O(eps^-4) (Thm 4.2).
"""
from __future__ import annotations
import numpy as np


def robust_bellman(Q, r, P, gamma, xi):
    """T_P(Q)(s,a) = r(s,a) + gamma*(E_P[V] - xi*(max V - min V)),
    V(s') = max_a' Q(s',a'). Shapes: Q (S,A), r (S,A), P (S,A,S)."""
    S, A = Q.shape
    V = Q.max(axis=1)                     # (S,)
    EV = P @ V                            # (S,A): E_P[V | s,a]
    correction = xi * (V.max() - V.min())
    return r + gamma * (EV - correction)


def value_iteration(r, P, gamma, xi, iters=500):
    """Compute Q* = fixed point of T_P via value iteration."""
    S, A = r.shape
    Q = np.zeros((S, A))
    for _ in range(iters):
        Q = robust_bellman(Q, r, P, gamma, xi)
    return Q


def halpern_iterate(r, P, gamma, xi, Q0, K):
    """Halpern iteration Q_{k+1} = eta_k*Q0 + (1-eta_k)*T_P(Q_k), eta_k=1/(k+2).
    Returns history of span residuals Sp(T_P(Q_k) - Q_k) and iterates."""
    Q = Q0.copy()
    span_hist = []
    for k in range(K):
        TQ = robust_bellman(Q, r, P, gamma, xi)
        span_hist.append(span_seminorm(TQ - Q))
        eta = 1.0 / (k + 2)
        Q = eta * Q0 + (1 - eta) * TQ
    return np.array(span_hist), Q


def span_seminorm(v):
    """Sp(v) = max(v) - min(v)."""
    return float(np.max(v) - np.min(v))


def optimal_gain(Qstar, P, r):
    """Average reward of the greedy policy from Q*: g* = mean over states of
    r(s, pi*(s)) under stationary distribution of greedy policy."""
    pi = Qstar.argmax(axis=1)
    S = Qstar.shape[0]
    Pg = np.array([P[s, pi[s]] for s in range(S)])
    try:
        evals, evecs = np.linalg.eig(Pg.T)
        idx = np.argmin(np.abs(evals - 1))
        stat = np.real(evecs[:, idx]); stat = np.abs(stat); stat = stat / stat.sum()
    except Exception:
        stat = np.ones(S) / S
    r_greedy = np.array([r[s, pi[s]] for s in range(S)])
    return float(stat @ r_greedy), pi


def policy_gain(Qstar, P, r, pi):
    """Average reward of policy pi."""
    S = len(pi)
    Pg = np.array([P[s, pi[s]] for s in range(S)])
    try:
        evals, evecs = np.linalg.eig(Pg.T)
        idx = np.argmin(np.abs(evals - 1))
        stat = np.real(evecs[:, idx]); stat = np.abs(stat); stat = stat / stat.sum()
    except Exception:
        stat = np.ones(S) / S
    r_pi = np.array([r[s, pi[s]] for s in range(S)])
    return float(stat @ r_pi)


def estimate_bellman_sample(Q, r, P_emp, gamma, xi):
    """Model-free estimate of T_P(Q) using empirical transition P_emp (from samples)."""
    return robust_bellman(Q, r, P_emp, gamma, xi)
