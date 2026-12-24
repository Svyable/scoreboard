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
  Arthur742Ramos APPROVED Dec 23, 2026 20:05Z at head `5e8e1cc` (both
  zero-saving cases + qualified existence accepted); OPEN, not merged.
- #986 Topkis unique-maximizer corollary + diamond falsifier.
  Arthur742Ramos APPROVED; second reader morankor pending; OPEN, not merged.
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
- **#578** (upstream, OPEN, head `c5eef33`): stationary mixed-profile
  continuation payoff, state-dependent actions `A : S → Fin 2 → Type*`,
  `mixedTransitionRow`. Elazar APPROVED; awaiting Nikhil Garg second read;
  OPEN, not merged.
- **#1023** (upstream, OPEN, head `926c78f`): stationary evaluation +
  one-step deviation bound `value ≤ value + ε/(1−β)`, ε=0 corollary,
  sharpness for every β<1. Arthur742Ramos APPROVED Dec 23, 2026 20:08Z at
  `926c78f` after independently building/auditing 9,704 declarations with
  zero violations; OPEN, not merged. Protected merge sequence: #578 first,
  then refresh #1023 onto main and run CI — do not churn #1023.
- **mixedTransitionRow generalization** (standalone follow-up, Bo on #991:
  "a small follow-up PR after #578 merges would be ideal"): fork PR
  Svyable/matheconlib#163, head `4e4439f`, fork CI build+docs SUCCESS;
  upstream PR opens after #578 lands.
- **Exact state-dependent performance difference** (fork PR
  Svyable/matheconlib#165, OPEN, head `3a670b7`, stacked on #1023's branch;
  fork-only, not upstream):
  `value − v = ∑' t, β^t • transport^[t] (step v − v)`; state-dependent
  price strictly sharper than `ε/(1−β)` for nonconstant ε (two-state
  falsifier in tests); uniform price recovered at constant ε. Fork CI run
  51443747584 SUCCESS at exact head `3a670b76e5005d0e2b647e8a5239126b306b78f8`;
  axioms standard three only. Credit: state-dependent formulation suggested
  by Sven Benson (his lemma pick).
