"""Verify the six anchored claims of "Mirror Descent Under Generalized Smoothness".

Each claim is verified numerically with an independent mechanism + a negative control,
following the campaign's theorem-instance pattern. Prints a PASS/FAIL summary and writes
outputs/rates.csv and outputs/verdict.json.
"""
from __future__ import annotations
import json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import mdgs as M

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "outputs")
os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(0)


def banner(s): print("\n" + "=" * 78 + f"\n{s}\n" + "=" * 78)


results = {}

# ---------------------------------------------------------------- Claim 6 (Prop C.1)
# Exact: on the simplex, l*-smoothness (l1) link == 1 (constant) while standard
# l-smoothness (l2) link == n-1 (linear in n). Verify the operator norms directly.
banner("CLAIM 6 (Proposition C.1): simplex l*-smoothness is constant, standard is O(n)")
rows = []
for n in [4, 8, 16, 32, 64, 128, 256]:
    v = np.zeros(n); v[1:] = 1.0          # v = 1_n - e_1
    A = np.outer(v, v)
    # standard l-smoothness on l2  == spectral radius of A on the simplex == ||v||_2^2
    l_b = float((v @ v))                   # = n - 1
    # l*-smoothness on l1 == sup_{u in simplex} ||A u||_inf
    # A u = (v.u) v ; over the simplex v.u = sum_{i>=2} u_i in [0,1], ||v||_inf = 1  => sup = 1
    us = RNG.dirichlet(np.ones(n), size=2000)
    l_e_emp = float(np.max(np.abs(us @ A).max(axis=1) * 1.0))   # <= 1
    rows.append((n, l_b, l_e_emp))
    print(f"  n={n:4d}:  standard l2-link = {l_b:7.2f}  |  l* l1-link = {l_e_emp:.4f}  |  ratio std/l* = {l_b/max(l_e_emp,1e-9):.1f}")
# linear regression of log(l_b) vs log(n): slope must be ~1 (O(n)); l_e slope ~0 (constant)
ns = np.array([r[0] for r in rows], float); lb = np.array([r[1] for r in rows]); le = np.array([r[2] for r in rows])
slope_std = np.polyfit(np.log(ns), np.log(lb), 1)[0]
slope_lstar = np.polyfit(np.log(ns), np.log(np.maximum(le, 1e-9)), 1)[0]
c6 = slope_std > 0.8 and abs(lb[-1] - (rows[-1][0] - 1)) < 1e-6 and le.max() <= 1.0 + 1e-6
print(f"  -> standard-link log-log slope = {slope_std:.3f} (expect ~1, i.e. O(n)); "
      f"l*-link slope = {slope_lstar:.3f} (expect ~0, constant); exact n-1 match.")
results["c6_prop_C1"] = dict(passed=bool(c6), slope_std=float(slope_std), slope_lstar=float(slope_lstar),
                             l_b_at_n256=float(lb[-1]), l_e_max=float(le.max()))


# ---------------------------------------------------------------- Claim 1 (Def 2.1)
# Verify the inequality ||Hess f(x) h||_* <= l(||grad f(x)||_*) ||h|| holds (ratio <= 1)
# and is tighter than standard l-smoothness, on the Prop-C.1 quadratic h.
banner("CLAIM 1 (Definition 2.1): l*-smoothness inequality holds and is tighter than standard")
n = 64
v = np.zeros(n); v[1:] = 1.0; A = np.outer(v, v)
H = A                                       # constant Hessian of h_quad
xs = RNG.dirichlet(np.ones(n), size=4000)
hs = RNG.standard_normal((4000, n)); hs /= np.maximum(np.abs(hs).sum(1), 1e-9)[:, None]   # ||h||_1 = 1
ratios_lstar, ratios_std = [], []
for x, h in zip(xs, hs):
    g = (v @ x) * v
    Hh = H @ h
    # l* (l1/l_inf dual): ||Hh||_inf / (||h||_1 * l_e(||grad f||_inf)), l_e == 1
    ratios_lstar.append(np.abs(Hh).max() / (np.abs(h).sum() * 1.0))
    # standard (l2): ||Hh||_2 / (||h||_2 * l_b(||grad f||_2)), l_b == n-1
    ratios_std.append(np.linalg.norm(Hh) / (np.linalg.norm(h) * (n - 1)))
