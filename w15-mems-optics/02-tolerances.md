---
title: Tolerances of MEMS Components
short_title: Tolerances
label: w15-tolerances
numbering:
  enumerator: W15.%s
  equation:
    start: 4
  figure:
    start: 3
---

The [previous page](#w15-scaling) found that a small electrostatic lens has small aberrations, but it also has small parts, and its optics depends on how precisely they are made and placed relative to their size.
In MEMS fabrication, the shape of each electrode is defined by lithography, much more precisely than the micrometer scale of the lens, and its thickness is that of the wafer, which comes in a few standard values, such as 300 µm and 525 µm.
Assembly is less precise, because the wafers are made separately and stacked, so each electrode is only as well aligned to the next as the stacking allows.
{cite:t}`10.48550/arXiv.2606.09423` made it a design requirement that their monochromator could be assembled by passive alignment, with mating features rather than adjustment {cite:p}`10.1109/JMEMS.2003.820289`, accurate to 10 µm.
This page asks how large such errors may be for the lens of the previous page, and borrows their method for adding up tolerances.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the image shift and the axial coma caused by a sideways shift of one electrode in a lens stack.
2. Calculate the worst-case and the random tolerances of a design from its sensitivities.
3. Assess how the mechanical and voltage tolerances of an electrostatic lens scale with its size.
:::

(moving-one-electrode)=
## Moving One Electrode

In [W12](#parasitic-aberrations), `em-ray-tracer` shifted or tilted a whole lens, but in a stack each electrode can be off on its own, which moves only part of the field.
For a small sideways shift $\Delta x$ of one electrode, the change of the potential is, to first order, a dipole field, so near the axis

:::{math}
:label: eq_dipole_field
\varphi(x, y, z) \approx \varphi(z) - \frac{x^2 + y^2}{4}\,\varphi''(z) + \Delta x\; a_1(z)\, x,
:::

where $a_1(z)$ is the dipole strength per unit shift.
We compute it with an extension of the [boundary-element solver](#boundary-elements).
The moved electrode carries its own surface charge along, and a second set of charges, varying around the axis as $\cos\theta$, restores the voltages of all electrodes.
Moving every electrode at once shifts the whole lens, $\varphi(x - \Delta x, y, z)$, and then

:::{math}
:label: eq_whole_lens_shift
a_1(z) = \tfrac12\,\varphi''(z),
:::

a check that the solver passes exactly.
It also reproduces the exact first-order field of a sphere moved inside another to a few parts in $10^4$.
`em-ray-tracer` takes the round and dipole parts together as a `MultipoleFieldLens`, and fits its aberrations as in [W12](#least-squares-fit).

@fig_w15_shifts shows the dipole strengths for the lens of @fig_w15_lens, with each of its three electrodes moved by 1 µm.
The entrance and exit electrodes act near their own bores, and the middle one, which carries the voltage, acts over its whole width.

:::{figure} #fig-w15-shifts
:label: fig_w15_shifts
Dipole strength $a_1(z)$ on the axis of the lens of @fig_w15_lens, at 1 kV, when each of its electrodes is moved by 1 µm along $x$ (colors), and when the whole lens is moved, [](#eq_whole_lens_shift) (dashed).
The shaded bands are the electrodes.
:::

To see what each shift does, we image a distant source into the focal plane, with the cone at the best half-angle of the previous page, 6.8 mrad, and fit the axial basis of [W12](#parasitic-aberrations).
Per micrometer of shift, the image moves and axial coma appears, as @table_electrode_shifts lists.

:::{table}
:label: table_electrode_shifts
:align: center

| moved | image moves (µm per µm) | $C_{21}$ (µm per µm) | coma blur $\lvert C_{21}\rvert\alpha^2$ (nm per µm) |
|---|---|---|---|
| entrance electrode | −1.88 | −9.4 | 0.43 |
| middle electrode | +2.12 | −21.7 | 0.99 |
| exit electrode | −1.25 | −11.2 | 0.51 |
| all three | −1.01 | −42.3 | 1.94 |
| whole lens, `em-ray-tracer`'s `shift` | −1.01 | −42.3 | 1.94 |

Image displacement and axial coma per micrometer that each electrode, or the whole lens, moves sideways.
:::

The three electrodes add up to `em-ray-tracer`'s own shift of the whole lens to 0.05%.
The response is linear, and moving the middle electrode by 3 µm gives three times the coma.
All three electrodes give coma of the same sign, so moving the whole lens is the worst case for coma, while the image displacements partly cancel.
The image displacement can be corrected with a deflector, and the coma by tilting the beam onto the [coma-free axis](#coma-free-alignment), if the column has the deflectors to do it.

These numbers are ratios of lengths, so by [](#eq_scaled_ray) they are the same at every size, and moving an electrode of the 200 µm lens by 1 µm does what moving one of the 2 mm lens by 10 µm does, so small lenses need proportionally better alignment.

> A misaligned electrode adds a dipole field, whose image shift can be steered back, while the axial coma it adds is the same at every scale in units of the lens size.

(tolerance-budgets)=
## Tolerance Budgets

To find how large the shifts may be, we need a budget for the blur and a way to share it among several errors.
Following {cite:t}`10.48550/arXiv.2606.09423`, let each error $i$ of size $\epsilon_i$ add a blur $S_i\,\epsilon_i$, where $S_i$ is its sensitivity.
If all errors have the same size and add up in the worst way, the largest allowed size is the worst-case tolerance, and if they are independent and random, the root-mean-square size allowed is larger,

:::{math}
:label: eq_tolerance_budget
T_\mathrm{worst} = \frac{b}{\sum_i S_i}, \qquad T_\mathrm{random} = \frac{b}{\sqrt{\sum_i S_i^2}},
:::

with $b$ the blur we can afford.
Adriaans et al. call these the correlated and uncorrelated tolerances.
For our microcolumn, let's allow each kind of error to blur the probe by half its size.
At $R$ = 200 µm, the probe of the previous page is 5.0 nm at 6.8 mrad, so $b$ = 2.5 nm, and the coma blurs of @table_electrode_shifts give

- **for the 200 µm lens**, $T_\mathrm{worst}$ = 1.3 µm and $T_\mathrm{random}$ = 2.1 µm;
- **for the 2 mm lens at 1 kV**, with a 15.7 nm probe at 2.2 mrad, $T_\mathrm{worst}$ = 39 µm and $T_\mathrm{random}$ = 63 µm.

The tolerance grows as $R^{3/2}$, because the coma per micrometer is the same at both sizes, but the larger lens works at a smaller angle, $\alpha^2 \propto 1/R$, and with a larger probe, $b \propto \sqrt{R}$.
A 2 mm lens can be machined and aligned to tens of micrometers, but the MEMS lens needs its electrodes aligned to about a micrometer, unless the column can tilt the beam to correct the coma.

(voltage-tolerances)=
## Voltage Stability

The same budget applies to the power supplies, since a voltage error moves the focus and gives the probe a defocus disc of diameter $2\lvert\Delta z_F\rvert\alpha$.
For the 200 µm lens, the focus moves by −874 nm per volt on the middle electrode and by +1701 nm per volt of beam voltage.
With $b$ = 2.5 nm, [](#eq_tolerance_budget) gives 72 mV in the worst case and 97 mV for independent errors, about 0.01% of the beam voltage.

The 2 mm lens has almost the same voltage tolerances, 70 and 94 mV, because its focus moves ten times further per volt, but it works at a three times smaller angle with a three times larger probe.
In a column limited by chromatic aberration, a voltage error acts like an extra energy spread, and the tolerance follows from the energy spread of the beam, whatever the size of the lens.
By the voltage symmetry of the previous page, changing both voltages by the same fraction should not move the focus at all, and it moves by only 1.6 nm per volt, a thousand times less than for either voltage alone, through the relativistic correction.
Deriving the lens voltage from the beam voltage, with a divider, therefore makes the lens nearly immune to drifts of the high voltage.

> Small lenses need tighter mechanical tolerances, in proportion to their size and more, but not tighter voltage tolerances, which are set by the energy spread of the beam.

(designing-for-tolerance)=
## Designing for Tolerance

{cite:t}`10.48550/arXiv.2606.09423` did this analysis for their MEMS monochromator, a retarding einzel lens with three deflectors immersed in its fields.
They computed the sensitivity of the whole design to each of its voltages and to shifts and rotations of its electrodes, and combined them as in [](#eq_tolerance_budget).
Their voltage tolerances, 9 mV correlated and 21 mV uncorrelated, are close to the 19 meV energy resolution of the design, as the previous section leads us to expect.
Their mechanical tolerances are 53 µm and 73 µm, within reach of passive alignment.
They are dominated by a shift of the first biased lens electrode, with a tolerance of 75 µm on its own.
For comparison, they estimate that a monochromator built on a homogeneous deflector needs a rotation tolerance equivalent to about $2 \times 10^{-7}$ m.

Two choices make these tolerances lenient, and the first is to count only what cannot be corrected.
A misalignment that only moves the beam is undone by deflectors built into the design, so the tolerances are based on the first aberration that no voltage in the design can remove, the diagonal component of two-fold astigmatism.
The second is the use of short, wide, overlapping fringe fields rather than long homogeneous ones, which they credit for the lenient tolerances.
Their design also respects the other constraints of MEMS fabrication: electrode thicknesses fixed by the wafers, the deflectors on the thicker wafers to reduce their coma, and fields kept below breakdown.

> In a MEMS design, assembly limits the precision, and a design that corrects the errors it can and is insensitive to the rest relaxes micrometer tolerances to tens of micrometers.

:::{tip} Notebook
The figures and numbers on this page are made in [](../notebooks/w15-mems-optics.ipynb), and the dipole field of a moved electrode by `RingBEM.shift_dipole` in the [course solvers](#appendix-lens-solvers).
:::
