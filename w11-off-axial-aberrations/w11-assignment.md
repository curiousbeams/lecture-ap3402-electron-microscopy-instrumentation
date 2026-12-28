---
title: W11 Assignment
label: w11-assignment
numbering:
  enumerator: W11.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w11-assignment-starter.ipynb).
It provides the Glaser lens of @table_glaser_aberrations, an electrostatic Schiske lens, the bundle of rays for an off-axial fit, the fit itself, and the deviations of the five third-order aberrations.

:::

## Derivations

::::{exercise} The five patterns
:label: ex_w11_patterns

1. List every product of three factors from $\omega$, $\bar\omega$, $w$, and $\bar w$ that turns by $\phi$ when $\omega$ and $w$ both turn by $\phi$, and show that these are the six terms of @eq_seidel_deviation. Why does a round lens have no second-order aberrations?
2. Show that coma maps the cone $|\omega| = \rho$ from the object point $w$ onto a circle of radius $|c_\mathrm{coma}|\rho^2|w|$, centered $2c_\mathrm{coma}\rho^2 w$ from the Gaussian image point, and that the circles fill a comet with an opening angle of 60°.
3. Add a defocus term $\Delta\,\omega$ to field curvature and astigmatism, with real coefficients and an object point on the $x$ axis, and find the two values of $\Delta$ at which the spot is a line. Where between them is it round?
::::

::::{exercise} Moving the aperture
:label: ex_w11_stop_shift

An aperture selects, from each object point $w$, a bundle of rays centered on a chief ray with slope $\omega_c = -w/d$, aimed at the point a distance $d$ from the object on the axis.
The rays in the bundle have slopes $\omega = \omega_c + \omega_a$.

1. Substitute $\omega = \omega_a - w/d$ into @eq_seidel_deviation and collect the terms of first order in $w$ and second order in $\omega_a$, to find the coma of the bundles from $C_{30}$, $c_\mathrm{coma}$, and $d$.
2. For the Glaser lens of @table_glaser_aberrations, where must the aperture be for the bundles to have no isotropic coma? Can the anisotropic coma be removed in the same way?
3. Which aberrations are left for bundles through that point? Why does a thin lens with its aperture in the lens have no distortion?
::::

## Coding

::::{exercise} Fitting the Glaser lens
:label: ex_w11_fit

1. Reproduce @table_glaser_aberrations with the starter notebook, and refit with fields of 25, 100, and 200 µm and aperture angles of 0.5, 2, and 4 mrad, scaled together. What do you conclude about the fifth-order aberrations from the changes?
2. Trace cones of 1 mrad from object points 0, 50, and 100 µm from the axis, and find the plane where the RMS radius of each spot is smallest. Predict the shift of the best focus from the fitted coefficients, with image-side slopes $\omega/M$, and compare.
3. Use @eq_pattern_sizes to find the radius of the field within which every off-axial aberration stays below the axial spherical aberration, at 0.5, 1, and 2 mrad. Which aberration sets it, and how much would dynamic focus and stigmation gain?
::::

::::{exercise} Anisotropic and chromatic aberrations
:label: ex_w11_anisotropic

1. Reverse the field of the Glaser lens and refit. Which coefficients change, and why?
2. Fit the Schiske lens of the starter notebook, and show that its anisotropic aberrations vanish.
3. Trace the chief ray of the object point 100 µm from the axis at 10 kV and at 10 kV plus 1 V. How far does its image move, radially and tangentially? For an energy spread of 0.5 eV, compare this smear with the geometric spot at 1 mrad.
::::