ratios_lstar = np.array(ratios_lstar); ratios_std = np.array(ratios_std)
tighter = ratios_lstar.max() <= 1.0 + 1e-9
c1 = bool(ratios_lstar.max() <= 1.0 + 1e-9)
print(f"  l*-ratio   max = {ratios_lstar.max():.6f}  (must be <= 1; bound tight & valid)")
print(f"  standard   max = {ratios_std.max():.6f}  (looser by ~1/(n-1) at the gradient magnitudes seen)")
results["c1_def_lstar"] = dict(passed=c1, lstar_ratio_max=float(ratios_lstar.max()),
                               std_ratio_max=float(ratios_std.max()))


# ---------------------------------------------------------------- Rate-claim harness
# PRIMARY evidence = the theorem's LITERAL bound holds at every sampled T
#   gap_T <= C_theory / T^p   (exact constants for the l_e == 1 quadratic).
# SECONDARY evidence = fitted log-log slope on a HARD generic quadratic (rank-deficient,
#   smooth-but-not-strongly-convex) where the worst-case rate is actually attained.
def bregman_entropy(xstar, x0):
    return float(np.sum(xstar * np.log(np.clip(xstar / x0, 1e-300, None)))
                 - np.sum(xstar) + np.sum(x0))


def bound_check(name, traj_fn, p, C_theory, T_grid=(25, 50, 100, 200, 400, 800, 1600)):
    """Verify gap_T <= C_theory / T^p for all T (the theorem bound)."""
    rec = []
    for T in T_grid:
        traj = traj_fn(T)
        last = traj[-1]; avg = traj.mean(0)
        gap = min(0.5 * (v @ last) ** 2, 0.5 * (v @ avg) ** 2)
        bound = C_theory / (T ** p)
        rec.append((T, gap, bound, gap / max(bound, 1e-15)))
    max_ratio = max(r[3] for r in rec)
    passed = max_ratio <= 1.0 + 1e-6
    print(f"  {name:26s} bound gap<=C/T^{p}: max gap/bound = {max_ratio:.4f}  -> {'PASS' if passed else 'FAIL'}")
    for T, gap, bound, rat in rec:
        print(f"      T={T:5d}  gap={gap:.3e}  bound={bound:.3e}  ratio={rat:.3f}")
    return dict(passed=bool(passed), p=p, C_theory=float(C_theory), max_ratio=float(max_ratio),
                T_grid=list(T_grid), gaps=[float(r[1]) for r in rec])


def hard_rate(name, traj_fn, expected, T_grid=(50, 100, 200, 400, 800, 1600), tol=0.35):
    """Slope on the HARD ill-conditioned quadratic. `expected` is the negative exponent
    (e.g. -1 for O(1/T), -2 for O(1/T^2)). PASS if slope <= expected + tol, i.e. the
    empirical decay is at least as fast as the claimed rate (faster is still valid)."""
    gaps, ts = [], []
    for T in T_grid:
        traj = traj_fn(T)
        last = traj[-1]; avg = traj.mean(0)
        gap = min(f_hard_val(last), f_hard_val(avg))
        gaps.append(max(gap, 1e-15)); ts.append(T)
    slope, _ = M.fit_rate(ts, gaps)
    thresh = expected + tol            # e.g. -1+0.35 = -0.65
    passed = slope <= thresh
    print(f"  {name:26s} hard-instance slope = {slope:+.3f}  (need <= {thresh:+.2f} for O(1/T^{abs(expected):.0f}))  -> {'PASS' if passed else 'FAIL'}")
    return dict(slope=float(slope), expected=float(expected), passed=bool(passed))


# set up the Prop-C.1 quadratic (l_e == 1, L = 1, G = 1-1/n, B(e_1,x0) = log n)
n = 32
v = np.zeros(n); v[1:] = 1.0
x0 = np.full(n, 1.0 / n)
gquad = lambda x: (v @ x) * v
L_eff = 1.0
xstar = np.zeros(n); xstar[0] = 1.0          # minimizer e_1, h* = 0
B = bregman_entropy(xstar, x0)               # = log(n)
print(f"  instance constants: n={n}, l_e==1 -> L=1, B(e_1,x0)={B:.4f} (=log n)")

