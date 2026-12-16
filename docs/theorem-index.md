# Svyable theorem evidence index

Checked 2026-12-16 UTC. Search by the exact Lean declaration or by the mathematical claim. The maintainer's merge, a search index match, a kernel verification, and a priority judgment are different facts.

## Source declarations and discoverability

| Mathematical result | Declaration or fixed source | Upstream and independent evidence | GigaLean |
| --- | --- | --- | --- |
| Finite discounted dynamic programming: the Bellman operator contracts with factor equal to the discount | [`MathEconLib.DynamicProgramming.FiniteDecisionProblem.bellman_contractingWith`](https://github.com/matheconlib/matheconlib/blob/f26d9352463393c3b51fe5f30f4847acbda172d8/MathEconLib/DynamicProgramming/Bellman.lean) | [MathEconLib #463](https://github.com/matheconlib/matheconlib/pull/463), merged; classical formalization | [Bellman source returned in official index](https://api.gigalean.org/api/v1/search?q=matheconlib%20DynamicProgramming), indexed commit `3e2a9949f02583a2c431e1c140e2fe1e26567a0f` |
| Certify Bellman actions from the span of the value residual | [`valueFunction_eq_objective_of_gap`](https://github.com/matheconlib/matheconlib/blob/89ab6bb1eafdfbe34046f0695a91a8a2bb4d639f/MathEconLib/DynamicProgramming/Bellman.lean) | [MathEconLib #614](https://github.com/matheconlib/matheconlib/pull/614), open at check | Not verified at the PR revision |
| Certify a stationary policy over a discount interval | [`MathEconLib.DynamicProgramming.StochasticBellman.interval_certificate`](https://github.com/matheconlib/matheconlib/blob/a1226f9124b79512e9858c4e08e48e286ea3c646/MathEconLib/DynamicProgramming/StochasticBellman.lean) | [MathEconLib #624](https://github.com/matheconlib/matheconlib/pull/624), open at check | Not verified |
| Proper scoring rules have nonnegative regret with all-pairs integrability | [`MathEconLib.ScoringRule.IsProper.regret_nonneg`](https://github.com/matheconlib/matheconlib/blob/dc04c7a96eca3aed9e36810b654648f44a00c3b3/MathEconLib/ScoringRule/Basic.lean) | [MathEconLib #568](https://github.com/matheconlib/matheconlib/pull/568), open at check | Not verified |
| Fractional cutoff formula for lower-tail Lorenz mass | [`bottomMass_cutoff_eq`](https://github.com/matheconlib/matheconlib/blob/d85c7bf690688a4fa5da532eee46d35a4ffe4c2f/MathEconLib/Probability/FinDist/Lorenz.lean) | [MathEconLib #620](https://github.com/matheconlib/matheconlib/pull/620), open at check | Not verified |
| Erdős #514(ii): total disk length of a superpolynomial escape path | [Pinned registered proof repository](https://github.com/Svyable/erdos-514-ii-palomar/tree/5c84f9816c5d5ad76bf3079a07ee6b8addbed16e) | [Palomar proof record](https://delphi.science/r/palomar/PALOMAR-2026-12-11-000027), source-based formalization | [Direct repository indexing](https://api.gigalean.org/api/v1/search?q=erdos-514-ii-palomar); not merely a listing via FC |
| Erdős #650: check real open-window starts through one common-multiple period | [`windowMatching_real_iff_finite`, `windowMatching_real_iff_lcm`](https://github.com/google-deepmind/formal-conjectures/pull/10636/files) | [FC #10636](https://github.com/google-deepmind/formal-conjectures/pull/10636), open; not the open-3N matching threshold | [FC problem file indexed](https://api.gigalean.org/api/v1/search?q=FormalConjectures%2FErdosProblems%2F650.lean) at `d861241e3c0de595029100c9e061195c48ede3b5`; new PR declarations not verified in that index |
| Erdős #1020: both classical matching-conjecture lower bounds | [`Erdos1020.erdos_1020.variants.lower_bound`](https://github.com/Svyable/formal-conjectures/blob/8a14d2c7d546fe1a72ffa92aa1d80c28b886ad62/FormalConjectures/ErdosProblems/1020.lean) | [FC #10639](https://github.com/google-deepmind/formal-conjectures/pull/10639), open; no upper bound or general equality claimed | Not verified |

## Research claims worth following

| Exact scope | Evidence | Remaining decision |
| --- | --- | --- |
| Erdős #514(iii) extension: minimum size of a universal growth-comparison family equals the dominating number | [Proof and independent review invitation](https://github.com/Svyable/erdos-514/issues/83) | Historical priority and expert review; not the classical part (iii) alone |
| Online Rota in dimension $p+1$ over a field of odd prime characteristic $p$ | [Merged statement and proof](https://github.com/Svyable/500/pull/40) | Compare exact online quantifiers with neighboring results; not the unrestricted matroid conjecture |
| Erdős–Kleitman: $e(17,4)=128888$ | [Merged formal result](https://github.com/Svyable/500/pull/173) | Candidate originality, independent statement/registry packaging; not an all-$n$ theorem |
| Trifference: simultaneous contact extensions have exact maximum $\lfloor d/3\rfloor$ for $d\ge 5$ | [Merged sharp bound and attainment](https://github.com/Svyable/500/pull/50) | Prior-art audit; not an asymptotic rate result |
| Erdős #1015: explicit polynomial-times-diagonal-Ramsey onset bound, with root ratio tending to one | [Pinned source](https://github.com/Svyable/500/commit/f4760b62111715f9970dce5c47ab3d145383ca15) and [Comparator](https://github.com/Svyable/500/actions/runs/49687305194) | Intake not confirmed; the classical eventual formula is not new |
| Erdős #936: two distinct Wieferich witnesses at the largest-prime layer, one cubic | [Stacked draft](https://github.com/Svyable/erdos-936/pull/24) | Compatible local Lean replay; inherited proof repaired and pinned CI pending. Not a complete resolution |

Coverage is deliberately selective. The index makes no claim of sole authorship, solved status outside the stated scope, or priority based on search visibility. Use the source records for collaborators, antecedents, and AI-assistance disclosures.
