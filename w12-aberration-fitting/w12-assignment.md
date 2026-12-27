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
It provides the Glaser and Schiske lenses of [W11](#w11-fitting-field-aberrations), three bundles of object points, rays with an energy spread, and a fit that reports each coefficient with its uncertainty.

:::

## Derivations

::::{exercise} Reading and converting terms
:label: ex_w12_notation

1. Use @eq_four_index_deviation to write out the deviations of the terms $0\,2\,0\,0$, $1\,2\,0\,0$, and $0\,2\,2\,0$, and show that $1\,2\,1\,0$ gives the coma of @eq_seidel_deviation with its two tied terms.
2. Show that when both $\omega$ and $w$ turn by $\phi$, the two parts of the deviation of a term turn by $(1 + \nu)\phi$ and $(1 - \nu)\phi$, with $\nu = (j - k) + (l - m)$, and derive the rule for the terms that rotational symmetry allows.
3. How many terms, and how many real parameters, does a full basis have up to orders 1, 2, and 3? How many of them does a round lens allow at each order? Check your counts with `len(AberrationBasis.full(n))`.
4. A TEM objective has $C_{30}$ = 1.2 mm, two-fold astigmatism $C_{12}$ = 5 nm at $\phi_{12}$ = 30°, and axial coma $C_{21}$ = 200 nm at $\phi_{21}$ = 120°. Write each as a complex four-index coefficient, as `em-ray-tracer`'s `full` basis would report it.
::::

## Coding

::::{exercise} Fitting with the right rays
:label: ex_w12_bundle

1. Fit `AberrationBasis.full(3)` to the Glaser lens with the bundle of [W11](#fitting-field-aberrations) (`rings`) and read the error. Which terms can the bundle not separate? Show why, from the positions of its object points.
2. Fit the `sunflower` bundle about its mean and about the axis. List the terms that appear only about the mean, and estimate the size of the spurious axial coma from the coma coefficient of [W11](#fitting-field-aberrations) and the distance of the centroid from the axis. Compare with the fit.
3. Reproduce @fig_w12_leakage and add a seventh-order basis. Up to which aperture does the third-order fit give $C_{30}$ to 0.1 %? And the fifth-order fit?
4. Fit the `grid` bundle about the axis. Which terms that rotational symmetry forbids appear significant, and what do they have in common? Explain with the symmetry of the grid.
::::

::::{exercise} A misaligned objective
:label: ex_w12_misalignment

1. Reproduce both panels of @fig_w12_parasitic. Derive $|C_{21}| = 3|c_\mathrm{coma}|\,s$, $|C_{12}| = |c_\mathrm{ast}|\,s^2$, and the defocus $c_\mathrm{curv}s^2$ of a shifted lens from @eq_seidel_deviation.
2. A tilt $t$ about a pivot at a distance $p$ from the object is the tilt about the lens center plus a shift $t(z_c - p)$. Find the pivot that makes the axial coma smallest, and compare it with the aperture position of @ex_w11_stop_shift. Explain why they agree.
3. A slightly elliptical bore acts like a weak quadrupole inside the lens. Put a `Quadrupole` of power $0.5~\mathrm{m^{-1}}$ at the lens center, and fit. Which terms appear, and how large are they on the image side? Correct them with a stigmator 20 mm above the lens, as in [W10](#stigmating-with-ert).
::::

::::{exercise} Chromatic aberration by fitting
:label: ex_w12_chromatic

1. Fit the Glaser lens with `AberrationBasis.axial(3, chromatic=1)` and convert `C10_d1` to $C_{c,o}$ and $C_{c,i}$. Check the result against @eq_cc_magnetic by integrating along the traced axial ray.
2. Do the same for the Schiske lens and @eq_cc_electrostatic. How well do they agree, and why not exactly?
3. What does `C30_d1` describe? For an energy spread of 0.5 eV at 10 kV and an aperture of 1 mrad, compare the blur it causes with that of `C10_d1`.
4. Fit an off-axial bundle with an energy spread to `AberrationBasis.round_lens(3, chromatic=1)` about the axis. Use `magnification_d1` to predict how far the image of a point 100 µm from the axis moves, radially and tangentially, per volt of extra energy, and compare with your answer to @ex_w11_anisotropic.
::::
