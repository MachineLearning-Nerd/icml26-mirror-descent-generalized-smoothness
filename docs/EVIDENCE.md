# Evidence and methods — Mirror Descent Under Generalized Smoothness

This document records the finite contracts behind the VERIFIED_SCOPED status. The source paper is
[arXiv 2502.00753v4](https://arxiv.org/abs/2502.00753). The OpenReview identifier is
j9aoIFr5aM.

## Setup

All mirror algorithms use the entropy distance-generating function
ψ(x) = Σᵢ xᵢ log xᵢ on the (n−1)-simplex. The prox map is implemented in
repro/src/mdgs.py::entropy_prox as xi ∝ yi exp(−ηgi), followed by normalization. The same
module contains mirror descent, accelerated mirror descent, optimistic mirror descent, mirror
prox, stochastic mirror descent, and the quadratic instances. The single driver is
repro/src/verify.py.

The verifier writes three durable outputs:

- outputs/verdict.json — machine-readable pass flags and metrics.
- outputs/rates.csv — fitted slopes for the rate checks.
- outputs/verify_run.log — human-readable sections and per-grid values.

## Instances and controls

The Proposition C.1 quadratic is h(x) = 1/2 ((1n − e1)·x)² on the simplex. Its minimizer is e1,
the generalized ℓ* link is 1, the standard Euclidean link is n−1, and the initial Bregman
distance is log n.

The hard rate instance is 1/2 (x−c)ᵀQ(x−c), where Q has eigenvalues from 10⁻⁴ to 1 and c is
an interior Dirichlet point. It is smooth convex and intentionally ill-conditioned; it is used
for finite rate fits, not as a universal lower-bound construction.

The negative control runs Euclidean projected gradient descent at dimension-free step 1, at the
forced standard-smoothness step 1/(n−1), and mirror descent at step 1 for n = 8, 32, and 128.
The dimension-free Euclidean step diverges while the forced step converges slowly and mirror
descent remains stable.

## Per-claim evidence

### C1 — Definition 2.1

The driver samples 4,000 Dirichlet points and 4,000 normalized directions for the constant
Hessian of the simplex quadratic. It checks the ℓ*-smoothness inequality through the ratio
‖Hh‖∞ / (‖h‖1 · 1). The maximum recorded ratio is 0.5850836654851589, so the finite sample
satisfies the declared inequality contract.

This is a sample-based check of the implemented quadratic; it is not a proof for every function
covered by the definition.

### C2 — Theorem 3.5

Mirror descent uses η = 1 on the simplex quadratic and checks gap ≤ log(32)/T at
T = 25, 50, 100, 200, 400, 800, and 1600. The maximum gap/bound ratio is
0.008066324089763436. On the hard quadratic, the fitted finite slope is −1.7911289237090713.

### C3 — Theorem 3.7

Accelerated mirror descent checks gap ≤ log(32)/T² on the same T grid. The maximum ratio is
0.37755036819907845. The hard-instance finite slope is −1.7854984619103011. The literal bound
is the primary contract; the hard slope is only a finite proxy and should not be read as an
asymptotic exponent proof.

### C4a and C4b — Theorems 3.9 and 3.10

Optimistic mirror descent uses η = 1/3 and records maximum gap/bound ratio 0.06138036917469297
with hard slope −1.6384054333780567. Mirror prox uses η = 1/2 and records maximum ratio
0.031133158946870892 with hard slope −1.7477983010837417. Each method is checked independently
through its own implementation in mdgs.py.

### C5 — Theorem J.3

Stochastic mirror descent uses ηt = 0.5/√t, gradient noise with σ equal to twice the initial
hard-instance gradient norm, and 16 seeds. Across T = 50, 100, 200, 400, 800, and 1600, the
fitted slope is −0.3256155158994396 and gap·√T stays in
[0.048545419325239265, 0.0913104833095164]. This is a finite stochastic rate diagnostic.

### C6 — Proposition C.1

For n = 4, 8, 16, 32, 64, 128, and 256, the standard link is exactly n−1 and the empirical
ℓ* link is at most 1. The fitted standard-link slope is 1.0593293452047723 and the ℓ*-link
slope is 2.2322536713837383e−05. The negative control supplies an independent practical
consequence of this dimension gap.

## Scope boundary

The suite does not reproduce author-provided data, figures, hardware experiments, or universal
proofs. It does not establish that every algorithmic detail, step-size condition, norm, or
asymptotic constant in the paper is covered. The paper record is now versioned as arXiv v4, while
the original repository cited the unversioned identifier; the source-version relationship is
recorded explicitly in SOURCE_MANIFEST.md.

## Recorded cost

The original status record reports a CPU-only NumPy run under five seconds. No GPU, paid compute,
external dataset, or author code is required.
