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

1. Derive the magnetic deflection angle of @eq_deflection_angle and the kicks of @eq_double_deflection. Which kicks shift the beam by $s$ at $z_p$ without tilting it?
2. Show that at low beam energies, a relative energy deviation $\delta$ changes the deflection by $-\delta\alpha$ in an electrostatic deflector and by $-\delta\alpha/2$ in a magnetic one. How large is the deflection of such an electron in a Wien filter?
3. An SEM at 5 keV scans a field 100 µm wide with an objective of focal length 10 mm, with the sample in its back focal plane. Which tilts are needed, and how far from the axis does the beam pass the objective if a single deflector 100 mm above it scans?
::::

::::{exercise} Scherzer's theorem and the thick hexapole
:label: ex_w10_hexapole_theory

1. For each of the quadrupole–octupole corrector, the hexapole corrector, the electron mirror, time-dependent fields, and a charged foil on the axis, name the assumption of [Scherzer's theorem](#scherzer-theorem) that it breaks.
2. Continue the derivation of @eq_thick_hexapole to find the round term in the position of the ray at the exit. At which depth in the hexapole does the round kick appear to act?
3. Rose's design images the first hexapole onto the second with magnification $-1$. Show that a transfer with magnification $+1$, with the second hexapole at the opposite polarity, also cancels the three-fold terms. Do the round terms still add? Leave out the terms in which the displacement inside the first hexapole acts in the second.
::::

## Coding

::::{exercise} Stigmating an objective
:label: ex_w10_stigmator

1. Reproduce @fig_w10_stigmator with the starter notebook.
2. Replace the stigmator by two thin quadrupoles at 0° and 45°, with only their powers learnable, as in an eight-pole stigmator, and plot both powers against the orientation of the defect from 0° to 90°. Explain the curves.
3. Put the stigmator at $-20a$ and $-5a$, and relate the power it needs to the heights of the rays there. Why can it not correct anything at $-30a$?
::::

::::{exercise} A hexapole corrector
:label: ex_w10_corrector

1. In the column of @fig_w10_corrector_rays, reverse the polarity of H2, which is the same as turning it by 60°. Show with the cross-section of the beam just above the probe and with the fitted coefficients that the three-fold astigmatism now doubles, while $C_{30}$ does not change.
2. Repeat the traced points of @fig_w10_hexapole for hexapoles 20 mm and 40 mm long, and show that the spherical aberration of the pair scales as $K^2 L$.
3. Move the objective of @fig_w10_corrector_rays from 50 mm behind the center of H2 to 200 mm, and find $K^*$ again. How do $C_{50}$ and $A_5$ of the corrected column change, and up to which aperture angle does the RMS radius of a ring of rays at $\alpha$, as in @fig_w10_corrector_probe, stay below $0.61\lambda/\alpha$? Real correctors image the center of H2 onto the objective with a second doublet. Why?
::::
