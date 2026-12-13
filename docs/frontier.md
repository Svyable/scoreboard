# Frontier stakes — 13 Dec 2026

Stake on the frontier: exact labels, priority provisional, residual named.
Machine-readable: [`frontier.yaml`](frontier.yaml) · Checker: `python3 scripts/check_frontier.py`
No Palomar submission, upstream PR, or external posting is made by this board.
Scoreboard LICENSE (Apache-2.0) covers this board; donor/ported code in
linked repos keeps its own license status, stated per row.

| # | Stake | Label | Evidence | Residual / next flip | Palomar |
|---:|---|---|---|---|---|
| 1 | Erdős #650 open-3N threshold m\*=17, target f₃(16)=16 | PURE/computational milestone; threshold OPEN | f₃(13)=13 kernel-certified (erdos-650 PR #37 `4f9fce3`); failure m≥17 Lean (`f1e9dfc`); PR #45 main | First failure ∈ {14,15,16,17}; aligned (3,5,3) remains at 14; histogram-only dead — keep row incidences. Flip: exclude (3,5,3), then 15/16 packets | Not ready: ported-code LICENSE carve-out, land stack, priority audit |
| 2 | Atlas #426 Coven–Meyerowitz T2 | PURE verified transport; donor priority Prajapati | /500 PR #19 merged `7a303ae` head `073c0a1`; 35-module exact replay PASS; standard axioms | Specialist acceptance; donor license manuscript-only. Flip: license permission or independent re-proof | Not ready: donor license |
| 3 | Atlas #476 Rota rank-6 char-5 Sixteen | PURE reduction; counts computational external; general OPEN | /500 `5514a07` three-mark rigidity; Pfaffian six values reproduced exactly | Certify 16 counts in Lean, discharge `Sixteen`; pin vector vs matroid scope. Flip: kernel certificate | Not ready: uncertified counts |
| 4 | Atlas #399 trifference reduction | PURE unconditional reduction; rate OPEN | /500 `ef47383` `same_rate`/`beats_iff`/`exact_support`, 14/14 axioms; T(11)≤59, T(12)≤88 conditional Kurz | Beat 3/2 at >14% distance; T(10)∈[31,40]. Flip: binary-box exponential saving or 32 construction | Not ready: reduction ≠ resolution |
| 5 | Erdős–Kleitman e(13,4)=7,936 | OPEN candidate-novel | Construction 7,936; first open case per scout (n≤3s solved Nov 2025) | LP certify ≤7,936 or fractional witness → overlap cuts. Flip: 45-min LP verdict | Not ready: unsolved |
| 6 | Econ stable-contracts bound \|Y\|+\|X∩Y\|≤2\|X\| | candidate-novel, audit pending | Gutin–Neary one-to-one only; contracts open avenue; tightness claimed | Matroid-kernel prior art; Lean on MathEconLib fork, Mathlib-only statement. Flip: audit verdict → proof | Not ready: audit+proof |
| 7 | Erdős #373 Hickerson 16 via abc bound | written conditional reduction; Hickerson OPEN | Prizmic finiteness statement-matched, replay pending; consecutive+last-first pricing | `c≤1024·rad(abc)^{8/5}` terminal-block only; abc multiplier ≠1024 certified; tail+7,650 checks, Nair–Shorey e⁸⁰ below. Flip: measure multiplier gap | Not ready: conditional |

## Packaging rules

- LICENSE: scoreboard Apache-2.0 for this board. Erdős-650 ported
  `Solution/Port.lean` license unknown — no blanket repo license.
  /500 has no LICENSE/yaml yet; stakes there package into own repos
  only after certification. MathEconLib fork already licensed.
- YAML: `frontier.yaml` is the stake registry, not a Palomar
  `formalization.yaml`. Per-result yaml drafts land with each package.
- README: this file is the frontier README; per-repo READMEs keep
  exact scope and next flip.
