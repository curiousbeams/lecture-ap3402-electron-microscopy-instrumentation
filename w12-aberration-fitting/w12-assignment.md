---
title: W12 Assignment
label: w12-assignment
numbering:
  enumerator: W12.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w12-assignment-starter.ipynb).
It provides the Glaser and Schiske lenses of [W11](#w11-fitting-field-aberrations), three bundles of object points, rays with an energy spread, and a fit that returns each coefficient with its uncertainty.

:::

## Derivations

::::{exercise} Reading and converting terms
:label: ex_w12_notation

1. Use @eq_four_index_deviation to write out the deviations of the terms $0\,2\,0\,0$, $1\,2\,0\,0$, and $0\,2\,2\,0$, and show that $1\,2\,1\,0$ gives the coma of @eq_seidel_deviation.
2. A system with $N$-fold symmetry, such as a single hexapole with $N = 3$, is unchanged only by turns of $2\pi/N$. Show that it allows the terms with $(j - k) + (l - m)$ a multiple of $N$, and list the axial terms up to third order that a three-fold system allows.
3. A TEM objective has $C_{30}$ = 1.2 mm, $C_{12}$ = 5 nm at $\phi_{12}$ = 30°, and $C_{21}$ = 200 nm at $\phi_{21}$ = 120°. Write each as a complex four-index coefficient.
::::

## Coding

::::{exercise} Fitting with the right rays
:label: ex_w12_bundle

1. Fit `AberrationBasis.full(3)` to the Glaser lens with the `rings` bundle of [W11](#fitting-field-aberrations). Which terms can the bundle not separate, and why?
2. Fit the `sunflower` bundle about its mean and about the axis. Which terms appear only about the mean? Estimate the spurious axial coma from the coma coefficient of W11 and the distance of the centroid from the axis.
3. Reproduce @fig_w12_leakage and add a seventh-order basis. The starter's solver is of third order, so trace these rays with `ODESolver.nonparaxial(7)`, which keeps the terms the seventh-order basis fits. Up to which aperture does each fit give $C_{30}$ to 0.1%?
::::

::::{exercise} A misaligned objective
:label: ex_w12_misalignment

1. Reproduce both panels of @fig_w12_parasitic, and derive $|C_{21}| = 3|c_\mathrm{coma}|\,s$, $|C_{12}| = |c_\mathrm{ast}|\,s^2$, and the defocus $c_\mathrm{curv}s^2$ of a shifted lens from @eq_seidel_deviation.
2. A tilt $t$ about a pivot at a distance $p$ from the object is a tilt about the lens center plus a shift $t(z_c - p)$. Find the pivot that makes the axial coma smallest, and compare it with the aperture of @ex_w11_stop_shift.
3. Put a `Quadrupole` of power $0.5~\mathrm{m^{-1}}$ at the lens center, as a slightly elliptical bore would, and fit. Which terms appear, and how large are they on the image side?
::::

::::{exercise} Chromatic aberration by fitting
:label: ex_w12_chromatic

1. Fit the Glaser lens with `AberrationBasis.axial(3, chromatic=1)`, convert `C10_d1` to $C_{c,o}$ and $C_{c,i}$, and check them against @eq_cc_magnetic.
2. What does `C30_d1` describe? For an energy spread of 0.5 eV at 10 kV and an aperture of 1 mrad, compare its blur with that of `C10_d1`.
3. Fit an off-axial bundle with an energy spread to `AberrationBasis.round_lens(3, chromatic=1)`, and use `magnification_d1` to predict how far the image of a point 100 µm from the axis moves per volt. Compare with @ex_w11_anisotropic.
::::
