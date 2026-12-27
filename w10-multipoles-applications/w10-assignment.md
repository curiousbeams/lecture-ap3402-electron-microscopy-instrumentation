---
title: W10 Assignment
label: w10-assignment
numbering:
  enumerator: W10.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w10-assignment-starter.ipynb).
It provides the objective with an out-of-round defect of @fig_w10_stigmator, a hexapole field, the thin-lens corrector column of @fig_w10_hexapole, and an aberration fit at the probe.

:::

## Derivations

::::{exercise} Deflectors
:label: ex_w10_deflection

1. Derive both deflection angles of @eq_deflection_angle, the electrostatic one from @eq_thin_multipole and the magnetic one from the Lorentz force.
2. Derive @eq_double_deflection. Which kicks shift the beam at the pivot plane without tilting it?
3. Show that, at low beam energies, the deflection changes by $-\delta\alpha$ for an electrostatic deflector and by $-\delta\alpha/2$ for a magnetic one, for a relative energy deviation $\delta$. A Wien filter combines an electric deflection $\alpha_E$ with an opposite magnetic one in the same place. How large is its deflection for an electron with energy deviation $\delta$?
4. An SEM at 5 keV scans a field 100 µm wide with an objective of focal length 10 mm and the sample in its back focal plane. What range of tilts is needed? How far from the axis does the beam pass the objective if a single deflector 100 mm above it does the scanning?
::::

::::{exercise} Scherzer's theorem and the thick hexapole
:label: ex_w10_hexapole_theory

1. For each of the correctors and ideas on the [corrector page](#w10-aberration-correctors) and in [W05](#scherzer-theorem) (quadrupole–octupole, hexapole, electron mirror, time-dependent fields, a charged foil on the axis), name the assumption of Scherzer's theorem that it breaks.
2. Derive @eq_thick_hexapole by solving $w'' = -(K/L)\bar w^2$ for a ray that enters parallel to the axis, to second order in $K$.
3. Show that the three-fold terms of two identical hexapoles cancel, and their round terms add, when the first is imaged onto the second with magnification $-1$. Leave out the terms in which the displacement of the ray inside the first hexapole acts in the second.
4. A 200 kV STEM objective has $C_s$ = 1.2 mm and focal length 2 mm. Assuming the corrector's transfer optics make $h$ equal to the focal length, what integrated strength $K^*$ do 40 mm hexapoles need? What is the three-fold astigmatism of one of them at that strength, which the other has to cancel?
::::

## Coding

::::{exercise} Stigmating an objective
:label: ex_w10_stigmator

1. Reproduce @fig_w10_stigmator with the starter notebook.
2. Replace the stigmator by two thin quadrupoles at the same height, with orientations fixed at 0° and 45° and only their powers learnable, as in a real eight-pole stigmator. Stigmate for defects turned by 0°, 30°, 60°, and 90°, and plot the two powers against the defect's orientation. Explain the curves.
3. Put the stigmator at $-30a$, $-20a$, and $-5a$, and compare the power it needs. Relate the powers to the heights of the rays at the stigmator.
4. After stigmation, the image moves. Use the thin-lens result for a [quadrupole doublet](#quadrupole-doublet) to estimate the shift, and compare with the change in the fitted $C_{10}$.
::::

::::{exercise} A hexapole corrector
:label: ex_w10_corrector

1. Trace a parallel beam, filled out to 20 µm, through a single 40 mm hexapole with $K = 5\times10^5~\mathrm{m^{-2}}$ and plot it at the exit of the hexapole and 100 mm further on. Show that the beam becomes a three-pointed star, and compare it with a thin hexapole of the same $K$.
2. Repeat the traced points of @fig_w10_hexapole for hexapoles 20 mm and 40 mm long. Show that the spherical aberration of the pair scales as $K^2 L$, while the three-fold astigmatism of one hexapole does not depend on $L$.
3. With the Glaser objective of the starter notebook, find $K^*$ from @eq_hexapole_k_star and check by tracing that the corrected column has no third-order spherical aberration. For an aperture angle of 1, 3, and 10 mrad at the probe, compare the geometric FW50 of the probe at its best focus with and without the corrector. Where does the fifth-order aberration start to dominate?
4. Make the transfer doublet slightly imperfect by changing the focal length of its second lens by 1%. What appears at the probe, and how large is it? What would you add to the column to correct it?
::::
