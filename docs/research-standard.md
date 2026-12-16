# Svyable research standard

Mission: verifiable mathematical discovery, not high-volume Lean development.
Objective: mathematics that survives verification.

## Seven properties of a flagship result
1. Exact mathematical statement and original-problem alignment.
2. Complete Lean proof, zero `sorry`.
3. Standard axioms only: `propext`, `Classical.choice`, `Quot.sound`.
4. Exact-head CI and reproducible build.
5. Independent kernel verification where supported.
6. Literature audit, donor credits, AI attribution.
7. Public theorem permalink and explicit review status.

## Labels (never blur)
- **PURE**: unconditional Lean, exit 0, zero sorry, standard axioms, exact head.
- **candidate-novel**: prior-art search found no earlier statement; priority not independently audited.
- **classical / port / transport**: known mathematics formalized or replayed; donor priority credited.
- **computational**: finite certificate; state whether Lean-kernel checked.
- **written / CLAIM**: not Lean-certified; unrefereed unless stated.
- **conditional**: hypotheses explicit, never hidden axioms.

Formal verification is not historical novelty and not peer review. A result is
submission-ready only as a full unconditional end-to-end Lean proof of its exact
statement. Reductions and conditional variants are internal research.

## Principles
Definitions before proofs · uniform theorems over isolated examples ·
unconditional over hidden assumptions · reproducibility over reputation ·
explicit attribution · open mathematical criticism.
