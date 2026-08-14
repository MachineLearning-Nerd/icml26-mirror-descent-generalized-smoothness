# Evidence-release gate — Mirror Descent Under Generalized Smoothness

**Gate status:** PASSED for the declared finite clean-room contracts

**Strict paper-level status:** NOT_READY

## Included checks

- Six paper-level claims are represented in the claim ledger.
- Claim 4 is split into two independently checked theorem units, producing seven pass units.
- The verifier's literal bound checks, finite rate fits, stochastic diagnostic, and negative control
  are preserved in outputs/.
- The README names the producer path for every claim and states the scope boundary.
- The paper citation, author thank-you note, source-version note, and repository provenance are
  included.
- The final branch policy is one canonical main branch.

## Reasons the strict gate remains open

Finite grids and sampled directions cannot establish universal theorem statements. In particular,
the hard-instance slopes are rate proxies, the accelerated check uses the literal bound as its
primary evidence, and the source repository originally cited an unversioned arXiv identifier.
No external judge result or score increase is claimed.

## Reproduction command

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy
python repro/src/verify.py
~~~

The expected contract summary is seven pass units, with machine output in
outputs/verdict.json and the human-readable record in outputs/verify_run.log.
