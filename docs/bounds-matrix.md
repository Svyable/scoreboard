# Palomar bounds matrix — e13 / e17 / f3 / econ / Rota (2026-12-15)

No Palomar submission is made or authorized by this file. Submission clicks
remain Sven's per-action decision. Labels are exact; candidate-novel means
no prior source found in the audits cited, not independently refereed.

Exact heads audited (GitHub API, 2026-12-15):
`Svyable/500@b5234c39e9bc7dd20dbafa49f7189538aa50fb7e`,
`Svyable/erdos-650@9db8e98f73ce057df33518845e41c6f7085b13e5`,
`Svyable/matheconlib@f550a3a66ffe9f95f491875d9e8a9a1c9fbc04d6`.
Main-head check runs were green on all three at audit time; that is not a
substitute for exact-head CI on a future package commit.

| Candidate | Exact statement | Label / novelty audit | LICENSE | formalization.yaml | CI | Palomar verdict |
|---|---|---|---|---|---|---|
| e(13,4)=7,936 | max family in 2^[13] with no 4 pairwise disjoint members | PURE, candidate-novel; first case beyond n<=3s (Kupavskii-Sokolov), outside large-s solution (Chi et al. arXiv:2612.09792); value predicted by Chi-Wang formula, no prior source stating it found | none at 500 root | none | `e13-4-kleitman.yml` exact-head checker + Lean v4.36.0 axiom audit | HOLD: standalone package + LICENSE + yaml + Challenge/Solution split still needed |
| e(17,4)=128,888 | same, n=17, s=4; P beats H families by 120 | PURE, candidate-novel pending full priority audit; m=4,c=1 outside large-s range | none at 500 root | none | `e17-4-kleitman.yml` checker + Lean axiom audit | HOLD: same packaging gap as e13 |
| f3(13)=13 (Erdos 650, open-3N variant) | `f3 13 = 13`, hence `f3 m = m` for m<=13; original 2N problem is van Doorn-Li-Tang, not claimed | PURE, candidate-novel; f3(14)+ and threshold m* open, failure at m>=17 | none; repo yaml says ported 2N source license unknown — do NOT blanket-license | existing yaml covers the 2N port, NOT f3 | f3-thirteen workflows; kernel `decide +kernel`, no native_decide | HOLD: LICENSE carve-out excluding ported file + f3-specific yaml/package |
| Econ stable bound | stable A, finite IR Y, substitutable + LAD: \|Y\|+\|A cap Y\| <= 2\|A\|, tight, hypotheses sharp | PURE, candidate-novel at medium-high prior-art risk: Gutin-Neary-Yeo one-to-one, Chen-Ghosh 2011 many-to-many capacity ancestor, Fleiner matroid-kernel folk bound | Apache-2.0 in fork | prepared `docs/stable-size-bound/formalization.yaml`, not submitted; head references stale, re-pin at package commit | fork build green at head; axioms to re-print at exact package commit | Closest to click-ready; still needs standalone package + exact-head axiom replay |
| Econ blocking = min vertex cover | achievable blocking-set sizes = vertex-cover sizes | PURE, candidate-novel; NP-hardness written corollary only, not formalized | Apache-2.0 in fork | prepared `docs/blocking-vertex-cover/formalization.yaml`, not submitted | same as above | Same as stable bound; do not claim formalized NP-hardness |
| Rota rank 6 | char-5 two-mark identity (residual: pairwise mutually unbiased sextuples) + rota-six conditional matroid completion theorem | PURE partial results, NOT a resolution; char 2/3 and arbitrary matroid open; Ercan dimension-p-in-char-p is prior/adjacent | none at 500 root | none | `rota6.yml` + char5 checker | HOLD / do not package as resolution; only as explicitly-scoped variant theorems if Sven authorizes that scope |

Self-referee summary: e13/e17/f3 are exact-value theorems with the
strongest novelty case; econ is a genuine generalization with named
ancestors; Rota is progress, not a win. None is click-ready today:
every row lacks at least one of standalone package, LICENSE, yaml,
or exact-head axiom replay at the package commit.
