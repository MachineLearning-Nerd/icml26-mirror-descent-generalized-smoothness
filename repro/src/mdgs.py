"""Clean-room implementation of the algorithms and instances in
"Mirror Descent Under Generalized Smoothness" (Yu, Jiang, Tao, Wan, Zhang; arXiv 2502.00753).

All algorithms share the prox-mapping (eq 6):
    P_y(g) := argmin_{x in simplex} <g, x> + B_psi(x, y)
with the entropy distance-generating function psi(x) = sum_i x_i log x_i, for which
the prox has the closed form  x_i prop y_i * exp(-eta * g_i)  (then renormalized).

Instances (all live on the (n-1)-simplex):
  * h_quad(x) = 0.5 * (v.x)^2 , v = 1_n - e_1   (Proposition C.1; minimizer e_1, h* = 0)
  * f_barrier(x) = -sum_i w_i log(x_i)            (l*-smooth, NOT globally l-smooth; minimizer prop 1/w)

This file is intentionally dependency-light (numpy only) so it runs on plain CPU.
"""
from __future__ import annotations
import numpy as np


def entropy_prox(y: np.ndarray, eta_g: np.ndarray | float) -> np.ndarray:
    """P_y(g) for psi = negative entropy on the simplex: x_i prop y_i exp(-eta*g_i)."""
    z = np.log(np.clip(y, 1e-300, None)) - eta_g
    z -= z.max()
    e = np.exp(z)
    return e / e.sum()


def uniform_simplex(n: int) -> np.ndarray:
    return np.full(n, 1.0 / n)


# ----------------------------------------------------------------- instances
def h_quad_val(x: np.ndarray, v: np.ndarray) -> float:
    return 0.5 * (v @ x) ** 2


def h_quad_grad(x: np.ndarray, v: np.ndarray) -> np.ndarray:
    return (v @ x) * v


def h_quad_hessmat(v: np.ndarray) -> np.ndarray:
    return np.outer(v, v)


def barrier_val(x: np.ndarray, w: np.ndarray) -> float:
    return float(-np.sum(w * np.log(np.clip(x, 1e-12, None))))


def barrier_grad(x: np.ndarray, w: np.ndarray) -> np.ndarray:
    return -w / np.clip(x, 1e-12, None)


# ----------------------------------------------------------------- algorithms
def mirror_descent(grad, x0, eta, T, v=None):
    """Eq (8): x_{t+1} = P_{x_t}(eta grad f(x_t)). Returns trajectory (T+1, n)."""
    x = x0.copy()
    traj = [x.copy()]
    for _ in range(T):
        x = entropy_prox(x, eta * grad(x))
        traj.append(x.copy())
    return np.array(traj)


def accelerated_mirror_descent(grad, x0, eta, T):
    """Eq (10): Nesterov-style accelerated mirror descent (Lan 2020 variant)."""
    x = x0.copy(); z = x0.copy()
    traj = [x.copy()]
    for t in range(1, T + 1):
        a = 2.0 / (t + 1)
        y = (1 - a) * x + a * z
        z = entropy_prox(z, eta * grad(y))
        x = (1 - a) * x + a * z
        traj.append(x.copy())
    return np.array(traj)


def optimistic_mirror_descent(grad, x0, eta, T):
    """Eq (12): y_t=P_{x_{t-1}}(eta grad f(y_{t-1})), x_t=P_{x_{t-1}}(eta grad f(y_t))."""
    x = x0.copy(); y = x0.copy()
    traj = [x.copy()]
    for _ in range(T):
        y = entropy_prox(x, eta * grad(y))
        x = entropy_prox(x, eta * grad(y))
        traj.append(x.copy())
    return np.array(traj)


def mirror_prox(grad, x0, eta, T):
    """Eq (14): y_t=P_{x_{t-1}}(eta grad f(x_{t-1})), x_t=P_{x_{t-1}}(eta grad f(y_t))."""
    x = x0.copy()
    traj = [x.copy()]
    for _ in range(T):
        y = entropy_prox(x, eta * grad(x))
        x = entropy_prox(x, eta * grad(y))
        traj.append(x.copy())
    return np.array(traj)


def stochastic_mirror_descent(sgrad, x0, T, c):
    """Stochastic mirror descent with eta_t = c/sqrt(t) (Theorem J.3, O~(1/sqrt(t)))."""
    x = x0.copy()
    traj = [x.copy()]
    for t in range(1, T + 1):
        eta = c / np.sqrt(t)
        x = entropy_prox(x, eta * sgrad(x))
        traj.append(x.copy())
    return np.array(traj)


# ---- Euclidean special case (l2 geometry is a special case of l*-smoothness; the
# paper recovers the classical O(1/T) GD and O(1/T^2) NAG rates). Used for a clean
# rate-separation demo on an ill-conditioned smooth-convex quadratic. ----
def gradient_descent(grad, x0, eta, T):
    x = x0.copy(); traj = [x.copy()]
    for _ in range(T):
        x = x - eta * grad(x)
        traj.append(x.copy())
    return np.array(traj)


def nesterov_accelerated(grad, x0, eta, T):
    """Nesterov accelerated gradient (standard constant-step form)."""
    x = x0.copy(); x_prev = x0.copy(); traj = [x.copy()]
    for t in range(1, T + 1):
        y = x + (t - 1) / (t + 2) * (x - x_prev)
        x_prev = x
        x = y - eta * grad(y)
        traj.append(x.copy())
    return np.array(traj)


# ----------------------------------------------------------------- rate fitting
def fit_rate(ts, gaps):
    """Least-squares slope of log(gap) vs log(t). Returns (slope, intercept)."""
    ts = np.asarray(ts, float); gaps = np.asarray(gaps, float)
    m = gaps > 0
    ts, gaps = ts[m], gaps[m]
    a, b = np.polyfit(np.log(ts), np.log(gaps), 1)
    return float(a), float(b)
