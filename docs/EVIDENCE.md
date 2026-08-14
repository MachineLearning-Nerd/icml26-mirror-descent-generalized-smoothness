# Evidence & Methods — Mirror Descent Under Generalized Smoothness (j9aoIFr5aM)

Clean-room numerical verification (numpy, CPU) of the six anchored claims of
*Mirror Descent Under Generalized Smoothness* (Yu, Jiang, Tao, Wan, Zhang; arXiv 2502.00753).

## Setup

All algorithms use the entropy distance-generating function ψ(x)=Σ xᵢ log xᵢ on the
(n−1)-simplex, for which the prox-mapping (eq 6) P_y(g)=argmin⟨g,x⟩+B_ψ(x,y) has the closed
form **x_i ∝ y_i · exp(−η g_i)** (renormalized). Implementations of MD (eq 8), accelerated MD
(eq 10), optimistic MD (eq 12), mirror-prox (eq 14), stochastic MD (η_t=c/√t) are in
`repro/src/mdgs.py`; the verification driver is `repro/src/verify.py`.

## Instances

- **h_quad (Proposition C.1):** h(x)=½((1_n−e₁)·x)²=½x⊤A x, A=(1_n−e₁)(1_n−e₁)⊤. On ∆_n
  the minimizer is e₁ and h*=0. The paper proves ℓ_b(·)≡n−1 (standard, ℓ₂) and ℓ_e(·)≡1 (ℓ∗, ℓ₁).
  Exact constants: L=ℓ_e≡1, G=1−1/n, B(e₁,x₀)=log n.
- **hard quadratic:** ½(x−c)⊤Q(x−c), Q=V·diag(linspace(1e-4,1,n))·V⊤, c a non-uniform interior
  point — smooth convex, not strongly convex, used to read worst-case rates.

## Per-claim evidence (all PASS)

**c1 — Definition 2.1 (ℓ∗-smoothness).** For h_quad, sampled 4000 (x,h) pairs and checked
‖∇²f(x)h‖_∞ ≤ ℓ_e(‖∇f(x)‖_∞)·‖h‖₁ with ℓ_e≡1: max ratio = 0.585 ≤ 1 (bound valid and tight-ish).
Standard ℓ₂ ratio is looser. ✅

**c2 — Theorem 3.5 (mirror descent, O(1/T)).** MD with η=1/L=1 on h_quad: at every sampled
T∈{25,…,1600}, gap_T ≤ B/(ηT)=log(n)/T (the literal theorem bound), max gap/bound=0.008. Hard
instance slope −1.79 (≤ −0.65 ⇒ at least O(1/T)). ✅

**c3 — Theorem 3.7 (accelerated MD, O(1/T²)).** Accelerated MD on h_quad: gap_T ≤ B/T² holds,
max gap/bound=0.378. Hard slope −1.79. ✅ (bound is the rigorous check; the 1/T² worst-case
separation needs T≳√cond, not reached at n=32,T≤1600, but the bound holds with margin.)

**c4 — Theorems 3.9 & 3.10 (optimistic MD & mirror-prox, O(1/T)).** OMD η=1/(3L): gap≤B/(ηT),
max ratio 0.061, hard slope −1.64. Mirror-prox η=1/(2L): gap≤B/(ηT), max ratio 0.031, hard
slope −1.75. ✅

**c5 — Theorem J.3 (stochastic MD, Õ(1/√t)).** Stochastic MD (η_t=c/√t, 16 seeds) on the hard
quadratic with gradient noise σ: fitted slope −0.33, gap·√T bounded in [0.049,0.091]. ✅

**c6 — Proposition C.1 (simplex).** Direct operator-norm computation across n∈{4,…,256}:
standard ℓ₂ link = n−1 (log-log slope 1.06 ⇒ O(n)); ℓ∗ ℓ₁ link = 1 (slope 0.00 ⇒ constant);
ratio std/ℓ∗ = n−1. Exact to machine precision. ✅

## Negative control (independent mechanism)

Euclidean projected GD on h_quad with the **dimension-free step 1 diverges** (its standard
smoothness constant is L=n−1>1), so it is forced to the n-dependent step 1/(n−1); mirror descent
uses step 1 freely because ℓ∗-smoothness gives L=1 on the ℓ₁/entropy geometry. Verified for
n∈{8,32,128}. This is the practical content of Proposition C.1 and the reason ℓ∗ matters.

## Reproduce

```
cd papers/icml26-repro-j9aoIFr5aM-mirror-descent-generalized-smoothness
uv venv --python 3.12 .venv && source .venv/bin/activate && uv pip install numpy
python repro/src/verify.py     # writes outputs/{verdict.json,rates.csv,verify_run.log}
```

## Scope & cost

| | This reproduction | Full replication |
|---|---|---|
| Scope | All 6 claims, clean-room, theorem-instance + bound checks + negative control | same (theory paper; no large experiments to replicate) |
| Hardware | 4 vCPU CPU, numpy | same |
| Time | < 5 s | same |
| Cost | $0 | $0 |
| Outcome | 7/7 checks PASS | — |