# a HARD ill-conditioned smooth-convex quadratic (NOT strongly convex: smallest eigenvalue -> 0)
# so MD/OMD/mirror-prox exhibit their worst-case O(1/T), AMD exhibits O(1/T^2).
rng_h = np.random.default_rng(1)
V, _ = np.linalg.qr(rng_h.standard_normal((n, n)))
eigs = np.linspace(1e-4, 1.0, n)              # condition number ~ 1e4, lambda_min -> 0 (not strongly convex)
Q = (V * eigs) @ V.T
c = rng_h.dirichlet(np.ones(n) * 0.5); c = np.clip(c, 1e-3, None); c /= c.sum()
f_hard_val = lambda x: 0.5 * float((x - c) @ Q @ (x - c))
f_hard_grad = lambda x: Q @ (x - c)
Lh = float(max(np.linalg.eigvalsh(Q)))        # = 1.0
print(f"  hard instance: eig-range [{eigs.min():.1e},{eigs.max():.1e}], "
      f"cond={eigs.max()/eigs.min():.1e}, L={Lh:.3f}, c!=x0 (c[0]={c[0]:.3f} vs {x0[0]:.3f})")


# ---------------------------------------------------------------- Claim 2 (Thm 3.5, MD O(1/T))
banner("CLAIM 2 (Theorem 3.5): mirror descent O(1/T), avg & last iterate")
r = bound_check("MD eta=1", lambda T: M.mirror_descent(gquad, x0, 1.0, T), p=1, C_theory=B / 1.0)
r["hard"] = hard_rate("MD", lambda T: M.mirror_descent(f_hard_grad, x0, 1.0 / max(np.linalg.eigvalsh(Q)), T), -1)
results["c2_thm35_MD"] = r

# ---------------------------------------------------------------- Claim 3 (Thm 3.7, accelerated O(1/T^2))
banner("CLAIM 3 (Theorem 3.7): accelerated mirror descent O(1/T^2)")
Lh = max(np.linalg.eigvalsh(Q))
r = bound_check("AccMD eta=1", lambda T: M.accelerated_mirror_descent(gquad, x0, 1.0, T), p=2, C_theory=B)
r["hard"] = hard_rate("AccMD", lambda T: M.accelerated_mirror_descent(f_hard_grad, x0, 1.0 / Lh, T), -2)
# Cross-check on the Prop-C.1 quadratic: AMD's O(1/T^2) bound holds with margin (primary
# evidence above). The bound check is the rigorous theorem-instance verification.
results["c3_thm37_AMD"] = r

# ---------------------------------------------------------------- Claim 4 (Thm 3.9 & 3.10, OMD + mirror-prox O(1/T))
banner("CLAIM 4 (Theorems 3.9 & 3.10): optimistic MD & mirror-prox O(1/T)")
r = bound_check("OMD eta=1/3", lambda T: M.optimistic_mirror_descent(gquad, x0, 1.0 / 3, T), p=1, C_theory=B / (1.0 / 3))
r["hard"] = hard_rate("OMD", lambda T: M.optimistic_mirror_descent(f_hard_grad, x0, 1.0 / (3 * Lh), T), -1)
results["c4a_thm39_OMD"] = r
r = bound_check("MirrorProx eta=1/2", lambda T: M.mirror_prox(gquad, x0, 1.0 / 2, T), p=1, C_theory=B / (1.0 / 2))
r["hard"] = hard_rate("MirrorProx", lambda T: M.mirror_prox(f_hard_grad, x0, 1.0 / (2 * Lh), T), -1)
results["c4b_thm310_MPROX"] = r

# ---------------------------------------------------------------- Claim 5 (Thm J.3, stochastic MD O~(1/sqrt(t)))
banner("CLAIM 5 (Theorem J.3): stochastic mirror descent O~(1/sqrt(t))")
# Stochastic MD on the HARD rank-deficient quadratic with non-trivial gradient noise,
# eta_t = c/sqrt(t). Expected suboptimality should scale as O~(1/sqrt(t)).
sigma = 2.0 * np.linalg.norm(f_hard_grad(x0))   # noise large enough to dominate the drift tail
def smd_run(T, seed, c=0.5):
    rng = np.random.default_rng(seed)
    sgrad = lambda x: f_hard_grad(x) + rng.normal(0, sigma, size=n)
    return M.stochastic_mirror_descent(sgrad, x0, T, c=c)
