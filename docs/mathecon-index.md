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

## Upstream review pending Dec 22, 2026 (not merged, not counted)
- #969 Demography stable populations, Euler–Lotka, old-age dependency.
- #972 PAYG pensions, Aaron condition R<G*Gamma, zero-sum transition.
- #985 Yaari full annuitization without bequest motive; bequest reversal.
- #986 Topkis unique-maximizer corollary + diamond falsifier.
- #987 Average-reward uniqueness, long-run average, greedy optimality.
Classical results formalized; no novelty claim. Uniform equilibrium (issue
#856) proof donors Schiffner/Jamn11; Sven Bellman/Shapley foundation adjacent.

## Game theory / Bellman — stationary foundation (updated Dec 23, 2026)

Foundation layer for stochastic games, all formalized; review status exact,
nothing below is merged upstream unless stated.

- **#491** (upstream, open): one-step setup for finite discounted zero-sum
  stochastic games — stationary mixed-profile continuation payoff setup.
- **DynamicProgramming/Bellman.lean, StochasticBellman.lean** (upstream):
  Bellman contraction stack; fork Shapley bridge (finite minimax → Shapley
  contraction → checkable value error bound) merged in fork Dec 11, 2026.
- **#578** (upstream, OPEN, MERGEABLE, CI green): stationary mixed-profile
  continuation payoff, state-dependent actions `A : S → Fin 2 → Type*`,
  `mixedTransitionRow`. Elazar APPROVED Dec 22, 2026; second reader
  (Nikhil Garg) pending.
- **#1023** (upstream, OPEN): stationary evaluation + one-step deviation
  bound `value ≤ value + ε/(1−β)`, ε=0 corollary, β=1/2 sharpness. Arthur
  CHANGES_REQUESTED Dec 23 on `98edd51`; required changes landed at
  `926c78f` (n-player `mixedTransitionRow` generalization + dedupe,
  PublicImport signature pin, sharpness for every β<1); re-review pending,
  second reader Bo Cowgill. Sequencing: refresh from main after #578 lands.
- **mixedTransitionRow generalization** (standalone follow-up, Bo on #991:
  "a small follow-up PR after #578 merges would be ideal"): fork PR
  Svyable/matheconlib#163, head `4e4439f`, fork CI build+docs SUCCESS;
  upstream PR opens after #578 lands.
- **Exact state-dependent performance difference** (fork PR
  Svyable/matheconlib#165, head `fa051bb`, stacked on #1023's branch):
  `value − v = ∑' t, β^t • transport^[t] (step v − v)`; state-dependent
  price strictly sharper than `ε/(1−β)` for nonconstant ε (two-state
  falsifier in tests); uniform price recovered at constant ε. Local build
  exit 0, axioms standard three only; fork CI receipt pending at index
  time. Refinement suggested by Sven Benson.
- **#941** (upstream, OPEN): redundant wage signals. Bo CHANGES_REQUESTED
  Dec 23 addressed at `6ba10a8`: six declarations pinned through
  `import MathEconLib` (new PublicImport test), savings docstring
  qualified (risk premium = row certainty equivalents), strict-savings
  characterization applied to both efforts in the square-root regression,
  PR description updated. Re-review pending. **#940**: Bo APPROVED.
- **#985** Yaari: Arthur's Dec 23 changes-requested predates the fix push
  at `f1a2f1c`; re-review pending. **#986** Topkis: Arthur APPROVED,
  second reader morankor pending. **#969/#972**: no reviews yet.
  **#987**: draft.
- **#856 / #991 Phase 1**: Bo's roadmap (UG1–UG4) is in #991; Phase 1
  definitions fork-merged (Svyable/matheconlib#160, state-independent
  actions — superseded in shape by #578's state-dependent interface).
  Donor credit: the uniform-equilibrium proof is Schiffner's and
  Jamn11's; Schiffner's library carries an all-profiles `discounted_step`
  payoff recursion (not stationary-only), noted on #991 Dec 23 — the
  stationary slices above are the stationary specialization layer, not a
  uniform-equilibrium claim. Hardie's Solan–Vieille quitting-game
  benchmark fits the Phase 1 definitions (Hardonian, #991); private
  fork benchmark at Svyable/matheconlib#161 (fork-only, not upstream).