- **Solan–Vieille benchmark** (fork PR Svyable/matheconlib#161): MERGED
  into fork main, merge commit `15e8adef633d01a1dcf0654d778fa52078a3ffbf`;
  axiom audit: 12 theorems, standard three only (one theorem axiom-free).
  Fork-only, not upstream.
- **CN-1 tilt identity** (fork PR Svyable/matheconlib#168): MERGED into
  fork main, merge `8eb5467363f3986b88ea9d199c7bcaa56ecb267c`; TV = E_μ|θ|,
  MI = E_μ[u(θ)]; signed-combination separation 1.1953 vs 1.0421 bits.
  Credit: anthropics/crypto-notes note 000133 (CC0-1.0). Fork-only.
- **Robust evaluation** (fork PR Svyable/matheconlib#166, OPEN draft,
  head `02e331b`): green on exact head (verified live Dec 23).
- **Sharp scalar KL** (fork PR Svyable/matheconlib#167, OPEN draft,
  head `1c4aa95`): green on exact head (verified live Dec 23). Label
  precisely: scalar endpoint Lean-verified; full FinDist posterior bridge
  written-only.
- **#941** (upstream, OPEN, head `0fa5cb1`): redundant wage signals. Bo
  CHANGES_REQUESTED Dec 23; fixes pushed at `0fa5cb1` (supersedes the
  earlier `6ba10a8` head recorded Dec 23 daytime). Re-review pending.
  **#940**: Bo APPROVED.
- **#985** Yaari: Arthur742Ramos APPROVED Dec 23, 2026 20:05Z at head
  `5e8e1cc`; OPEN, not merged. **#986** Topkis: Arthur APPROVED, second
  reader morankor pending; OPEN, not merged. **#969/#972**: no reviews yet.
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

## Crypto-notes integration (anthropics/crypto-notes, CC0-1.0)

First-mover integration log: ideas and interface patterns from
[anthropics/crypto-notes](https://github.com/anthropics/crypto-notes)
(CC0-1.0, credited per artifact) synthesized into formalized economics
in the fork (Svyable/matheconlib). Applicability memo (223/223 notes
skimmed, 15 deep-read):
`~/workspace/proactivity/crypto-notes-mathecon-applicability-2026-12-23.md`.
Labels are exact: integrated = merged in the fork; in progress = open
fork PR; walled = interface/spec only, with the reason; dead end =
assessed in the memo, not pursued. Nothing here is upstream unless
stated.

- **000133 — statistical difference via posterior tilt: INTEGRATED.**
  Fork PR Svyable/matheconlib#168 MERGED `8eb5467`: TV = E_μ|θ|,
  MI = E_μ[u(θ)], signed-combination separation 1.1953 vs 1.0421 bits
  (entry above). First crypto-notes pattern in the fork.
- **000010 — Claims/Evidence split: INTEGRATED (wave 2).** Fork PR
  Svyable/matheconlib#177 MERGED into the #165 branch Dec 23 (stacked on #165): an Evidence companion for
  the performance-difference identity — one proved falsifier-variant
  per load-bearing hypothesis (β < 1; pointwise residual bound;
  constant residual bound; residual ≤ 0; residual = 0), each variant
  satisfying the remaining hypotheses and violating the conclusion.
  Axioms standard three only.
- **000054 — PPAD / Nash-hardness boundary marker: INTEGRATED as
  interface (wave 2).** Fork PR Svyable/matheconlib#179 MERGED into the #165 branch Dec 23:
  `ComputabilityStatus` marker, `EquilibriumClaim` (profile + proof +
  status), `existsEquilibriumClaim` (finite Nash existence wearing
  `existenceOnly`), `EquilibriumAlgorithm` as the extra effective-side
  data, End-of-Line interface with the reduction composition
  (`EndOfLineReduction.toSolver`). No hardness proof attempted — the
  marker makes "exists" vs "computable" machine-distinguishable in
  statements; a hardness proof would be a term of
  `EndOfLineReduction`, none supplied.
- **000197/000198 — min-entropy source API: INTEGRATED (wave 2).**
  Fork PR Svyable/matheconlib#183 MERGED into the #165 branch Dec 23: `FinDist.maxProb`,
  `FinDist.minEntropy`, `FinDist.HasMinEntropy` (the notes' source
  predicate: no outcome above `2^{-k}`), pushforward bound
  (deterministic maps cannot raise min-entropy; one-way, with the
  constant-map falsifier as a control), support bound
  `1/|supp| ≤ maxProb`, boundary values (pure: min-entropy 0;
  uniform: maxProb `1/|α|`). The notes' extractor constructions are
  NOT ported (graded high in the memo); the API is the layer an
  extractor statement would quantify over.
- **000115 — spectral-gap share accounting: IN PROGRESS (CN-3, another
  lane).** Contraction certificate shape (per-move shares +
  √-interference ⇒ explicit global constant) being adapted to the
  Bellman contraction interface in the fork; the note's Fourier
  theorem itself is not ported.
- **000222 — one canonical game layer + proved transfer: IN PROGRESS
  (Hofstadter trunk lane).** The layer pattern is the architecture of
  the #991 direction (general-profile payoff recursion as the layer,
  stationary profiles as the specialization); VCVio itself is a dead
  end (crypto library, pattern only).
- **000200 — adaptive-corruption tilt (likelihood-ratio balls):
  SECOND TIER, not yet built.** FinDist robustness API candidate
  (multiplicative-envelope perturbations with TV corollaries);
  the √n theorem is not a port target.
- **000220 — classical copy trick: SECOND TIER, not yet built.**
  Conditional-resampling lemma candidate for the FinDist
  entropy/information-order lane; the note's quantum headline is a
  dead end.
- **000063 / 000201 / 000215 / 000168 / 000154 — patterns only.**
  Priced reductions (house rule for adapters), LP dual-certificate
  pattern, variational-existence pattern, target-map framing,
  SDP certificate extraction (no SDP API exists to extend). Recorded
  in the memo; no artifacts planned.
- **Dead ends (do not re-harvest):** the remaining ~200 notes —
  deployed-crypto engineering, PKE/KEM/obfuscation constructions,
  circuit and proof complexity, coding theory, quantum results — are
  itemized with reasons in the memo's dead-ends appendix.
