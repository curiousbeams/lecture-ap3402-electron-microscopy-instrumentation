---
title: W08 Assignment
label: w08-assignment
numbering:
  enumerator: W08.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w08-assignment-starter.ipynb).
It imports `em-ray-tracer`'s Coulomb simulation and the analytic estimates of [Appendix E](#appendix-coulomb-mc), shows one simulated run, and provides the [probe-size model](#barth-kruit).

:::

## Derivations

::::{exercise} How the interactions scale
:label: ex_w08_scaling

1. Derive @eq_space_charge_lens from Gauss's law for a long beam of uniform current density, and show that the magnetic attraction between the moving electrons reduces it by the factor $1 - v^2/c^2$.
2. The edge of a uniform beam obeys $r_b'' = K/r_b$, with $K = k r_b^2$ from @eq_space_charge_lens. Show that $K$ depends on $I$ and $V$ only through the perveance, and find over what distance a parallel 1 nA beam at 1 kV, of radius 50 µm, widens by 10%.
3. In a segment with a crossover, $r_b \approx \alpha|z - S_c L|$. Add up the slices to get the dependence on $S_c$, $L$, and $\alpha$ of @eq_td_holtsmark and @eq_td_pencil. Which part of the segment contributes most?
::::

## Coding

::::{exercise} Simulating a beam segment
:label: ex_w08_simulation

Use `simulate_segment` and `refocus` from `em_ray_tracer.coulomb`, with the segment of @fig_w08_mc_run (5 kV, 50 mm, 10 mrad, crossover in the middle) unless stated otherwise.

1. Reproduce the 50 nA point of @fig_w08_regimes with five seeds, and estimate the statistical uncertainty of the FW50.
2. At 200 nA, move the crossover to $S_c$ = 0, 0.25, and 0.5, and compare the ratios of the displacements with @eq_td_holtsmark.
3. At 50 nA, change the beam energy from 2 to 20 keV, and fit a power law to the trajectory displacement. Which regime does the exponent point to?
::::

::::{exercise} Interactions in a low-voltage SEM
:label: ex_w08_sem

Take the 1 keV SEM of @fig_w08_probe.

1. Implement $d_{ee}$ for the two segments with @eq_td_combined, add it to the probe size with @eq_probe_ee, and reproduce @fig_w08_probe.
2. Replace the estimate for the first segment by the simulation at 3 nA and 10 nA, with the best angles of part 1, the source angle of @eq_source_angle, and a crossover with the radius of the virtual source. How much does the probe size change?
3. From the simulation at 10 nA, find the energy spread added in the first segment, and add it in quadrature to the 0.5 eV of the source. Does the Boersch effect matter for this column?
::::

::::{exercise} A faster SEM
:label: ex_w08_design

You want 10 nA in the smallest possible probe at a landing energy of 1 keV, with the source and objective of @fig_w08_probe. Use the estimates for $d_{ee}$.

1. Find the lowest column potential at which the probe at 10 nA is no more than 10% larger than without interactions.
2. Instead, split the current over $N$ beams at 1 kV that do not interact with each other. How many beams do you need for the same 10%, and how large is each probe?
3. What does each of the two options cost the designer?
::::
