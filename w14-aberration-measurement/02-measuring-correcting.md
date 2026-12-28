---
title: Measuring and Correcting Aberrations
short_title: Measuring Aberrations
label: w14-measuring-correcting
numbering:
  enumerator: W14.%s
  equation:
    start: 3
  figure:
    start: 3
---

An operator who corrects aberrations from a Ronchigram fits an aberration function to it by eye, and corrector software does the same numerically, with the [least-squares fit](#least-squares-fit).
This page shows how, and then turns to the TEM, where the same idea, applied to the [diffractograms](#thon-rings) under tilted illumination, aligns the beam to the coma-free axis.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Measure the aberration coefficients of a probe from shifted Ronchigrams by a linear fit of the Hessian.
2. Assess the conditions under which a Ronchigram measurement is reliable.
3. Determine the coma-free axis of a TEM objective from a Zemlin tableau.
:::

(ronchigram-measurement)=
## Measuring the Hessian

The magnification of a Ronchigram can be measured, patch by patch, by moving the probe.
A feature of the film appears where the ray that crosses it lands, at the angle with $\mathbf{s} + \nabla W(\boldsymbol\alpha)$ equal to its position.
Moving the probe $\delta\mathbf{s}$ moves every feature on the detector by

:::{math}
:label: eq_ronchigram_shift
\delta\boldsymbol\alpha = -\mathsf{H}^{-1}\,\delta\mathbf{s}.
:::

Two Ronchigrams with the probe moved along $x$ and along $y$, compared with one at the origin, give two columns of $\mathsf{H}^{-1}$ in every patch, found by cross-correlating the patch with its moved copies.
Inverting gives the Hessian, and the Hessian is linear in the aberration coefficients, as $W$ is.
Fitting the measured Hessians of all patches with the basis of @eq_chi_abtem, up to third order, is the same linear least-squares problem as in [W12](#least-squares-fit), with second derivatives in the place of first ones.

@fig_w14_measure shows the measurement for the corrected probe of the previous page, at an underfocus of 400 nm and with two-fold and three-fold astigmatism and axial coma added.
The probe moves by 0.3 nm, and 529 patches of 32 × 32 pixels each give a Hessian.
The fit recovers every coefficient to within 3%, as @table_hessian_fit shows.

:::{table}
:label: table_hessian_fit
:align: center

| Coefficient | True | Measured |
|---|---|---|
| $C_{10}$ | −400 nm | −398.4 nm |
| $C_{12}$ | 8.0 nm at 0.50 rad | 8.2 nm at 0.44 rad |
| $C_{21}$ | 400 nm at −1.00 rad | 403 nm at −0.92 rad |
| $C_{23}$ | 300 nm at 0.30 rad | 307 nm at 0.29 rad |
| $C_{30}$ | 50 µm | 48.7 µm |

The aberrations added to the probe and those measured from the Hessians of the Ronchigram.
:::

$C_{32}$ and $C_{34}$, which are zero, come out at 1.6 and 0.6 µm, a measure of the noise of the method.

:::{figure} #fig-w14-measure
:label: fig_w14_measure
Left: the Ronchigram used for the measurement, with the shift of every other patch when the probe moves 0.3 nm along $x$ (arrows, magnified).
Right: the measured entries of the Hessian of $W$ against the true ones, for all 529 patches.
:::

The measurement works only under the following conditions.
- **No caustic inside the aperture.** Near a caustic, $\mathsf{H}$ is nearly singular and @eq_ronchigram_shift breaks down, so the measurement is done at a large underfocus, where the radial ring lies outside the aperture, and at an underfocus of 150 nm the same fit fails.
- **A coarse film.** The shadow picture holds only for details larger than the blur that diffraction gives the probe, about $d_0$ of [W13](#diffraction-meets-aberration). In our simulations the fit is reliable for films whose details are about $2d_0$ across, and biased for finer ones.
- **Shifts of a few pixels.** The probe step must move each patch by more than a fraction of a pixel, but by much less than the patch.

The measured coefficients then go to the corrector, which subtracts them, and the measurement is repeated.
Each round removes most of the remaining error, until the coefficients are as small as the measurement can resolve.
In the assignment, the stigmated two-fold astigmatism falls from 8 nm to 0.1 nm in two rounds, while the coma stops at a few tens of nanometers, the noise floor of this measurement.

(coma-free-alignment)=
## Coma-Free Alignment in a TEM

A TEM objective images with parallel illumination, and its residual axial coma depends on the direction of that illumination.
In [W12](#parasitic-aberrations) we saw that tilting a lens adds axial coma, and tilting the beam does the same.
Tilting the illumination by a small complex angle $\tau$ moves the point about which the aberration function is expanded at the specimen, from $\omega = 0$ to $\omega = \tau$.
Expanding $W(\omega + \tau)$ in $\omega$ gives new coefficients, among them

:::{math}
:label: eq_tilt_induced
\begin{aligned}
\Delta C_{10} &= 2C_{30}|\tau|^2 + \tfrac43\,\mathrm{Re}\,(\bar C_{21}\tau), \\
\Delta C_{12} &= C_{30}\tau^2 + \tfrac23\, C_{21}\tau, \\
\Delta C_{21} &= 3C_{30}\tau,
\end{aligned}
:::

where $C_{12} = |C_{12}|e^{2i\phi_{12}}$ and $C_{21} = |C_{21}|e^{i\phi_{21}}$ are written as complex numbers.
The spherical-aberration terms are the same for opposite tilts, $\pm\tau$, but the terms with $C_{21}$ change sign.
A **Zemlin tableau** {cite:p}`10.1016/S0304-3991(78)80006-0` uses this by recording diffractograms for a ring of tilts around the axis.
Any axial coma makes the tableau lopsided, and the operator tilts the beam until it is symmetric.
By the last line of @eq_tilt_induced, that happens at $\tau = -C_{21}/3C_{30}$, the **coma-free axis**.

@fig_w14_tableau shows tableaus for the 300 kV objective of [W13](#scherzer-focus), at an underfocus of 300 nm and with the illumination tilted by 5 mrad.
On the coma-free axis, every tilt raises $C_{10}$ by 96 nm, taking that much off the underfocus, and adds 48 nm of astigmatism, so the tableau is symmetric.
With 10 µm of axial coma, a tilt toward the coma raises $C_{10}$ by 163 nm and the opposite tilt by only 29 nm, and the coma-free axis is 1.7 mrad away.

:::{figure} #fig-w14-tableau
:label: fig_w14_tableau
Zemlin tableaus for the 300 kV objective of [W13](#scherzer-focus) at an underfocus of 300 nm: the diffractogram without tilt (center) and with the illumination tilted by 5 mrad in eight directions (around it, in the direction of the tilt).
Left: with 10 µm of axial coma along $x$. Right: on the coma-free axis.
:::

The widget computes a tableau for any axial coma, defocus, and tilt, from the symmetric part of $\chi$ about each tilted beam.
Its right pad tilts the whole tableau, as the beam-tilt alignment of the microscope does.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/zemlin-tableau.html",
  cells: ["zemlinTableau", "readoutView"],
}
:::

:::{tip} Things to try
1. Start with 10 µm of axial coma. In which direction are the rings of the tilted diffractograms coarsest, and why?
2. Tilt the beam with the right pad until the tableau is symmetric, and compare the tilt with the coma-free axis of @eq_tilt_induced.
3. Halve the tilt of the tableau. Is the asymmetry easier or harder to see?
4. Lower $C_{30}$ to 0.05 mm, as after correction. How far would the beam have to tilt to reach the coma-free axis, and what corrects the coma instead?
:::

> A Ronchigram measures the Hessian of the wavefront error, patch by patch, and the aberration coefficients follow by a linear fit. In a TEM, tilting the beam shifts the expansion point of $W$, and a tableau of diffractograms is symmetric only on the coma-free axis.
