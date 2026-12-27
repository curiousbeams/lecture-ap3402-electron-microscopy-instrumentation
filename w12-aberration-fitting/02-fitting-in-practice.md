---
title: Fitting Aberrations in Practice
short_title: Fitting in Practice
label: w12-fitting-in-practice
numbering:
  enumerator: W12.%s
  equation:
    start: 5
  figure:
    start: 2
---

Since [W05](#cs-check) we have fitted aberrations to traced rays without checking how reliable the coefficients are.
This page looks at how the fit works and at three ways in which the choice of rays can make it precise but wrong, and then applies it to a misaligned lens and to chromatic aberration.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Interpret the uncertainty of a fitted aberration coefficient, including the bias from orders left out of the fit.
2. Choose a bundle of rays and an expansion point that separate the terms of a fit.
3. Predict the parasitic aberrations of a shifted or tilted lens from its off-axial coefficients.
4. Determine the chromatic aberration of a lens by fitting rays with an energy spread.
:::

(least-squares-fit)=
## A Linear Least-Squares Problem

Every term of @eq_four_index_deviation is linear in the real and imaginary parts of its coefficient, so the fit is a linear least-squares problem.
Each ray contributes two rows, the $x$ and $y$ of its deviation at the image, and each real parameter is a column, its deviation for every ray.
`em-ray-tracer` solves this system by a QR factorization, which also gives two measures of quality:

- the **residual**, the RMS of what the fitted terms do not explain;
- the **uncertainty** of each coefficient, from the residual and the shape of the design matrix, which says how well the rays pin that coefficient down.

`fit.significant()` lists the terms that stand more than three uncertainties from zero:

```python
basis = AberrationBasis.full(3)
fit = tracer.fit_aberrations(basis, plane="image", rotation="larmor", reference=(0, 0))
fit.uncertainty["o12w10"], fit.significant()
```

The uncertainty is the standard error of a least-squares fit, which assumes the residual is noise, but for traced rays the residual is what the basis leaves out, which is systematic, as we will see below.

(choosing-the-bundle)=
## Choosing the Rays

For the Glaser lens of [W11](#fitting-field-aberrations), `full(3)` has 29 terms and 55 real parameters, against eight for the round lens.
Three things decide whether a fit to these terms can be trusted.

**Separating the terms.**
The bundle of [W11](#fitting-field-aberrations), two rings of four object points, is too symmetric, because on it some of the cubic distortion-like terms take the same values at every point, and no fit can separate them.
`em-ray-tracer` then raises an error that names the terms it cannot constrain, and a sunflower spiral of 25 object points, which has no such symmetry, avoids the problem.

**The expansion point.**
By default, the fit measures slopes and positions from the mean of the input rays, which for the 25 points of the spiral lies about 1 µm from the axis.
About that point, the round lens looks misaligned, with 15 significant terms, 8 of which a round lens forbids, such as two-fold astigmatism and axial coma.
They are real, but they describe the same lens seen from 1 µm off its axis.
About the axis, with `reference=(0, 0)`, only the 7 terms the round lens allows remain, and every other term is within 1.4 uncertainties of zero.
Through the factors of @table_aberration_names, those 7 agree with the `round_lens` fit of [W11](#fitting-field-aberrations).

**Truncation.**
@fig_w12_leakage fits an on-axis cone at the Gaussian image with third- and fifth-order bases, as the aperture opens.
The third-order fit drifts, and at 14 mrad its $C_{30}$ is 1.9 % too large and it reports a defocus of $-5.2$ µm, while the fifth-order fit keeps $C_{30}$ constant to $2\times10^{-4}$ and its defocus below 30 nm.
The fifth-order spherical aberration has leaked into the terms that were fitted.
The error bars of the third-order fit stay about 20 times smaller than the bias, so the spurious defocus looks significant at 19 uncertainties.

:::{figure} #fig-w12-leakage
:label: fig_w12_leakage
$C_{30}$ (left) and $C_{10}$ (right) of the Glaser lens fitted to an on-axis cone at the Gaussian image with bases of third (green, with error bars) and fifth order (orange), against the aperture semi-angle.
:::

A square grid of object points shows a milder form of the same bias, because its four-fold symmetry lets the left-out fifth order leak into terms that repeat four times around the field, and two terms that a round lens forbids reach six uncertainties.

> The uncertainty of a fit says how well the rays determine a coefficient within the basis, not whether the basis is right. To check a fit, refit with the next order, a smaller aperture, or different rays, and see how far the numbers move.

(parasitic-aberrations)=
## Parasitic Aberrations of a Misaligned Lens

Every `em-ray-tracer` component takes a `shift` and a `tilt`, so let's shift the Glaser lens by $s$ and fit the axial basis to a cone from the axis.
In the frame of the lens, the object point now sits at $-s$, so the cone is an off-axial bundle, and the [off-axial coefficients](#fitting-field-aberrations) predict what it shows: axial coma $|C_{21}| = 3|c_\mathrm{coma}|\,s$, two-fold astigmatism $|C_{12}| = |c_\mathrm{ast}|\,s^2$, and a defocus $c_\mathrm{curv}s^2$.
The traced fits agree with all three to $10^{-4}$, and @fig_w12_parasitic shows the axial coma.
A shift of only 10 µm gives 3.4 mm of axial coma, whose comet is 3.4 nm long at 1 mrad, a third of the 11 nm blur of spherical aberration, and at smaller angles the coma dominates, because it grows only as $\alpha^2$.

:::{figure} #fig-w12-parasitic
:label: fig_w12_parasitic
Axial coma of the Glaser lens fitted to an on-axis cone, for a lens shifted by $s$ (left) and tilted by $t$ about its center (right), against the predictions from its [off-axial coefficients](#fitting-field-aberrations).
The dotted line on the right is a shift that puts the object point at the same offset, $t z_c$, as the tilt.
:::

Tilting the lens about its center, at $z_c$ = 50 mm from the object, also puts the object point off the lens's axis, at $t z_c$.
But it also turns every bundle toward the center of the lens, which is the aperture position of @ex_w11_stop_shift.
There the isotropic coma nearly cancels against the spherical aberration, and the axial coma is $3|c_\mathrm{coma} - C_{30}/z_c|\,t z_c$, mostly the anisotropic coma that no aperture removes.
The traced fits follow this to four digits, with 0.82 mm per mrad of tilt, twenty times less than a shift with the same offset.
The direction in which the beam meets the lens therefore matters as much as the position, and [W14](#w14-measuring-correcting) measures the axial coma of a misaligned column from its images.

> A misaligned lens shows axial aberrations that its off-axial coefficients predict, because in the frame of a shifted lens the beam comes from an object point off its axis.

(fitting-chromatic)=
## Chromatic Aberration

The last column of the ray state, $\delta = (E - E_0)/E_0$, is the energy deviation of each ray, and `em-ray-tracer` traces a ray with $\delta$ in the potential $\varphi + \delta V$.
A basis built with `chromatic=1` adds the version of each term multiplied by $\delta$, named with the suffix `_d1`.
For the Glaser lens, we fit three copies of a cone, with $\delta = -10^{-4}$, 0, and $10^{-4}$:

```python
basis = AberrationBasis.axial(3, chromatic=1)
fit = tracer.fit_aberrations(basis, plane="image", rotation="larmor")
fit["C10_d1"], fit.significant()
```

The significant terms are $C_{30}$, the chromatic defocus `C10_d1`, and `C30_d1`, the change of spherical aberration with energy, plus a defocus of 0.4 nm that only just passes the threshold of three uncertainties.
`C10_d1` = −0.1258 m is negative because a faster electron is focused less and has not yet crossed the axis at the image plane.
The $C_c$ of @eq_cc_magnetic is defined by the relative change of $\hat\Phi_0$ rather than of the kinetic energy, so $C_{10,\delta} = -\kappa\,|M|\,C_{c,o}$.
This gives $C_{c,o}$ = 75.92 mm, the same as the integral of @eq_cc_magnetic to $7\times10^{-9}$, and $C_{c,i} = M^2 C_{c,o}$ = 204 mm on the image side, without the [two-voltage measurement](#chromatic-aberration).

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w12-fitting.ipynb).
:::
