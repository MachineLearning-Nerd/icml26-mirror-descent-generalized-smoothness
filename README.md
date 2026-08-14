# ICML 2026 reproduction — Mirror Descent Under Generalized Smoothness

**Collection status:** VERIFIED_SCOPED

**Evidence-release gate:** PASSED

**Strict paper-level gate:** NOT_READY. The finite clean-room checks below do not replace the
paper's universal proofs or establish every asymptotic limit.

**Owner and attribution:** MachineLearning-Nerd

This repository audits *Mirror Descent Under Generalized Smoothness* by Dingzhi Yu, Wei Jiang,
Hongyi Tao, Yuanyu Wan, and Lijun Zhang. The bibliographic source used for this audit is
[arXiv 2502.00753v4](https://arxiv.org/abs/2502.00753), with ICML 2026 as the competition venue.
The OpenReview identifier is j9aoIFr5aM.

The original repository was
icml26-repro-j9aoIFr5aM-mirror-descent-generalized-smoothness. The target public name is
icml26-mirror-descent-generalized-smoothness.

## What the paper is doing

The paper generalizes smoothness assumptions used in first-order optimization from a fixed
Euclidean norm to a norm and its dual. Its ℓ*-smoothness condition adapts the local smoothness
scale to the gradient magnitude and supports mirror-descent geometry. The paper then derives
convergence guarantees for mirror descent, accelerated mirror descent, optimistic mirror
descent, mirror prox, and stochastic mirror descent, together with a simplex example where the
generalized constant stays dimension-free while the standard Euclidean constant grows with
dimension.

This repository is a clean-room numerical audit of theorem-shaped contracts and a practical
negative control. It does not claim to reproduce an author experiment, prove the theorems, or
cover every norm, objective, dimension, or asymptotic regime.

## Claim ledger

The original ten-line README used an older theorem-number shorthand. The ledger below follows the
theorem labels used by the current source comments and evidence files. There are six paper-level
claims and seven checked units because Claim 4 contains Theorems 3.9 and 3.10 separately.

| Claim | Paper target | Scoped status | How the result is produced |
| --- | --- | --- | --- |
| C1 | Definition 2.1 — ℓ*-smoothness inequality | VERIFIED_SCOPED_CONTRACT | repro/src/verify.py samples 4,000 simplex points and normalized directions for the Proposition C.1 quadratic, then checks the Hessian inequality. Maximum recorded ℓ*-ratio: 0.585084. |
| C2 | Theorem 3.5 — mirror descent O(1/T) | VERIFIED_SCOPED_BOUND_AND_RATE | mirror_descent is run on the simplex quadratic over T = 25,...,1600 for the literal bound and on a hard ill-conditioned quadratic for a finite rate slope. Bound ratio: 0.008066; hard slope: −1.791129. |
| C3 | Theorem 3.7 — accelerated mirror descent O(1/T²) | VERIFIED_SCOPED_BOUND_AND_RATE_PROXY | accelerated_mirror_descent checks the literal T⁻² bound and a finite hard-instance slope. Maximum bound ratio: 0.377550; hard slope: −1.785498. The finite slope is a proxy, not an asymptotic proof. |
| C4a | Theorem 3.9 — optimistic mirror descent O(1/T) | VERIFIED_SCOPED_BOUND_AND_RATE | optimistic_mirror_descent checks the literal bound and hard-instance slope. Bound ratio: 0.061380; hard slope: −1.638405. |
| C4b | Theorem 3.10 — mirror prox O(1/T) | VERIFIED_SCOPED_BOUND_AND_RATE | mirror_prox checks the literal bound and hard-instance slope. Bound ratio: 0.031133; hard slope: −1.747799. |
| C5 | Theorem J.3 — stochastic mirror descent Õ(1/√t) | VERIFIED_SCOPED_STOCHASTIC_RATE | stochastic_mirror_descent averages 16 seeded runs with ηt = 0.5/√t on the hard quadratic. Fitted slope: −0.325616; gap·√T range: 0.048545–0.091310. |
| C6 | Proposition C.1 — simplex ℓ* constant versus standard O(n) constant | VERIFIED_SCOPED_SCALING | verify.py evaluates dimensions 4 through 256 and runs the Euclidean-GD negative control. Standard link is exactly n−1; sampled ℓ* link is at most 1; log-log slopes are 1.059329 and 0.000022. |

All seven checked units pass for the declared finite protocols. “Verified” here means that the
recorded implementation and checks satisfy their explicit contracts; it is deliberately narrower
than a universal paper-level verification.

## Claim-to-evidence production paths

| Claim | Producer path | Canonical outputs |
| --- | --- | --- |
| C1 | repro/src/verify.py Claim 1 block; mdgs.py::h_quad_hessmat | outputs/verdict.json field c1_def_lstar; outputs/verify_run.log Claim 1 section |
| C2 | verify.py Claim 2 block; mdgs.py::mirror_descent; bound_check and hard_rate | outputs/verdict.json field c2_thm35_MD; outputs/rates.csv; log Claim 2 section |
| C3 | verify.py Claim 3 block; mdgs.py::accelerated_mirror_descent | outputs/verdict.json field c3_thm37_AMD; outputs/rates.csv; log Claim 3 section |
| C4a | verify.py Claim 4 block; mdgs.py::optimistic_mirror_descent | outputs/verdict.json field c4a_thm39_OMD; outputs/rates.csv; log Claim 4 section |
| C4b | verify.py Claim 4 block; mdgs.py::mirror_prox | outputs/verdict.json field c4b_thm310_MPROX; outputs/rates.csv; log Claim 4 section |
| C5 | verify.py Claim 5 block; mdgs.py::stochastic_mirror_descent | outputs/verdict.json field c5_thmJ3_SMD; outputs/rates.csv; log Claim 5 section |
| C6 | verify.py Claim 6 block plus negative-control block; mdgs.py::gradient_descent and mirror_descent | outputs/verdict.json field c6_prop_C1; log Claim 6 and negative-control sections |
| Aggregate release | python repro/src/verify.py | outputs/verdict.json, outputs/rates.csv, and outputs/verify_run.log |

The entropy prox map is implemented once in mdgs.py::entropy_prox as
xi ∝ yi exp(−ηgi), and all mirror methods use that implementation. The hard quadratic and
simplex quadratic are also defined in mdgs.py; no external dataset or author code is required.

## Branch map

| Final branch | Purpose |
| --- | --- |
| main | Canonical source, evidence, claim ledger, generated outputs, and publication metadata |

The source repository had no separate experiment, baseline, or release branches. The only legacy
branch, master, is provenance for the final main branch and is removed from the public remote
after migration. The exact before/after ref audit is in BRANCH_AUDIT.md.

## Reproduce

The repository intentionally keeps the runtime dependency small: Python and NumPy on CPU.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy
python repro/src/verify.py
~~~

The command regenerates outputs/verdict.json and outputs/rates.csv, and prints the full
claim log. The recorded run completed in under five seconds on CPU. The verifier is deterministic
for its main contracts: the general sampler uses seed 0, the hard instance uses seed 1, and
stochastic runs use seeds 0 through 15.

## Repository contents

- repro/src/mdgs.py — clean-room instances, entropy prox, optimization algorithms, and rate fitting.
- repro/src/verify.py — single verification entrypoint, claim contracts, and negative control.
- outputs/ — generated verdict, rate table, and human-readable run log.
- docs/EVIDENCE.md — methods, exact scope, and recorded metrics.
- AUDIT_REPORT.md — claim-by-claim audit and limitations.
- SOURCE_MANIFEST.md — paper version, source hash, and repository provenance.
- publication_gate.json — machine-readable release gate.
- BRANCH_AUDIT.md — legacy-to-final branch mapping.

## Citation

~~~bibtex
@article{yu2025mirrordescent,
  title   = {Mirror Descent Under Generalized Smoothness},
  author  = {Yu, Dingzhi and Jiang, Wei and Tao, Hongyi and Wan, Yuanyu and Zhang, Lijun},
  journal = {arXiv preprint arXiv:2502.00753},
  year    = {2025},
  note    = {ICML 2026}
}
~~~

Paper source: [arXiv 2502.00753v4](https://arxiv.org/abs/2502.00753).

## Thank you

Thank you to Dingzhi Yu, Wei Jiang, Hongyi Tao, Yuanyu Wan, and Lijun Zhang for making the
generalized-smoothness framework and its mirror-descent consequences precise enough to support
a transparent clean-room audit. This repository is unofficial; the authors did not review or
endorse these results.
