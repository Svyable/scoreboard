# Sven Hardy Benson · Svyable

I work on open problems in combinatorics and number theory and check the results in Lean 4.
Most of the work is AI-assisted. Every entry below says how far it is verified and what was known before.

**Labels.** *Lean* means kernel-checked with only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`).
*Computer-assisted* means a finite certificate, checked by the Lean kernel unless stated otherwise.
*Written* means a written proof that is not yet formalized. *Candidate-novel* means a prior-art search found no earlier statement; priority has not been independently audited.

## Selected results

**1. Rota's basis conjecture in dimension p + 1 over characteristic p** · Lean · candidate-novel
For every prime p, any p + 1 bases of a (p + 1)-dimensional vector space over a field of characteristic p can be arranged into p + 1 transversal bases ([#31](https://github.com/Svyable/500/pull/31)). For odd p this holds online: after the first row, each later basis is placed irrevocably when it arrives, even when the adversary picks it after seeing the placements so far ([#40](https://github.com/Svyable/500/pull/40)).
Prior work: Ercan treats dimension p in characteristic p, with the first p − 1 bases known in advance (Theorem A), and online rainbow partitions in characteristic above the rank (Theorem B) ([arXiv:2612.11136](https://arxiv.org/abs/2612.11136)). Bollen and Draisma show a universal online theorem fails in rank three ([arXiv:1312.5953](https://arxiv.org/abs/1312.5953)). Vector case only; the matroid conjecture is open.

**2. Exact Erdős–Kleitman values e(13, 4) = 7,936 and e(17, 4) = 128,888** · Lean, computer-assisted · candidate-novel
The largest families of subsets of [13] and [17] with no four pairwise disjoint members ([#34](https://github.com/Svyable/500/pull/34), [#173](https://github.com/Svyable/500/pull/173)). The compression step is proved in Lean, and an exact LP-dual certificate is checked by the Lean kernel.
Prior work: these are the first cases with n ≡ 1 (mod 4) for s = 4. Kleitman settled n ≡ 0, −1 (mod s), Frankl and Kupavskii settled s = 4, n ≡ 2 (mod 4) ([arXiv:1701.04107](https://arxiv.org/abs/1701.04107)), and Kupavskii and Sokolov settled n ≤ 3s ([arXiv:2511.21628](https://arxiv.org/abs/2511.21628)). The extremal families agree with the formula of Chi, Kupavskii, Sokolov and Wang, proved for s large in terms of n/s ([arXiv:2612.09792](https://arxiv.org/abs/2612.09792)). The same pipeline formalizes the known value e(14, 4) = 15,992.

**3. When the Burr–Erdős–Spencer formula starts (Erdős #1015)** · Lean
Let H(t) be the least order from which the exact leftover formula for vertex-disjoint monochromatic K_t holds for every larger order. With D = R(t, t) and R = R(t, t − 1), D + 2⌊(D − R − t)/(t − 2)⌋ ≤ H(t) ≤ t² · 27^t for t ≥ 3, and H(t) ≥ 2^⌊(t − 3)/2⌋ for t ≥ 5 ([#140](https://github.com/Svyable/500/pull/140)). So the onset is singly exponential.
Prior work: Burr, Erdős and Spencer proved the formula for all n > r(u, u), with u of order t · R(t, t), which gives no usable threshold ([Theorem 6](https://users.renyi.hu/~p_erdos/1975-35.pdf#page=8)). The exact H(t) and the optimal base remain open.

**4. Trifferent codes: a sharp local extension count** · Lean (count), written (costs)
At a mask with d ≥ 5 paired contact directions, the maximum number of simultaneously extendible triples is exactly ⌊d/3⌋, over all codes and lengths ([#50](https://github.com/Svyable/500/pull/50)). The minimum length d + ⌈t/2⌉ and size 2d + t + ⌈t/2⌉ that realize t extensions are a written refinement.
Prior work: Bhandari and Khetan prove the matching upper bound for isolated triples (§3.5, (33), [arXiv:2611.33212](https://arxiv.org/abs/2611.33212)). The construction attaining the cap with real simultaneous extensions is new here.
Related, Lean: for every length n ≥ 768, a trifferent code C satisfies |C|(2/3)^n ≤ 4√2/√n − 16/n + 48√2/n^{3/2} ([folder](https://github.com/Svyable/500/tree/main/novel/399-four-sqrt-two)). This makes an explicit finite remainder for the O(n^{−1/2}(3/2)^n) bound of Bhandari and Khetan. It is not a rate record: Girardi, Della Fiore, Lami and Dalai bring the exponential base below 3/2 ([arXiv:2612.20309](https://arxiv.org/abs/2612.20309)).

**5. Erdős #650, open-3N variant** · Lean, computer-assisted · candidate-novel for this variant
With intervals of length 3N in place of 2N, every set of at most 13 labels has a full matching, f₃(m) = m for m ≤ 13 ([#37](https://github.com/Svyable/erdos-650/pull/37)). For every m ≥ 17 some set of m labels does not, starting with f₃(17) ≤ 16 ([#45](https://github.com/Svyable/erdos-650/pull/45)). **Update 2026-12-22:** the first failure is exactly 17 — all 26 donor cases plus lower ranks assembled in one pinned CI workspace 2026-12-20 (`KernelClosure.first_failure : IsLeast {m | f3 m < m} 17`, 174 declarations axiom-audited, standard axioms; erdos-650 PRs #135/#148). Archival replay PASS Dec 22 (erdos-650 #168 merged, 30 artifacts preserved, standard axioms); Palomar submission is Sven's decision.
Prior work: the original 2N problem was solved by van Doorn, Li and Tang ([arXiv:2603.28636](https://arxiv.org/abs/2603.28636)).

**6. Erdős #460, proper-only question** · Lean (via Li's theorem), written (elementary bound)
The sum of 1/d over proper translates does not tend to infinity. Lean derives this from Li's average-order theorem, ported with credit ([erdos-460](https://github.com/Svyable/erdos-460), [#2](https://github.com/Svyable/erdos-460/pull/2)). A written elementary proof gives Σ_{n ≤ N} P(n) ≤ 42N for every pairwise coprime family, so every interval (m, 2m] has some n with P(n) ≤ 84 ([note](https://github.com/Svyable/erdos-460/blob/main/research/ElementaryProper.md)).
Prior work: the qualitative answer follows from Li ([arXiv:2606.17955](https://arxiv.org/abs/2606.17955)) together with the forced rough subsequence of Chojecki ([Prop. 7](https://www.ulam.ai/research/erdos-460-v2.pdf#page=3)). The contribution is the elementary proof and the explicit constant, not a first resolution.

**7. Tilings of the integers: Helly numbers at a prescribed least period** · Lean
For shifted tiles at least period m(m + 1), the Helly number is exactly ω(m) ([#162](https://github.com/Svyable/500/pull/162)). This does not extend to arbitrary tiles: six tiles of size 3990 share a common complement of least period 15,924,090 in every five, but not all six ([#169](https://github.com/Svyable/500/pull/169), under review). All six still tile together at another period, so this is not a counterexample to ordinary simultaneous tiling.
Related, under review: the fractional period spectrum of the three six-point tiles of [#149](https://github.com/Svyable/500/pull/149) is {1, 2, 3, 6, 42} ([#180](https://github.com/Svyable/500/pull/180), Lean checks pass, independent replay pending).

**8. Coven–Meyerowitz T2 for every finite tile of the integers: exact-statement Lean replay** · Lean · verification, not an original proof
The Lean replay checks Prajapati's proof against the exact statement with standard axioms ([#19](https://github.com/Svyable/500/pull/19)), and transports it to the Tiles predicate of formal-conjectures ([#167](https://github.com/Svyable/500/pull/167)).
Prior work: the proof is Prajapati's ([arXiv:2609.22280](https://arxiv.org/abs/2609.22280), not yet refereed). Coven and Meyerowitz proved T2 for tiles whose size has at most two prime factors. The contribution here is the bridge to the exact statement and an independent kernel check.

## Formalizations and library contributions

- **Palomar registry:** Lean formalizations of Erdős #1218 (PALOMAR-2026-12-05-000069, [repo](https://github.com/Svyable/erdos-1218-palomar)) and two parts of Erdős #514 (PALOMAR-2026-12-08-000076, PALOMAR-2026-12-11-000027, [repo](https://github.com/Svyable/erdos-514-palomar)). These formalize known mathematics.
- **formal-conjectures (submitted):** statement APIs and textbook lemmas for Erdős #1020 with the lower bound 591,261 ≤ f(25, 8, 3) ([#10639](https://github.com/google-deepmind/formal-conjectures/pull/10639)), an exact finite-start window test for Erdős #650 ([#10636](https://github.com/google-deepmind/formal-conjectures/pull/10636)), the Chan–Bourgain equivalence for Erdős #1097 in exact quantitative form ([#10610](https://github.com/google-deepmind/formal-conjectures/pull/10610)), and an exact finite tiling test ([#10600](https://github.com/google-deepmind/formal-conjectures/pull/10600)). These package known mathematics; 591,261 is a lower bound, not an exact value.
- **MathEconLib:** finite Bellman equation and finite-distribution kernels, merged upstream ([#463](https://github.com/matheconlib/matheconlib/pull/463), [#472](https://github.com/matheconlib/matheconlib/pull/472), [#473](https://github.com/matheconlib/matheconlib/pull/473), [#482](https://github.com/matheconlib/matheconlib/pull/482), [#492](https://github.com/matheconlib/matheconlib/pull/492), [#497](https://github.com/matheconlib/matheconlib/pull/497)).

## Where to look

- Results board: [svyable.github.io/scoreboard](https://svyable.github.io/scoreboard/)
- Research repository: [github.com/Svyable/500](https://github.com/Svyable/500)

## December 22, 2026 updates (exact labels)

- **Erdős 738** — exact Formal Conjectures statement proved as donor-credit
  transport/composition (Hodor–Illingworth–Micek–Steiner finite
  Gyárfás–Sumner, Palomar 2026-12-16-000053); human referee pending, no
  novelty claim. Svyable/500 PRs #202/#203.
- **Erdős 588** — donor proof verified by replay at pinned commit; mechanism
  note in Svyable/500 (PR #206). Donor credit; registration unconfirmed.
- **Kleitman e(16,5)=65,116 THEOREM** — candidate-novel maximality, unconditional
  Lean certified, packaged /500 #379; priority audit pending, submit Sven click.
- **Matching (8,25,3) target 591,261** — computational dual certificate;
  Lean StoredOK batch 1 discharged 79,570/1,915,570 rows (Svyable/500
  PR #352). Not Lean end-to-end yet.
- **Erdős 713(ii) adapter** — conditional on donor interface, donor license
  unchecked (Svyable/500 PR #349).
- **Kleitman priority note** — general s=4, n=4k+1 theorem Palomar-registered
  by others 2026-12-20-000087; e(13,4)/e(17,4) above are earlier independent
  special cases.

## December 22, 2026 evening — stable lightcone (exact labels)

- **Erdős 460(ii) SUBMITTED** by Sven Dec 22 at pin 5f7c482, registry ID pending;
  (i)/(iii) open, blocker-capacity theorem merged erdos-460 #331.
- **Erdős 650 preserved + archival replay PASS**, #168 merged; open-3N variant only.
- **Golomb Y(1,10)>=58 packaged green**, /500 #382 merged, Comparator/Nanoda/
  leanchecker pass; candidate-novel, Hughes credited, submit queue Rotkiewicz ->
  e(16,5) -> Golomb (Sven clicks).
- **Erdős 1024 Phelps–Rödl fully formalized**, /500 #381 merged, classical,
  another formalization exists; **589 obstruction** /500 #383 merged, exact order open.
- **Erdős 514 envelope endpoints unconditional**, erdos-514 #109/#110 merged;
  all of 514 not claimed. **1168** cofinal lift proved, ZFC question open, #72 held CI.
- **Book packages:** integer tiling universality READY #335; Lonely Runner READY
  #298 (yaml flip); Stanley m>=5 THEOREM #317 draft, Allen large-k prior, distinct
  every-m>=5 claim; trifference five-color THEOREM #378 hold, arbitrary palette written;
  Erdős 16 THEOREM audit done not publish-ready; 1026 located, transplant wall.
- **MathEconLib upstream review pending (not merged):** #969 stable population,
  #972 PAYG Aaron, #985 Yaari, #986 Topkis, #987 average-reward uniqueness.
  Uniform equilibrium proof is Schiffner/Jamn11, not ours; Bellman foundation ours.
- **Sidon curvature energy THEOREM** /500 #386; coefficient 2sqrt2/3 unchanged.
  **Kleitman compression spine THEOREM** /500 #385; s=5 m>=4 maximality open.
