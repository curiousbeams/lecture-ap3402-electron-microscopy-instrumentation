---
title: "Appendix E: Coulomb Monte Carlo Source Code"
short_title: "E: Coulomb Monte Carlo"
label: appendix-coulomb-mc
numbering:
  enumerator: E.%s
---

A NumPy version of the Monte Carlo simulation of stochastic Coulomb interactions in [](#coulomb-simulation), in [`notebooks/coulomb_mc.py`](../notebooks/coulomb_mc.py).
It follows a stream of electrons through one field-free beam segment, with every electron pushing on every other one, and measures their trajectory displacement and energy spread.
`em-ray-tracer`'s `coulomb` module runs the same simulation, with the same arguments, in torch, and the course notebooks use it, while this version is kept because it is shorter to read.
The module also holds the analytic estimates for the same segment, @eq_td_holtsmark to @eq_td_combined, which the notebooks import from here.
Like the [lens solvers](#appendix-lens-solvers), it is short enough to read in one sitting.

```{literalinclude} ../notebooks/coulomb_mc.py
:linenos:
```
