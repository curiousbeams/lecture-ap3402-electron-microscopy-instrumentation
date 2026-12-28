---
title: Ronchigrams and Caustics
short_title: Ronchigrams
label: w14-ronchigrams
numbering:
  enumerator: W14.%s
---

In [W13](#w13-wave-aberrations) we computed what a known aberration function does to a probe and to an image.
At the microscope the aberrations are unknown, and they have to be measured before a corrector or a stigmator can remove them.
The most direct view of the aberration function is the **[Ronchigram](wiki:Ronchigram)**, the pattern that a focused probe makes in the diffraction plane after a thin specimen, which can be described with rays as well as with waves.
This page explains what a Ronchigram shows, and the [next page](#w14-measuring-correcting) uses it, with the [diffractograms](#thon-rings), to measure and correct aberrations.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Explain the Ronchigram as a shadow image magnified by the inverse of the Hessian of the wavefront error.
2. Calculate the radii of the rings of infinite magnification for defocus and spherical aberration.
3. Identify the aberrations of a probe from the shape of the caustics in its Ronchigram.
:::

(shadow-image)=
## The Shadow Image

Put a thin amorphous film close to the focus of a STEM probe, and look at the pattern on a detector in the far field.
Without a specimen we would see a uniform bright disc, because in the diffraction plane the probe is $A(\mathbf{k})\,e^{-i\chi(\mathbf{k})}$, by [Equation %s](#eq_probe_wave), and the detector records only its intensity, the aperture.
With the film, the disc fills with a magnified image of the film, which the ray picture explains.

The ray through the aperture angle $\boldsymbol\alpha$ crosses the film at $\mathbf{r}(\boldsymbol\alpha) = \mathbf{s} + \nabla_{\boldsymbol\alpha}W$, by @eq_ray_from_wavefront, where $\mathbf{s}$ is the position of the probe.
A thin film barely deflects it, so it reaches the detector at the same angle $\boldsymbol\alpha$.
The detector therefore shows, at each angle, the film at the point where that ray crossed it, so the pattern is a shadow image of the film.
Two neighboring rays a small angle $d\boldsymbol\alpha$ apart cross the film a distance

:::{math}
:label: eq_shadow_hessian
d\mathbf{r} = \mathsf{H}\, d\boldsymbol\alpha, \qquad \mathsf{H} = \begin{pmatrix} \partial_x\partial_x W & \partial_x\partial_y W \\ \partial_y\partial_x W & \partial_y\partial_y W \end{pmatrix}
:::

apart, so the shadow is magnified by the inverse of the [Hessian](wiki:Hessian_matrix) $\mathsf{H}$ of the wavefront error.
With defocus alone, $W = C_{10}\alpha^2/2$ and $\mathsf{H} = C_{10}$, so the film appears as a uniformly magnified projection, upright for one sign of $C_{10}$ and inverted for the other, like the shadow of an object held between a point source and a wall.
Every other aberration makes the magnification vary across the Ronchigram.

(caustics)=
## Caustics

With defocus and spherical aberration, a ray at the angle $\alpha$ crosses the film at the radius $C_{10}\alpha + C_{30}\alpha^3$.
Its radial and azimuthal magnifications are then set by

:::{math}
:label: eq_ring_magnifications
\frac{\partial r}{\partial\alpha} = C_{10} + 3C_{30}\alpha^2, \qquad \frac{r}{\alpha} = C_{10} + C_{30}\alpha^2.
:::

For an underfocus, $C_{10} < 0$, both vanish at some angle.
The first zero, at $\alpha^2 = -C_{10}/3C_{30}$, is a **radial ring of infinite magnification**, where rays on either side of it cross the film at the same radius and the shadow folds over.
The second, at $\alpha^2 = -C_{10}/C_{30}$, is an **azimuthal ring**, on which all the rays pass through the axis.
Lin and Cowley used these two rings to calibrate the defocus and $C_{30}$ of a STEM {cite:p}`10.1016/0304-3991(86)90005-7`.
In general, the shadow is infinitely magnified wherever $\det\mathsf{H} = 0$, the **[caustics](wiki:Caustic_(optics))** of the ray picture, where neighboring rays cross the film at the same point.

@fig_w14_shadow compares Ronchigrams computed with waves, as the diffraction pattern $|\mathcal{F}[\psi(\mathbf{r})e^{i\phi(\mathbf{r})}]|^2$ of the probe after the film, with the ray picture, the film's phase at $\mathbf{r}(\boldsymbol\alpha)$.
The probe is a 300 kV probe with a 40 mrad aperture and $C_{30}$ = 50 µm, as after a corrector, for which $\alpha_0$ = 14 mrad.
The two pictures agree in detail, and the wave Ronchigram is the shadow image blurred slightly by diffraction.
- **At an underfocus of 150 nm,** the center shows a finely magnified film, and the radial ring at 31.6 mrad separates it from the radial streaks outside, where the radial magnification has changed sign.
- **At an underfocus of 60 nm,** both rings are inside the aperture, at 20.0 and 34.6 mrad, and the region inside the radial ring is strongly magnified.
- **In overfocus,** there are no caustics, and the magnification falls smoothly toward the edge.

:::{figure} #fig-w14-shadow
:label: fig_w14_shadow
Ronchigrams of a thin film for a 300 kV probe with $C_{30}$ = 50 µm and a 40 mrad aperture, at three defoci.
Top: the wave calculation. Bottom: the ray picture, the film's phase where each ray crosses it.
The orange lines are the caustics, $\det\mathsf{H} = 0$.
:::

The flat region in the center of an underfocused Ronchigram, where the magnification is large and nearly uniform, is the part of the aperture over which $W$ hardly changes.
Operators use its size to choose the probe-forming aperture, because in the [best probe](#diffraction-meets-aberration) $W$ varies by about a quarter of a wavelength across it.

(ronchigram-signatures)=
## Signatures of the Other Aberrations

Each aberration distorts the shadow with the symmetry of its index $m$, as @fig_w14_signatures shows at an underfocus of 100 nm.
Two-fold astigmatism makes the magnification depend on direction, so the radial caustic becomes an ellipse.
Axial coma, which grows linearly across the aperture in $\mathsf{H}$, shifts the pattern to one side, and three-fold astigmatism turns the caustic into a rounded triangle.
An operator recognizes each aberration from these shapes and corrects it with the stigmators and the corrector.

:::{figure} #fig-w14-signatures
:label: fig_w14_signatures
Ronchigrams at an underfocus of 100 nm, with $C_{30}$ = 50 µm, and one asymmetric aberration added in each panel.
:::

The widget computes both pictures for any combination of coefficients.
It works on a smaller grid than the figures, and warns when the rays reach beyond the simulated field and the film wraps around.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/ronchigram.html",
  cells: ["ronchigramView", "readoutView"],
}
:::

:::{tip} Things to try
1. Start at an underfocus of 60 nm and move toward focus. Watch the two rings shrink into the center, and check their radii against @eq_ring_magnifications.
2. Go to overfocus. Why do the rings disappear, and how does the texture change toward the edge?
3. At an underfocus of 100 nm, add 10 nm of astigmatism and find the direction of the long axis of the caustic. Then correct it by eye, as an operator would.
4. Add 600 nm of axial coma and turn $\phi_{21}$. Which way does the pattern move?
5. Set $C_{30}$ to zero, as for a perfectly corrected probe, and find the defocus at which the Ronchigram is flat over the whole aperture.
:::

:::{seealso} Ronchigram.com
[Ronchigram.com](https://ronchigram.com) simulates Ronchigrams in the browser, like the widget above, and adds a training game in which you correct the aberrations by eye from the Ronchigram, as an operator does at the microscope {cite:p}`10.1017/S1551929522001043`.
A few rounds of it are a good way to learn the signatures of @fig_w14_signatures.
:::

> A Ronchigram is a shadow image of the specimen, magnified by the inverse of the Hessian of the wavefront error, and the shape of its caustics, where the magnification is infinite, shows which aberrations are present.

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w14-ronchigram.ipynb).
:::
