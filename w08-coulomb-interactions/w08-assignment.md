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
It imports the [Coulomb Monte Carlo](#appendix-coulomb-mc), shows one simulated run, and provides the [probe-size model](#barth-kruit).

:::

## Derivations

::::{exercise} How the interactions scale
:label: ex_w08_scaling

1. Show that the electrons in a beam of current $I$ and speed $v$ are on average $ev/I$ apart along the axis. Below which current is there on average less than one electron at a time in a 1 m long TEM column at 200 kV? In a 0.3 m long SEM column at 1 kV?
2. Starting from @eq_slice_deflection, derive how the deflection in a slice depends on $I$, $V$ and $r_b$ in the Holtsmark regime and in the pencil-beam regime.
3. In a segment with a crossover, the beam radius is $r_b \approx \alpha|z - S_c L|$, and a deflection at $z$ moves the electron in the crossover plane by $|z - S_c L|$ times the deflection. Add up the slices along the segment and show that you get the dependence on $S_c$, $L$ and $\alpha$ of @eq_td_holtsmark and of @eq_td_pencil. In each regime, which part of the segment contributes most?
4. The trajectory displacement adds to the size of the crossover. Show that for $S_c = 1/2$, in the Holtsmark regime, the brightness drops by a fraction $\Delta B_r/B_r \propto B_r I^{1/3} L^{4/3} V^{-5/3}\alpha^{-2/3}$, as long as the drop is small. Which sources are most at risk, and what does this mean for the design of an SEM column?
::::

## Coding

::::{exercise} Simulating a beam segment
:label: ex_w08_simulation

Use `simulate_segment` and `refocus` from the course module, with the segment of @fig_w08_mc_run (5 kV, 50 mm, 10 mrad, crossover in the middle) unless stated otherwise.

1. Reproduce the 50 nA point of @fig_w08_regimes. Repeat it with five different seeds and estimate the statistical uncertainty of the FW50. Check that doubling the number of time steps does not change the result.
2. At 200 nA, move the crossover to $S_c$ = 0, 0.25 and 0.5. Compare the ratios of the displacements with those predicted by @eq_td_holtsmark.
3. Keep the crossover in the middle and change the length of the segment to 25, 50 and 100 mm, at 100 nA. How do the trajectory displacement and the energy spread depend on $L$? What does this tell you about where in the segment the energy spread is generated?
4. At 50 nA, change the beam energy to 2, 5, 10 and 20 keV. Fit a power law to the trajectory displacement against the beam energy. Which regime does the exponent point to? Is that consistent with @fig_w08_regimes?
::::

::::{exercise} Interactions in a low-voltage SEM
:label: ex_w08_sem

Take the 1 keV SEM of @fig_w08_probe.

1. Implement $d_{ee}$ for the two segments with the estimate of @eq_td_combined, add it to the probe size with @eq_probe_ee, and reproduce @fig_w08_probe.
2. With the column at 1 kV, replace the estimate for the first segment by the simulation, at 3 nA and at 10 nA, using the best angles from part 1 and the source angle of @eq_source_angle. Give the simulated electrons a crossover with the radius of the virtual source. How much does the probe size change?
3. So far, the aperture that selects the probe current sat right after the source. Now put it 50 mm below the source, so that the first 50 mm carry ten times the probe current. Simulate the first 50 mm with the crossover at the entrance, and the remaining 200 mm as a separate segment whose crossover (the source) lies 50 mm before its entrance (`crossover=-0.25`). Both displacements are then in the source plane. Compare the probe size at 3 nA with part 2. How important is the position of that aperture?
4. From the simulation of part 2 at 10 nA, find the energy spread added in the first segment. Add it in quadrature to the 0.5 eV of the source and recompute the probe size. Does the Boersch effect matter for this column?
::::

::::{exercise} A faster SEM
:label: ex_w08_design

You want 10 nA in the smallest possible probe at a landing energy of 1 keV, with the source and objective of @fig_w08_probe. Use the estimates for $d_{ee}$.

1. Find the lowest column potential at which the probe at 10 nA is no more than 10% larger than without interactions.
2. With the column at 1 kV instead, find the longest first segment that meets the same 10% criterion. Is that a practical column?
3. Instead, split the current over $N$ beams of $10\,\mathrm{nA}/N$ each, with the column at 1 kV, and assume that the beams do not interact with each other. How many beams do you need for each probe to be within 10% of its size without interactions? How large is each probe?
4. Compare the three options of parts 1 to 3. What does each one cost the designer, and which would you choose for imaging a large area at 1 keV?
::::
