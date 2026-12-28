---
title: "Appendix D: Lens Solver Source Code"
short_title: "D: Lens Solvers"
label: appendix-lens-solvers
numbering:
  enumerator: D.%s
---

The course field solvers in [`notebooks/lens_solvers.py`](../notebooks/lens_solvers.py): the exact two-tube series, a finite-difference solver on an $(r, z)$ grid, and a ring-charge boundary-element solver, with the first-order field of an electrode moved sideways ([W15](#moving-one-electrode)).
We use them from [W03](#w03-laplace-expansion) on, and they are the subject of [](#w06-field-solvers).
They are deliberately short, so that you can read them in one sitting.

```{literalinclude} ../notebooks/lens_solvers.py
:linenos:
```
