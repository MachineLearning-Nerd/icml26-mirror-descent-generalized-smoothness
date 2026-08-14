# Source manifest

**Audit date:** 2026-08-14

## Paper source

| Item | Value |
| --- | --- |
| Title | *Mirror Descent Under Generalized Smoothness* |
| Authors | Dingzhi Yu; Wei Jiang; Hongyi Tao; Yuanyu Wan; Lijun Zhang |
| Competition venue | ICML 2026 |
| OpenReview | [j9aoIFr5aM](https://openreview.net/forum?id=j9aoIFr5aM) |
| arXiv record | [2502.00753v4](https://arxiv.org/abs/2502.00753) |
| Audited arXiv PDF | Current v4 record at audit time |
| Audited PDF SHA-256 | 1d6ecb7d9166f515ff43a2082dcae9ca74bc70fb73396a5199b96b1169f1fba8 |

The original README used the unversioned identifier 2502.00753. This audit records the current
arXiv version explicitly; the numerical evidence remains evidence for the code and finite
contracts in this repository, not a claim that every revision-level change has been independently
reproved.

## Repository provenance

| Item | Value |
| --- | --- |
| Original repository | MachineLearning-Nerd/icml26-repro-j9aoIFr5aM-mirror-descent-generalized-smoothness |
| Final repository | MachineLearning-Nerd/icml26-mirror-descent-generalized-smoothness |
| Original default branch | master |
| Final default branch | main |
| Original tip | 688830a2416cf111a20f68cbd2789ef60f8a0d75 |
| Original commit author | Dinesh Jinjala <jinjaladinesh@gmail.com> |
| Final attribution | MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com> |

## Evidence sources inside the repository

- repro/src/mdgs.py — clean-room algorithms and instances.
- repro/src/verify.py — claim contracts and negative control.
- outputs/verdict.json — machine-readable metrics.
- outputs/rates.csv — fitted rate slopes.
- outputs/verify_run.log — human-readable run record.
- docs/EVIDENCE.md — methods and scope interpretation.
