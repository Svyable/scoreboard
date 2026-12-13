# Pyramid of contracts — picture → Lean interface → stacked agents

Sven, Dec 13 2026: the #514 diagram helped because putting the bad
semicircle and imaginary-axis estimates side by side suggested joining
them into one continuous barrier. The picture made two estimates look
like pieces of the same boundary; Lean then forced naming the missing
object. Use both on every hard bridge: draw what must connect, then
write the Lean type for that connection before trying tactics.

## The stack

```
apex theorem (exact statement, frozen, quantifiers pinned)
  ^  composition build — removes one assumption, or it is not progress
  |
one contract per agent:
  imports + hypotheses + theorem type + falsifier + boundary case
  output: buildable .lean file  OR  exact unclosed obligation
  |
checker per contract: positive / falsifier / boundary controls
  PASS under python3 and python3 -O (explicit raises, never bare assert)
  |
certification: exit 0, -DwarningAsError=true, zero sorry/admit/custom
  axioms, #print axioms subset of {propext, Classical.choice, Quot.sound}
```

Rules:

- Stack checked theorem interfaces, not chains of thought. A helper
  counts as progress only if it removes an assumption from the
  composition build.
- Work backward from the exact Lean goal to the missing declarations;
  each agent gets one contract, not a research programme.
- Clone inherits the proof plan, never the proof status. For every
  bridge, write which hypotheses crossed and which still need proving.
- Labels exact: PURE / CLAIM / conditional / classical / port.
  A diagram is a steering picture, not theorem status.
- Negative results are contracts too: nested zero-defect examples
  (#517) tell us which local claims not to assign.

## Diagram set

`index.html` in this directory: 24 diagrams across the Erdős repos,
each with proved / mechanism shape / where it stops / Lean interface /
falsifier / next flip, grounded at the repo head recorded in
`diagrams.json`. Regenerate from the generator in the PR that added
this directory; validate with `scripts/check_diagrams.py`.
