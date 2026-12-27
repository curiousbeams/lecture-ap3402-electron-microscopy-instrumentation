---
title: Coulomb Interactions in a Beam
short_title: Coulomb Interactions
label: w08-coulomb-interactions
numbering:
  enumerator: W08.%s
---

Unlike photons, which pass through each other, the electrons in a beam repel one another.
So far we have traced each electron as if it were alone in the column, and in [W07](#id-curves) we found that the current in a probe of a given size is limited by the brightness of the source.
This page sorts the forces between the electrons into two effects, works out how they scale, and simulates them, and the [next page](#w08-coulomb-in-the-probe) adds them to the [probe size](#w07-probe-size).

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Distinguish space charge from stochastic Coulomb interactions by their effect on the beam.
2. Explain how the trajectory displacement scales with the current, the beam energy, and the size of the beam in the Holtsmark and pencil-beam regimes.
3. Estimate the trajectory displacement of a field-free beam segment with the analytic formulas.
4. Compare the analytic estimates with a Monte Carlo simulation of the same segment.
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

The force on an electron from all the others can be split into two parts.

**Space charge** is the average force, the one we would get if the charge of the other electrons were smeared out into a smooth cloud.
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
A uniform beam is only defocused, which refocusing corrects, although the focus then depends on the current, while a non-uniform beam also gets aberrations.
At high beam energies, the magnetic attraction between the moving electrons cancels a fraction $v^2/c^2$ of their electric repulsion.

**Stochastic interactions** are what is left, the force from the nearest neighbors, which depends on where they happen to be.
It is different for every electron, so no lens can correct it, and it has two effects.
- The transverse part, the **trajectory displacement**, deflects electrons sideways by a different amount for each, so that traced back they seem to come from a larger source, and the effective brightness drops.
- The longitudinal part, the **Boersch effect**, named after the first measurements of the energy spread from thermionic guns [@Boersch_1954], speeds some electrons up and slows others down, which widens the energy distribution.

> Space charge acts as a lens that refocusing corrects, while stochastic interactions add a blur that no lens can remove.

(slice-scaling)=
## Scaling of the Deflection

To estimate the deflection, take a short slice of the beam, of length $\Delta z$, which an electron crosses in a time $\Delta z/v$.
A neighbor at distance $d$, offset by $d_r$ from the electron in the transverse direction, pushes it sideways with a force of order $(e^2/4\pi\varepsilon_0)\,d_r/d^3$.
Its transverse velocity changes by that force times the time, and dividing by $v$ gives the change in slope,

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
Kruit and Jansen [@Kruit_2008] give the result, with the prefactors from Jansen's theory of the interactions [@Jansen_1988], as the FW50 displacement in the crossover plane:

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
When in doubt, use the smaller of the two, or combine them as

:::{math}
:label: eq_td_combined
d_{ee} = \left(d_H^{-6/7} + d_P^{-6/7}\right)^{-7/6},
:::

which follows the smaller one.

(coulomb-simulation)=
## Simulating the Interactions

The estimates above rest on several approximations: weak collisions, uniform beams, and slices that add up independently.
They can be checked with a simulation that computes the forces between all the electrons.
`em-ray-tracer` cannot do this, because it traces each electron through the fields on its own, stepping along $z$, while interactions need all the electrons at the same moment.
The course module [`coulomb_mc`](#appendix-coulomb-mc) is a short [Monte Carlo](wiki:Monte_Carlo_method) simulation of one field-free segment.
- Electrons enter at random times, at the rate $I/e$. Each one is aimed at a random point of the crossover, with a slope that fills the cone of half-angle $\alpha$ uniformly.
- All electrons inside the segment push each other by Coulomb's law, and we step all of them forward in time together.
- When they have left, each electron is traced back along its final direction to the crossover plane, and compared with where it was aimed.

The number of electrons in the segment at any moment is $IL/(ev)$, a few thousand at most for the cases below, so one run takes seconds.

@fig_w08_mc_run shows one run, for a 5 kV beam with a half-angle of 10 mrad, carrying 100 nA through a 50 mm segment with the crossover in the middle.
On the left, the displacement of each electron grows linearly with its slope, on top of a random scatter.
The linear part is the space-charge lens, which moves the crossover by 1.6 µm along the axis and which refocusing removes, and the scatter is the trajectory displacement.
On the right, its distribution after refocusing has a narrow core and a long tail, with an FW50 of 18 nm but an RMS diameter of 132 nm, set by the few electrons that passed very close to a neighbor.
As with the aberrated probes of [W07](#fw50), the FW50 is the measure that describes where most of the current goes.

:::{figure} #fig-w08-mc-run
:label: fig_w08_mc_run
One simulated run of a 100 nA, 5 kV beam with a 10 mrad half-angle, through a 50 mm segment with the crossover in the middle.
Left: displacement in the crossover plane against the initial slope, with the fitted space-charge lens.
Right: distances from the center after refocusing, with half the FW50 and the RMS radius.
:::

@fig_w08_regimes repeats the simulation over two decades of current.
At low current, the beam is a pencil beam, and the simulated displacement rises steeply, as @eq_td_pencil predicts, and stays within a factor of three of it.
At high current, it bends toward the Holtsmark estimate, @eq_td_holtsmark, and at 300 nA it is 0.6 times that estimate.
In between, the simulation lies below both, and @eq_td_combined overestimates it by about a factor of two.
The estimates therefore give the trends and the order of magnitude, but not the numbers.
The energy spread, on the right, grows as $I^{1.3}$ over this range.

:::{figure} #fig-w08-regimes
:label: fig_w08_regimes
Trajectory displacement (left) and energy spread (right) of the segment of @fig_w08_mc_run against the current.
The dots are simulations, the lines on the left the estimates of @eq_td_holtsmark, @eq_td_pencil, and @eq_td_combined.
:::

> The estimates show that a higher beam energy, a shorter segment, and a wider beam all reduce the interactions, and a simulation gives the numbers.

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w08-coulomb-interactions.ipynb).
:::
