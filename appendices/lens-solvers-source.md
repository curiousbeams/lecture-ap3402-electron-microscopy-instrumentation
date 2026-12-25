---
title: Lens Solver Source Code
short_title: Lens Solvers
---

The course field solvers in [`notebooks/lens_solvers.py`](../notebooks/lens_solvers.py): the exact two-tube series, a finite-difference solver on an $(r, z)$ grid, and a ring-charge boundary-element solver, with the first-order field of an electrode moved sideways (W15).
We use them from W03 on, and they are the subject of W06.
They are deliberately short, so that you can read them in one sitting.

```{literalinclude} ../notebooks/lens_solvers.py
:linenos:
```
