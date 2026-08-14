# Status — Mirror Descent Under Generalized Smoothness

**Audit date:** 2026-08-14

**Owner and attribution:** MachineLearning-Nerd

**Paper:** *Mirror Descent Under Generalized Smoothness*, arXiv 2502.00753v4, OpenReview j9aoIFr5aM

**Scope:** 6 paper-level claims, 7 checked units, clean-room NumPy/CPU contracts

## Current state

The recorded verifier run passes all seven checked units for the declared finite protocols. The
collection status is VERIFIED_SCOPED, not a universal proof verdict.

| Unit | Paper target | Recorded result |
| --- | --- | --- |
| C1 | Definition 2.1 | PASS; maximum ℓ*-inequality ratio 0.585084 |
| C2 | Theorem 3.5, mirror descent O(1/T) | PASS; bound ratio 0.008066, hard slope −1.791129 |
| C3 | Theorem 3.7, accelerated O(1/T²) | PASS; bound ratio 0.377550, hard slope −1.785498 |
| C4a | Theorem 3.9, optimistic MD O(1/T) | PASS; bound ratio 0.061380, hard slope −1.638405 |
| C4b | Theorem 3.10, mirror prox O(1/T) | PASS; bound ratio 0.031133, hard slope −1.747799 |
| C5 | Theorem J.3, stochastic MD Õ(1/√t) | PASS; slope −0.325616, 16 seeds |
| C6 | Proposition C.1, simplex scaling | PASS; standard n−1 versus ℓ* 1, dimensions 4–256 |

## Gates

- Evidence-release gate: PASSED.
- Strict paper-level claim gate: NOT_READY; finite samples, finite T grids, and rate fits cannot
  replace universal proofs.
- Claims marked blocked: 0 for the declared contracts.
- Claims marked falsified: 0 for the declared contracts.
- External publication: NOT_PUBLISHED; no judge score or score increase is claimed.
- Runtime: the recorded CPU run completed in under five seconds with NumPy only.

## Reproduce

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy
python repro/src/verify.py
~~~

The command writes outputs/verdict.json and outputs/rates.csv, and prints
outputs/verify_run.log-equivalent output to the terminal. See AUDIT_REPORT.md and
docs/EVIDENCE.md for the scope boundary.
