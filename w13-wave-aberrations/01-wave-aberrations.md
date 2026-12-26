---
title: Aberrations of the Wave
short_title: Wave Aberrations
label: w13-wave-aberrations
numbering:
  enumerator: W13.%s
---

So far we have traced rays and added diffraction by hand, as in [W07](#probe-contributions), where the probe got a diffraction disc of $0.54\lambda/\alpha$ next to its aberration blur and a rule to combine the two.
For the smallest probes, diffraction and aberrations are equally large, and the rule only approximates how a wave behaves.
This page treats the electron as a wave and shows what aberrations do to a focused probe, and the [next page](#w13-contrast-transfer) what they do to the image of a thin specimen.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the phase error of a lens from its aberration coefficients.
2. Compute the probe of a lens from its aperture and phase error by a Fourier transform.
3. Determine the aperture and defocus that give the smallest probe limited by spherical aberration.
4. Assess when the ray picture describes an aberrated probe.
:::

(lens-phase)=
## The Lens as a Phase Plate

An ideal lens focuses a plane wave to a point because every path from the wave to the focus has the same length.
A path through the lens at a distance $r$ from the axis is longer, by $r^2/2f$, than the path along the axis, and the lens delays the wave near the axis by exactly that amount.
In a real lens the delay is not quite right, and what is left over is the **wavefront error** $W$, a length, which depends on the angle $\boldsymbol\alpha = \alpha(\cos\phi, \sin\phi)$ at which that part of the wave leaves the lens toward the focus.

Rays are the normals of the wavefronts, so a tilted wavefront sends its rays to a different place.
The ray through the angle $\boldsymbol\alpha$ misses the focus by

:::{math}
:label: eq_ray_from_wavefront
\Delta\mathbf{r} = \nabla_{\boldsymbol\alpha} W, \qquad \Delta w = 2\frac{\partial W}{\partial\bar\omega}.
:::

This is the relation of @eq_aberration_function, so the aberration function we fitted to rays is the wavefront error.
In [W12](#aberration-function) we called it $\chi$ and measured it in meters.
From now on we follow the convention of wave optics, and keep $\chi$ for the phase that the wavefront error puts on the wave,

:::{math}
:label: eq_chi_from_w
\chi = \frac{2\pi}{\lambda}\, W.
:::

A part of the wave that leaves the lens at the angle $\alpha$ carries the spatial frequency $k = \alpha/\lambda$.
In the polar notation of [W12](#notation-crosswalk), and in abTEM's convention {cite:p}`10.12688/openreseurope.13015.2`, the phase is then

:::{math}
:label: eq_chi_abtem
\chi(k, \phi) = \frac{2\pi}{\lambda} \sum_{n,m} \frac{1}{n+1}\, C_{nm}\, (\lambda k)^{n+1} \cos m(\phi - \phi_{nm}),
:::

with the same coefficients $C_{nm}$ as @tbl_w12_crosswalk, and the defocus $\Delta f = -C_{10}$, positive for an underfocus.
The angles are the angles at the plane we care about: at the probe for a probe-forming lens, and at the specimen for an imaging lens.
In em-ray-tracer this means the image-side coefficients, `fit.rescaled(slope_scale=1 / abs(M))`, for a probe, and the coefficients divided by $|M|$ for the specimen side of an objective.

@fig_w13_terms shows the phase factor $e^{-i\chi}$ for one term at a time, each strong enough to delay the edge of the aperture by one wavelength, and the probe it forms.
Defocus and spherical aberration keep the probe round, while the others give it the symmetry of their $m$, from the comet of axial coma to the three-fold star of three-fold astigmatism.

:::{figure} #fig-w13-terms
:label: fig_w13_terms
The phase factor $e^{-i\chi}$ inside a 20 mrad aperture at 300 kV (top, hue for phase) and the intensity of the probe it forms (bottom, 1.2 nm across), for one aberration at a time.
Each coefficient is set so that $\chi = 2\pi$ at the edge of the aperture, with $\phi_{nm} = 0$.
:::

(focused-probe)=
## The Focused Probe

A probe-forming lens turns the wave in its aperture into the probe at its focus.
In the aperture, each spatial frequency $\mathbf{k}$ is one plane wave, and the probe is their sum, a Fourier transform:

:::{math}
:label: eq_probe_wave
\psi(\mathbf{k}) = A(\mathbf{k})\, e^{-i\chi(\mathbf{k})}, \qquad \psi(\mathbf{r}) = \int \psi(\mathbf{k})\, e^{2\pi i\,\mathbf{k}\cdot\mathbf{r}}\, d^2k,
:::

where the aperture function $A(\mathbf{k})$ is 1 for $\lambda k \le \alpha$ and 0 outside.
Without aberrations the probe is an Airy disc, with half of its current within a diameter of $0.535\,\lambda/\alpha$, which is the 0.54 of @eq_diffraction_fw50.

The widget computes @eq_probe_wave on a grid, for a 300 kV probe and an aberration-corrected lens, so the coefficients are small: nanometers of defocus and astigmatism, and micrometers of coma and spherical aberration.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/probe-aberrations.html",
  cells: ["controls", "probePanels", "readoutView"],
}
:::

:::{tip} Things to try
1. Set every aberration to zero and change the semi-angle. Check that the FW50 in the readout follows $0.54\lambda/\alpha$.
2. Set $C_{30}$ = 20 µm and the defocus to zero. Open the semi-angle until the probe stops shrinking. How far does $\chi$ vary across the aperture there?
3. Now refocus. Which sign of $\Delta f$ helps, and how much larger can the semi-angle be?
4. Add 2 nm of astigmatism to a well-focused probe. How much does the FW50 grow, and how far does $\chi$ now vary?
5. Add axial coma and watch the probe become a comet. Which way does it point when you turn $\phi_{21}$?
:::

(diffraction-meets-aberration)=
## Diffraction Meets Spherical Aberration

For a round lens with only defocus and spherical aberration, a change of scale makes every lens look the same.
Measure the angles in units of $\alpha_0 = (\lambda/C_{30})^{1/4}$ and the lengths in units of $d_0 = (C_{30}\lambda^3)^{1/4}$.
With $x = \alpha/\alpha_0$, @eq_chi_abtem becomes

:::{math}
:label: eq_chi_reduced
\chi = 2\pi\left(\frac{D x^2}{2} + \frac{x^4}{4}\right), \qquad D = \frac{C_{10}}{\sqrt{C_{30}\lambda}},
:::

and the probe in units of $d_0$ depends only on the aperture $x$ and the defocus $D$.
For a round probe, the Fourier transform of @eq_probe_wave becomes a one-dimensional Hankel transform, which is quick to compute accurately.
@fig_w13_probe shows the FW50 at the best focus for each aperture.

:::{figure} #fig-w13-probe
:label: fig_w13_probe
Left: the FW50 of a probe limited by spherical aberration, at the defocus that minimizes it, against the aperture, in the units of @eq_chi_reduced.
The wave calculation (green) is compared with the diffraction and ray contributions of [W07](#probe-contributions) and with their combination by @eq_barth_kruit.
Right: the intensity at the best focus for three apertures, normalized to the peak of the best probe.
:::

@fig_w13_probe shows three results of the wave calculation.
- **The smallest probe.** The smallest FW50 is $0.447\, d_0$, at $\alpha = 1.35\,\alpha_0$ and $C_{10} = -0.88\sqrt{C_{30}\lambda}$, an underfocus.
  The rule of @eq_barth_kruit gives $0.472\, d_0$ at $1.23\,\alpha_0$, so it gets the best probe right to 6 %.
  For the 30 kV SEM of [W07](#probe-contributions), with $C_s$ = 5 mm, that is a probe of 0.51 nm at 8.2 mrad, against 0.54 nm at 7.5 mrad from the rule.
- **A quarter of a wavelength.** At the best probe, $\chi$ varies by $0.43\pi$ across the aperture, so the wavefront error varies by about $\lambda/4.6$.
  This is Rayleigh's quarter-wave rule, by which a wavefront that is flat to a quarter of a wavelength focuses almost as well as a perfect one.
- **A jump in the FW50.** Just above the best aperture, the wave gives an FW50 up to 21 % smaller than the rule, because its sharp central peak stays narrow.
  At $1.6\,\alpha_0$ the peak no longer holds half of the current, and the FW50 jumps out to the ring around it (right panel), 29 % above the rule.
  Beyond that, rings cross the 50 % line one after another, and the curve rises in steps toward the ray limit $0.18\, C_{30}\alpha^3$.

The FW50 is a single number for a probe that has a core and a halo, and near the optimum it can hide which of the two dominates.
For imaging, the core makes the resolution and the halo adds a background, so a probe slightly above the best FW50 aperture can still give sharper images.

(rays-and-waves)=
## When Rays Are Enough

@eq_ray_from_wavefront also tells us where the rays of the same lens land.
@fig_w13_rays_waves compares the current inside a circle for the wave and for rays from the same $\chi$, at the same focus.
For a small aperture the rays all land within about a tenth of $d_0$, while the wave is the Airy disc, so the ray picture does not describe the probe.
Near the best aperture they come close but miss the sharp core, with 0.58 against $0.45\, d_0$.
At three times $\alpha_0$, $\chi$ varies by several waves across the aperture, and rays and wave agree to within 3 %.
Where the phase changes quickly, each small patch of the aperture behaves like a plane wave going one way, which is a ray.
In [W14](#w14-ronchigrams) we use this to read aberrations from the Ronchigram, the shadow image that a strongly aberrated probe casts.

:::{figure} #fig-w13-rays-waves
:label: fig_w13_rays_waves
The fraction of the probe current inside a circle, for the wave (green) and for rays from the same aberration function (orange), at the best focus of the wave, for three apertures.
The dotted line marks the FW50 of the wave.
:::

To compute the probe of a lens traced with em-ray-tracer, we fit its axial aberrations, refer them to the image side, and evaluate @eq_chi_abtem:

```python
fit = tracer.fit_aberrations(AberrationBasis.axial(5), plane="image", rotation="larmor")
C = fit.rescaled(slope_scale=1 / abs(M)).to_polar()   # image side, in m
chi = 2 * np.pi / lam * (C["C10"] * a**2 / 2 + C["C30"] * a**4 / 4 + C["C50"] * a**6 / 6)
```

For a lens that is not round, `to_polar()` also returns the angles $\phi_{nm}$ of every term in the basis.

> The aberrations of a lens are a wavefront error $W$, whose gradient moves the rays and whose phase $2\pi W/\lambda$ shapes the probe, and the best probe lets $W$ vary by about a quarter of a wavelength across the aperture.

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w13-wave-aberrations.ipynb).
:::
