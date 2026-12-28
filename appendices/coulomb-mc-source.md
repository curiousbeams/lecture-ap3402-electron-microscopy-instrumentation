---
title: "Appendix E: Coulomb Monte Carlo Source Code"
short_title: "E: Coulomb Monte Carlo"
label: appendix-coulomb-mc
numbering:
  enumerator: E.%s
---

The course Monte Carlo simulation of stochastic Coulomb interactions in [`notebooks/coulomb_mc.py`](../notebooks/coulomb_mc.py), used in [](#coulomb-simulation).
It follows a stream of electrons through one field-free beam segment, with every electron pushing on every other one, and measures their trajectory displacement and energy spread.
It also holds the analytic estimates for the same segment, @eq_td_holtsmark to @eq_td_combined.
Like the [lens solvers](#appendix-lens-solvers), it is short enough to read in one sitting.

```{literalinclude} ../notebooks/coulomb_mc.py
:linenos:
```
