# Audit report — Mirror Descent Under Generalized Smoothness

**Audit date:** 2026-08-14

**Paper:** *Mirror Descent Under Generalized Smoothness*

**Authors:** Dingzhi Yu, Wei Jiang, Hongyi Tao, Yuanyu Wan, and Lijun Zhang

**Source:** [arXiv 2502.00753v4](https://arxiv.org/abs/2502.00753)

**OpenReview:** [j9aoIFr5aM](https://openreview.net/forum?id=j9aoIFr5aM)

## Executive decision

The repository is ready for an evidence release under the scoped label VERIFIED_SCOPED. The
recorded clean-room verifier passes six paper-level claims represented by seven finite checking
units. The strict paper-level gate remains NOT_READY because numerical contracts on selected
instances cannot replace universal proofs or guarantee complete revision-level fidelity.

## What was inspected

- The original README, status record, methods document, verifier, clean-room algorithm module,
  generated JSON verdict, rate CSV, and human-readable run log.
- The current arXiv v4 bibliographic record and its PDF hash, recorded in
  SOURCE_MANIFEST.md.
- The original single-branch Git history and repository provenance.
- The producer path from each claim to its implementation and generated output.

## Claim findings

| Unit | Finding | Evidence |
| --- | --- | --- |
| C1 | The sampled ℓ*-smoothness inequality contract passes | Maximum ratio 0.585084; 4,000 sampled directions |
| C2 | Mirror-descent literal bound and finite rate proxy pass | Maximum bound ratio 0.008066; slope −1.791129 |
| C3 | Accelerated literal T⁻² bound and finite rate proxy pass | Maximum bound ratio 0.377550; slope −1.785498 |
| C4a | Optimistic mirror-descent literal bound and finite rate proxy pass | Maximum ratio 0.061380; slope −1.638405 |
| C4b | Mirror-prox literal bound and finite rate proxy pass | Maximum ratio 0.031133; slope −1.747799 |
| C5 | Stochastic finite rate diagnostic passes | 16 seeds; slope −0.325616; bounded gap·√T |
| C6 | Dimension-scaling contract and negative control pass | Standard n−1 versus ℓ* 1 over n = 4,...,256 |

## Production chain

The main command is python repro/src/verify.py. It imports repro/src/mdgs.py, constructs the
simplex and hard quadratic instances, runs each algorithm, evaluates the claim-specific contract,
and writes outputs/verdict.json and outputs/rates.csv. The printed sections are preserved in
outputs/verify_run.log. The full map is in the README and docs/EVIDENCE.md.

## Limitations

1. The proof claims are tested on selected finite instances and sampled directions.
2. The finite hard-instance slopes are diagnostics; they do not establish asymptotic lower or
   upper bounds.
3. The accelerated claim is primarily supported by its literal finite bound check, not by a
   completed asymptotic separation.
4. The stochastic result is a 16-seed finite diagnostic with a particular noise scale and schedule.
5. The original paper reference was unversioned; this audit pins the current v4 record but does
   not assert that all revisions were separately re-derived.
6. There are no author datasets, figures, or external publication scores attached to this release.

## Final labels

- Evidence-release gate: PASSED.
- Overall repository status: VERIFIED_SCOPED.
- Strict paper-level claim gate: NOT_READY.
- Blocked or falsified units under the declared contracts: none.
- External score increase claimed: no.
