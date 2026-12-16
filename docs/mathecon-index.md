# MathEconLib contribution index

Theorem-level index so individual contributions are discoverable. Fork results
are not upstream-merged unless stated; upstream adoption is maintainer-gated.

## Candidate-novel (fork, priority audit pending)
- Stable size bound: substitutable + LAD, stable A, IR Y ⇒ |Y|+|A∩Y| ≤ 2|A|, tight.
- Blocking contracts = minimum vertex cover (multiple outcomes); NP-hardness written, not Lean.
- Hypergraph blocking rank bound, sharp; empty edge impossible.

## Classical formalization (fork)
- Berge maximum: value continuity, argmax upper hemicontinuity, nonempty compact argmax.
- Cardinal Topkis → Milgrom–Shannon composition (upstream theorem credited Ramos/Hulak/Queiroz).
- Stable equality characterization, slack decomposition, local incumbent charges.

## Merged upstream
- Finite Bellman equation and finite-distribution kernels: matheconlib PRs
  #463, #472, #473, #482, #492, #497 (see achievements.md).
- Further upstream PRs approved/green awaiting maintainer merge are not counted here until merged.

## Residual
KRN measurable selection: in metric codomain UHC + compact-valued already gives
measurability; formalize Berge → measurable selector directly. Non-metric hazard remains.