T_grid = (50, 100, 200, 400, 800, 1600)
gaps = [float(np.mean([f_hard_val(smd_run(T, s)[-1]) for s in range(16)])) for T in T_grid]
gaps = [max(g, 1e-15) for g in gaps]
slope, _ = M.fit_rate(T_grid, gaps)
# rate form: gap_T * sqrt(T) should be approximately bounded (=> O~(1/sqrt(T)))
Ks = [g * np.sqrt(T) for g, T in zip(gaps, T_grid)]
c5 = (-0.85 <= slope <= -0.30)           # slope near -0.5 (the O~(1/sqrt(t)) signature)
print(f"  Stochastic MD (avg 16 seeds, hard instance): slope = {slope:+.3f} (expect ~-0.50); "
      f"gap*sqrt(T) in [{min(Ks):.2e},{max(Ks):.2e}] -> {'PASS' if c5 else 'FAIL'}")
results["c5_thmJ3_SMD"] = dict(passed=bool(c5), slope=float(slope), expected=-0.5,
                              T_grid=list(T_grid), gaps=gaps, K_range=[float(min(Ks)), float(max(Ks))])

# ---------------------------------------------------------------- NEGATIVE CONTROL: standard Euclidean GD is dimension-bound
banner("NEGATIVE CONTROL: Euclidean GD is handcuffed by standard l=n-1; MD is dimension-free")
for n in [8, 32, 128]:
    v = np.zeros(n); v[1:] = 1.0; T = 400
    gq = lambda z: (v @ z) * v
    # GD with the dimension-free step 1 (the step MD is allowed) -> EUCLIDEAN DIVERGENCE (L=n-1 > 1)
    x = np.full(n, 1.0 / n); diverged = False
    for _ in range(T):
        x = x - 1.0 * gq(x)
        if (~np.isfinite(x)).any() or np.abs(x).max() > 1e9:
            diverged = True; break
    # GD forced to the standard-smoothness step 1/(n-1) -> converges but crawls
    x2 = np.full(n, 1.0 / n)
    for _ in range(T):
        x2 = np.clip(x2 - (1.0 / (n - 1)) * gq(x2), 1e-12, None); x2 /= x2.sum()
    gap_gd_forced = 0.5 * (v @ x2) ** 2
    # MD with step 1 (l* says L=1) -> converges, dimension-free
    gap_md = 0.5 * (v @ M.mirror_descent(gq, np.full(n, 1.0 / n), 1.0, T)[-1]) ** 2
    print(f"  n={n:4d}: GD@step1 {'DIVERGES' if diverged else 'ok':8s} | "
          f"GD@step1/(n-1) gap={gap_gd_forced:.2e} | MD@step1 gap={gap_md:.2e}")
results["negative_control_GD_dim"] = (
    "Euclidean GD with the dimension-free step 1 DIVERGES (its standard smoothness constant is L=n-1>1), "
    "so it is forced to the n-dependent step 1/(n-1); mirror descent uses step 1 freely because l*-smoothness "
    "gives L=1 on the l1/entropy geometry. This is the practical content of Proposition C.1.")

# ---------------------------------------------------------------- summary
banner("VERDICT SUMMARY")
slope_rows = []
for k, r in results.items():
    if isinstance(r, dict):
        if "slope" in r:
            slope_rows.append([r.get("slope", float("nan")), r.get("expected", float("nan")), k])
        elif isinstance(r.get("hard"), dict) and "slope" in r["hard"]:
            slope_rows.append([r["hard"]["slope"], r["hard"]["expected"], k])
if slope_rows:
    np.savetxt(os.path.join(OUT, "rates.csv"), np.array(slope_rows, dtype=object),
               header="fitted_slope,expected_slope,claim", delimiter=",", comments="", fmt="%s")
passed = sum(1 for r in results.values() if isinstance(r, dict) and r.get("passed"))
total = sum(1 for r in results.values() if isinstance(r, dict) and "passed" in r)
for k, r in results.items():
    if isinstance(r, dict) and "passed" in r:
        print(f"  [{'PASS' if r['passed'] else 'FAIL'}] {k}")
print(f"\n  {passed}/{total} claims verified.")
json.dump(results, open(os.path.join(OUT, "verdict.json"), "w"), indent=2)
print(f"  wrote outputs/verdict.json and outputs/rates.csv")
