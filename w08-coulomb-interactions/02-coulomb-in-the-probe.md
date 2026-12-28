---
title: Coulomb Interactions and the Probe
short_title: Interactions and the Probe
label: w08-coulomb-in-the-probe
numbering:
  enumerator: W08.%s
  equation:
    start: 6
  figure:
    start: 3
---

On the [previous page](#w08-coulomb-interactions) we found how much a stream of electrons blurs itself in one segment of a column.
Here we add that blur to the [probe-size model](#barth-kruit), find the current at which it matters, and list the rules that designers follow to keep it small.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the size of a probe including the trajectory displacement in the column.
2. Determine the current above which Coulomb interactions limit the probe of a low-voltage SEM.
3. Explain the design rules that reduce Coulomb interactions in columns that carry a high current.
:::

(probe-ee)=
## Adding the Interactions to the Probe Size

The trajectory displacement of a segment is a blur of its crossover.
The rest of the column images that crossover onto the target, so its contribution to the probe is the displacement times the magnification from the crossover to the target.
Contributions from different segments come from different, independent encounters, and we add them in quadrature into one diameter $d_{ee}$.
That diameter is then added in quadrature to the probe size of @eq_barth_kruit:

:::{math}
:label: eq_probe_ee
d_p = \left[\left(\left(d_A^4 + d_S^4\right)^{1.3/4} + d_I^{1.3}\right)^{2/1.3} + d_C^2 + d_{ee}^2\right]^{1/2}.
:::

The Boersch effect enters through $\Delta E$ in the chromatic term $d_C$.
Part of it is already included in the energy spread quoted for a source, because close to the tip the electrons are slow and crowded, and in Schottky sources the Boersch effect can be the largest contribution to the energy spread [@Bronsgeest_2007].
Any crossover further down the column adds to it.

(low-voltage-sem)=
## A Low-Voltage SEM

Let's take the 1 keV SEM of [W07](#id-curves): a Schottky source with $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, a virtual source of $d_v$ = 30 nm, and $\Delta E$ = 0.5 eV, and an objective with $C_s = C_c$ = 5 mm.
We model the column as two field-free segments.

- **From the source to the objective**, 250 mm at the column potential $V_c$. Its crossover is the source itself, at the entrance ($S_c = 0$), and its displacement is magnified onto the probe with the source, by $M = d_I/d_v$.
- **From the objective to the probe**, 5 mm at the landing energy. Its crossover is the probe, at the exit ($S_c = 1$).

We assume that an aperture right after the source passes only the probe current, so both segments carry the same current.
The half-angle of the beam in the first segment follows from the conservation of brightness, @eq_probe_current, applied at the source:

:::{math}
:label: eq_source_angle
\alpha_1 = \frac{2}{\pi d_v}\sqrt{\frac{I}{B_r\hat\Phi_c}}.
:::

It depends on the current but not on the angle at the probe, so at a given current the displacement in the first segment is fixed and makes the source look larger.

@fig_w08_probe shows the current against the probe size at the best angle, with $d_{ee}$ from the estimates of @eq_td_combined.
Up to about 1 nA, the interactions make no difference.
At 10 nA with the whole column at 1 kV, the first segment has blurred the source from 30 nm to an effective size of about 270 nm, and the probe grows from 25 nm to 80 nm.
The best angle grows too, from 12 to 30 mrad, because a larger angle means a smaller magnification of the blurred source, at the cost of more aberration.
With the column at 10 kV and the beam decelerated to 1 keV only in the objective, the probe at 10 nA is 27 nm.

:::{figure} #fig-w08-probe
:label: fig_w08_probe
Current against probe size at the best half-angle for a 1 keV SEM with a Schottky source, without interactions, and with the trajectory displacement of a column at 1 kV and at 10 kV.
:::

The second segment contributes almost nothing at these currents, because it is short and the probe is a pencil beam.
For this column, the interactions that matter happen in the long stretch between the source and the objective.

(coulomb-design-rules)=
## Design Rules

The scaling of @eq_td_holtsmark and @eq_td_pencil, and examples like the one above, give a few rules for columns that must carry a lot of current.

- **Keep the beam energy high**, and decelerate only in or just before the final lens. Both estimates fall steeply with the beam energy.
- **Keep the column short**, and especially the parts that carry a lot of current.
- **Remove unwanted current early.** The gun emits far more than the probe needs, and an aperture close to the source removes the rest before it travels down the column.
- **Avoid unnecessary crossovers**, and keep the beam angle large where there is one. In the Holtsmark regime, the displacement falls as $\alpha^{-4/3}$.

These rules conflict with others, since a shorter column leaves less room for detectors and deflectors, and a larger angle means larger aberrations.

(multi-beam)=
## Multi-Beam Instruments

An SEM that must image a large area quickly needs current, and both the brightness of the source and the Coulomb interactions limit how much current one beam can carry into a small probe.
A way around both limits is to use many beams, since a Schottky source emits into a much wider cone than a single probe uses.
The multi-beam SEM developed in Delft cuts that cone into a 14 by 14 array of beamlets and focuses all 196 of them onto the sample side by side [@Mohammadi-Gheidari_2010; @Mohammadi-Gheidari_2011].
Each beam carries only a small current, so its own interactions are small, and since they grow as $I^{2/3}$ in the Holtsmark regime and as $I^3$ in the pencil-beam regime, splitting the current over $N$ beams reduces them per beam by at least $N^{2/3}$.
The total current, and so the imaging speed, grows with the number of beams.
Where the beams share a crossover, though, electrons from different beams meet, and the interactions there have to be checked.

> Coulomb interactions grow with the current, the length of the column, and the inverse of the beam energy, so a column for large currents is designed with a high beam energy, a short length, and a wide beam, or with the current split over many beams.

:::{tip} Notebook
The figure on this page is made in [](../notebooks/w08-coulomb-in-the-probe.ipynb).
:::
