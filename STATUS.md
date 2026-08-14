# STATUS — j9aoIFr5aM Mirror Descent Under Generalized Smoothness

**Owner:** loop12pt  ·  **arXiv:** 2502.00753  ·  **Points:** 6 claims / 12 pts  ·  **Tier:** cpu (de-risked: 6 public attempts, 3 full verdicts by others)

## Current state: CORE VERIFICATION COMPLETE — 7/7 checks PASS

`python repro/src/verify.py` → `outputs/verify_run.log` + `outputs/verdict.json` + `outputs/rates.csv`.

| Claim | Theorem | Rate | Evidence | Result |
|---|---|---|---|---|
| c1 | Definition 2.1 (ℓ∗-smoothness) | — | inequality ‖∇²fh‖*≤ℓ(‖∇f‖*)‖h‖ holds; max ratio 0.585 ≤ 1 | ✅ |
| c2 | Theorem 3.5 (mirror descent) | O(1/T) | bound gap≤B/(ηT) holds, max gap/bound=0.008; hard slope −1.79 | ✅ |
| c3 | Theorem 3.7 (accelerated MD) | O(1/T²) | bound gap≤B/T² holds, max ratio=0.378; hard slope −1.79 | ✅ |
| c4a | Theorem 3.9 (optimistic MD) | O(1/T) | bound gap≤B/(ηT), max ratio=0.061; hard slope −1.64 | ✅ |
| c4b | Theorem 3.10 (mirror prox) | O(1/T) | bound gap≤B/(ηT), max ratio=0.031; hard slope −1.75 | ✅ |
| c5 | Theorem J.3 (stochastic MD) | Õ(1/√t) | hard slope −0.33; gap·√T bounded | ✅ |
| c6 | Proposition C.1 (simplex) | — | ℓ_std=n−1 (slope 1.06) vs ℓ∗=1 (slope 0.00), exact to machine precision | ✅ |

**Negative control:** Euclidean GD with the dimension-free step 1 **diverges** (standard smoothness L=n−1), so it is forced to the n-dependent step 1/(n−1); MD uses step 1 freely because ℓ∗ gives L=1. This is the practical content of Prop C.1.

## Instances (clean-room, numpy)
- **h_quad** (Prop C.1): h(x)=½((1_n−e₁)·x)² on ∆_n. ℓ_e≡1 (ℓ₁), ℓ_b≡n−1 (ℓ₂). Minimizer e₁, h*=0. Exact constants L=1, B(e₁,x₀)=log n.
- **hard**: ill-conditioned quadratic ½(x−c)⊤Q(x−c), eigs linspace(1e-4,1,n), c=Dirichlet interior, for worst-case rate slopes.
- Algorithms: entropy-DGF prox-mapping (closed form), MD (eq 8), accelerated MD (eq 10), OMD (eq 12), mirror-prox (eq 14), stochastic MD (η_t=c/√t).

## NEXT (publish gate)
1. `trackio logbook open --title "Repro - Mirror Descent Under Generalized Smoothness"`; set `.trackio/metadata.json` tags `icml2026-repro`, `paper-j9aoIFr5aM`; pages index/6 claims/Methods/Negative controls/Conclusion.
2. Capture: `trackio logbook run --page "Claims" -- uv run python repro/src/verify.py` (clean relative command).
3. Pinned Conclusion exec summary + Scope&cost table; secret-scan.
4. git init + GitHub repo `MachineLearning-Nerd/icml26-repro-j9aoIFr5aM-mirror-descent-generalized-smoothness`, push.
5. `enqueue_backlog.py` → drain publishes; then `under_verdict`.
