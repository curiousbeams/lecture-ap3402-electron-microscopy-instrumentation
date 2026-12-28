---
title: Coulomb Interactions in a Beam
short_title: Coulomb Interactions
label: w08-coulomb-interactions
numbering:
  enumerator: W08.%s
---

Unlike photons, electrons are charged particles and repel one another.
So far we have traced each electron as if it were alone in the column, and in [W07](#id-curves) we found that the current in a probe of a given size is limited by the brightness of the source.
This page sorts the forces between the electrons into two effects, works out how they scale, and simulates them, while the [next page](#w08-coulomb-in-the-probe) adds them to the [probe size](#w07-probe-size).

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Distinguish space charge from stochastic Coulomb interactions.
2. Explain how the trajectory displacement scales with the current, the beam energy, and the size of the beam in the Holtsmark and pencil-beam regimes.
3. Estimate the trajectory displacement of a field-free segment with analytic formulas.
4. Compare the analytic estimates with a numerical Monte Carlo simulation.
:::

(electron-spacing)=
## Electron Spacing in a Beam

In a beam of current $I$, $I/e$ electrons pass every second, so at speed $v$ they are on average $ev/I$ apart along the axis, as @table_electron_spacing lists.

:::{table}
:label: table_electron_spacing
:align: center

| Beam energy | 10 pA | 1 nA | 100 nA |
|---|---|---|---|
| 1 keV | 0.30 m | 3.0 mm | 30 µm |
| 30 keV | 1.65 m | 16.5 mm | 0.17 mm |
| 200 keV | 4.25 m | 42.5 mm | 0.43 mm |

Average distance between successive electrons along the axis, $ev/I$, at three beam energies and currents.
:::

At the currents used for high-resolution imaging, there is rarely more than one electron in the column at a time, and a 10 pA beam in a 200 kV TEM has one electron every 4 m.
At nanoamperes, and at low beam energies, the electrons are close enough to deflect each other.
They are closest where the beam is narrowest, in the crossovers and near the source.

(two-effects)=
## Space Charge and Stochastic Interactions

The force on an electron from all other electrons can be split into two parts.

**Space charge** is the average force we would get if the charge of the other electrons were smeared out into a smooth cloud.
Inside a long beam of uniform current density and radius $r_b$, Gauss's law gives a radial field that grows linearly with $r$, so the beam acts on itself as a diverging lens.
Per unit length, its strength is

:::{math}
:label: eq_space_charge_lens
k = \frac{eI}{2\pi\varepsilon_0 m v^3 r_b^2} = \frac{1}{4\sqrt{2}\,\pi\varepsilon_0}\sqrt{\frac{m}{e}}\;\frac{I}{V^{3/2}}\;\frac{1}{r_b^2},
:::

so that a stretch of length $L$ of parallel beam has a focal length $1/(kL)$.

The combination $I/V^{3/2}$ is called the **perveance**.
For a 1 nA beam at 1 kV with a radius of 50 µm, 20 cm of beam has a focal length of 26 m.
For a 10 mA electron-beam welding gun at 60 kV with a radius of 0.5 mm, it is 12 cm.
At high beam energies, the magnetic attraction between the moving electrons cancels a fraction $v^2/c^2$ of their electric repulsion.

**Stochastic interactions** are the forces from the nearest neighbors, which depend on where those neighbors are.
They differ for each electron, so no lens can correct them, and they have two effects.
- The transverse part, the **trajectory displacement**, deflects electrons sideways by a different amount, so that traced back they seem to come from a larger source, and the effective brightness drops.
- The longitudinal part, the **Boersch effect**, named after the first measurements of the energy spread from thermionic guns [@Boersch_1954], speeds some electrons up and slows others down, which widens the energy distribution.

> Space charge acts as a lens that refocusing can correct, while stochastic interactions add a blur that no lens can remove.

(slice-scaling)=
## Scaling of the Deflection

To estimate the deflection, we take a short slice of the beam, of length $\Delta z$, which an electron crosses in a time $\Delta z/v$.
A neighbor at distance $d$, offset by $d_r$ from the electron in the transverse direction, pushes it sideways with a force of order $(e^2/4\pi\varepsilon_0)\,d_r/d^3$.
Its transverse velocity changes by that force times the time, and dividing by $v$ gives

:::{math}
:label: eq_slice_deflection
\Delta\alpha \sim \frac{e^2}{4\pi\varepsilon_0 m v^2}\,\frac{d_r}{d^3}\,\Delta z.
:::

What we use for $d$ and $d_r$ depends on the shape of the beam.

- **A wide beam**, much wider than the distance between the electrons, is a three-dimensional cloud with density $n = I/(e\pi r_b^2 v)$. Then $d \sim d_r \sim n^{-1/3}$, and $\Delta\alpha \propto I^{2/3}\, V^{-4/3}\, r_b^{-4/3}\, \Delta z$. This is the **Holtsmark regime**, named after Holtsmark, who worked out the distribution of the electric field among randomly placed charges.
- **A narrow beam**, much narrower than the distance between the electrons, is a string of electrons in single file. Then $d \sim ev/I$ but $d_r \sim r_b$, and $\Delta\alpha \propto I^3\, V^{-5/2}\, r_b\, \Delta z$. This is the **pencil-beam regime**.

A higher beam energy helps in both regimes, and making a wide beam wider helps too, while in a narrow beam the current matters most, since doubling it makes the deflection eight times larger.

(segment-estimates)=
## A Segment with a Crossover

Adding up the slices of a whole column is called the slice method [@Jiang_1996].
Each slice deflects the electrons, and how much that moves them in the next image of the source depends on how far that image is.
For a simple case, a field-free segment of length $L$ with a beam of half-angle $\alpha$ focused into a narrow crossover at a distance $S_c L$ from its entrance, the sum can be done by hand.
@Kruit_2008 give the result, with the prefactors from Jansen's theory of the interactions [@Jansen_1988], as the FW50 displacement in the crossover plane:

:::{math}
:label: eq_td_holtsmark
d_H = 0.172\,\frac{m^{1/3}}{\varepsilon_0}\left[S_c^{2/3} + (1-S_c)^{2/3}\right]\frac{I^{2/3} L^{2/3}}{V^{4/3}\alpha^{4/3}}
:::

in the Holtsmark regime, and

:::{math}
:label: eq_td_pencil
d_P = 0.145\,\frac{m^{3/2}}{e^{7/2}\varepsilon_0}\left[S_c^3 + (1-S_c)^3\right]\frac{I^3\alpha L^3}{V^{5/2}}
:::

in the pencil-beam regime.
$S_c = 0$ puts the crossover at the entrance of the segment and $S_c = 1$ at its exit, and in both regimes the displacement grows steeply with the length of the segment.

Using the formula for the wrong regime puts the neighbors too close to the electron and overestimates the deflection.
When in doubt, we use the smaller of the two, or combine them as

:::{math}
:label: eq_td_combined
d_{ee} = \left(d_H^{-6/7} + d_P^{-6/7}\right)^{-7/6},
:::

which follows the smaller one.

@fig_w08_estimates shows the estimates for a 5 kV beam with a half-angle of 10 mrad, in a 50 mm segment with the crossover in the middle.
Below about 20 nA the pencil-beam estimate is the smaller one, and the displacement rises as $I^3$, while above it the Holtsmark estimate is smaller, and the displacement grows only as $I^{2/3}$.
At 100 nA, raising the beam energy from 5 to 20 kV makes the displacement seven times smaller, and lowering it to 1 kV makes it nine times larger.
The current at which the two regimes meet rises with the beam energy, from 9 nA at 1 kV to 41 nA at 20 kV.

:::{figure} #fig-w08-estimates
:label: fig_w08_estimates
Trajectory displacement of a 50 mm segment with the crossover in the middle and a half-angle of 10 mrad, from @eq_td_holtsmark to @eq_td_combined, against the current.
Left: the two estimates and their combination at 5 kV, with the current at which they are equal (dotted).
Right: the combined estimate at three beam energies.
:::

(coulomb-simulation)=
## Simulating the Interactions

The estimates above rest on several approximations: weak collisions, uniform beams, and slices that add up independently.
They can be checked numerically against a simulation that computes the forces between all the electrons.
The ray tracer of `em-ray-tracer` cannot do this, because it traces each electron through the fields on its own, stepping along $z$, while interactions need all the electrons at the same moment.
Its `coulomb` module instead runs a short [Monte Carlo](wiki:Monte_Carlo_method) simulation of one field-free segment, stepping in time.
- Electrons enter at random times, at the rate $I/e$. Each one is aimed at a random point of the crossover, with a slope that fills the cone of half-angle $\alpha$ uniformly.
- All electrons inside the segment push each other by Coulomb's law, and we step all of them forward in time simultaneously.
- When they have left the segment, each electron is traced back along its final direction to the crossover plane, and compared with where it was aimed.

The number of electrons in the segment at any moment is $IL/(ev)$, a few thousand at most for the cases below, so one run takes seconds.
[Appendix E](#appendix-coulomb-mc) lists a NumPy version of the same simulation, which is shorter to read, together with the analytic estimates above, and in the notebook the two versions agree to within their statistical scatter.

@fig_w08_mc_run shows one run, for a 5 kV beam with a half-angle of 10 mrad, carrying 100 nA through a 50 mm segment with the crossover in the middle.
On the left, the displacement of each electron grows linearly with its slope, on top of a random scatter.
The linear part is the space-charge lens, which moves the crossover by 1.6 µm along the axis and which refocusing removes, and the scatter is the trajectory displacement.
On the right, its distribution after refocusing has a narrow core and a long tail, with an FW50 of 18 nm but an RMS diameter of 82 nm, set by the few electrons that passed very close to a neighbor.

:::{figure} #fig-w08-mc-run
:label: fig_w08_mc_run
One simulated run of a 100 nA, 5 kV beam with a 10 mrad half-angle, through a 50 mm segment with the crossover in the middle.
Left: displacement in the crossover plane against the initial slope, with the fitted space-charge lens.
Right: distances from the center after refocusing, with half the FW50 and the RMS radius.
:::

@fig_w08_waist shows the electrons near the crossover, in a run with a crossover of radius 10 nm instead of 0.5 µm, which leaves the trajectory displacement unchanged, at 17 nm, but makes the crossover small enough to show what happens to it.
Without interactions, the bundle is narrowest in the crossover plane, with an FW50 of 14 nm.
With them, the space-charge lens moves the narrowest plane about 1.5 µm downstream, and there the bundle is 23 nm wide, because the trajectory displacement has blurred the crossover.

:::{figure} #fig-w08-waist
:label: fig_w08_waist
Electrons of the segment of @fig_w08_mc_run near the crossover plane $z_c$, for a crossover of radius 10 nm.
Left: 50 electrons that travel close to the $x$–$z$ plane, without (gray) and with (blue) interactions.
Right: FW50 diameter of the bundle against the distance from the crossover plane.
:::

@fig_w08_regimes repeats the simulation over two decades of current.
At low current, the beam is a pencil beam, and the simulated displacement rises steeply, as @eq_td_pencil predicts, and stays within a factor of two of it.
At high current, it bends toward the Holtsmark estimate, @eq_td_holtsmark, and at 300 nA it is 0.6 times that estimate.
In between, the simulation lies below both, and @eq_td_combined overestimates it by about a factor of two.
The energy spread, on the right, grows as $I^{1.4}$ over this range.

:::{figure} #fig-w08-regimes
:label: fig_w08_regimes
Trajectory displacement (left) and energy spread (right) of the segment of @fig_w08_mc_run against the current.
The dots are simulations, the lines on the left the estimates of @eq_td_holtsmark, @eq_td_pencil, and @eq_td_combined.
:::

> The trajectory displacement falls steeply with the beam energy and grows with the current and with the length of the segment, and the analytic estimates agree with a simulation to within about a factor of two.

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w08-coulomb-interactions.ipynb).
:::
