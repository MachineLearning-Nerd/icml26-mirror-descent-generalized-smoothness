# Branch audit

**Audit date:** 2026-08-14

## Observed legacy state

| Ref | Observed role | Tip before migration |
| --- | --- | --- |
| master | Sole public/default branch; canonical source and evidence | 688830a2416cf111a20f68cbd2789ef60f8a0d75 |

No orx/*, experiment, baseline, or release branches were present in the source repository.

## Final branch policy

| Final ref | Role | Provenance |
| --- | --- | --- |
| main | Canonical repository surface | master plus the published documentation/audit commits |

The repository intentionally keeps one public branch because the source project had no independent
experimental branches to preserve or rename. Branch meaning is therefore explicit and complete:
main contains the implementation, evidence, claim ledger, and release metadata.

## Identity policy

The legacy commit was authored by Dinesh Jinjala with a personal email. The final reachable
history is rewritten to the collection attribution:

MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>

The original author identity is retained here only as migration provenance; it is not the final
repository commit identity.

## Cleanup invariant

After migration, the public remote must have:

- exactly one branch: main;
- default branch main;
- no remote master ref;
- no remote orx/* refs;
- all reachable final commits attributed to MachineLearning-Nerd.
