---
title: Phase Contrast and the Contrast Transfer Function
short_title: Contrast Transfer
label: w13-contrast-transfer
numbering:
  enumerator: W13.%s
  equation:
    start: 6
  figure:
    start: 4
---

On the [previous page](#w13-wave-aberrations), a probe-forming lens focused a wave to a point.
In a TEM, the objective lens images a specimen lit by a plane wave instead, and its aberrations determine which details of the specimen appear in the image, and with which sign.
This page derives the [contrast transfer function](wiki:Contrast_transfer_function) (CTF) of a weak phase object and the envelopes that limit it.
The [imaging basics appendix](#background-ctf) has the short version, in the notation of Jacob and Arjen's book.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the contrast transfer function of a weak phase object.
2. Calculate the Scherzer defocus and the point resolution of an objective lens from its spherical aberration.
3. Calculate the temporal and spatial envelopes of the CTF from the energy spread and the illumination angles.
4. Interpret Thon rings in terms of the defocus, the astigmatism, and the spherical aberration of the objective.
:::

(weak-phase-object)=
## A Weak Phase Object

A thin specimen of light atoms barely absorbs the electrons, but it shifts the phase of the wave by $\phi(\mathbf{r})$, in proportion to its electrostatic potential projected along the beam, and for small shifts

:::{math}
:label: eq_weak_phase_object
\psi(\mathbf{r}) = e^{i\phi(\mathbf{r})} \approx 1 + i\phi(\mathbf{r}).
:::

A perfect lens images this wave as it is, and its intensity, $|1 + i\phi|^2 = 1 + \phi^2$, shows no contrast to first order in $\phi$, so a phase object is invisible in a perfect, focused microscope.

Aberrations make it visible, because in the back focal plane of the objective the wave scattered by a detail of spatial frequency $\mathbf{k}$ picks up the phase $e^{-i\chi(\mathbf{k})}$ of @eq_chi_abtem, now with the angles at the specimen, while the unscattered wave is a point at $\mathbf{k} = 0$, where $\chi = 0$.
The image wave is the inverse Fourier transform of

:::{math}
:label: eq_image_wave
\psi_i(\mathbf{k}) = \left[\delta(\mathbf{k}) + i\phi(\mathbf{k})\right] e^{-i\chi(\mathbf{k})}.
:::

Its intensity, to first order in $\phi$, is $1 + i\,\mathcal{F}^{-1}[\phi e^{-i\chi}] + \text{c.c.}$
Because $\phi(\mathbf{r})$ is real, $\phi(-\mathbf{k}) = \bar\phi(\mathbf{k})$, and for the terms that are even in $\mathbf{k}$ (defocus, two-fold astigmatism, and spherical aberration) $\chi(-\mathbf{k}) = \chi(\mathbf{k})$.
The Fourier transform of the image intensity is then

:::{math}
:label: eq_linear_image
I(\mathbf{k}) = \delta(\mathbf{k}) + 2\,\phi(\mathbf{k}) \sin\chi(\mathbf{k}).
:::

The **contrast transfer function** $\sin\chi$ describes how strongly, and with which sign, each spatial frequency of the specimen's phase appears in the image.
Where $\sin\chi < 0$, a positive phase shift, such as that of an atom, makes the image darker, so atoms are dark on a bright background.
Where it is positive, they are bright, and where it is zero, that spatial frequency is missing from the image.
Terms that are odd in $\mathbf{k}$, such as axial coma, leave $\sin\chi$ to the even terms and multiply the transfer by $e^{-i\chi_\mathrm{odd}}$, which shifts each spatial frequency in the image without changing its strength.

(thon-rings)=
## Thon Rings

A thin amorphous film, such as the carbon that supports most specimens, has a phase $\phi(\mathbf{r})$ with every spatial frequency in it.
The power spectrum of its image, the **diffractogram**, is then $|\phi(\mathbf{k})|^2$ times $\sin^2\chi$, which gives bright rings where the transfer is strong, separated by dark rings at the zeros of $\sin\chi$.
These are the Thon rings of @fig_w13_thon, which we simulated by imaging random films through @eq_image_wave and averaging their diffractograms.
Their radii give the defocus and $C_{30}$, and astigmatism makes them elliptical.
Microscopists use them to focus and stigmate, and to measure aberrations ([](#coma-free-alignment)).

:::{figure} #fig-w13-thon
:label: fig_w13_thon
Simulated diffractograms of a thin amorphous film, imaged by the 300 kV objective below at 300 nm underfocus, averaged over eight films.
Left: with 30 nm of two-fold astigmatism at 30°, which makes the rings elliptical.
Right: without astigmatism, averaged around the rings, against $(E_t\sin\chi)^2$ times the film's spectrum.
:::

(scherzer-focus)=
## Scherzer Focus

With spherical aberration alone, $\chi$ grows as $k^4$, and $\sin\chi$ starts out flat and then oscillates faster and faster.
An underfocus makes $\chi$ negative at low spatial frequencies, against the positive $C_{30}$ term, and Scherzer chose it to keep $\sin\chi$ close to $-1$ over the widest band {cite:p}`10.1063/1.1698233`:

:::{math}
:label: eq_scherzer
C_{10} = -\sqrt{1.5\, C_{30}\lambda}, \qquad d_\mathrm{zero} = 0.64\, C_{30}^{1/4}\lambda^{3/4}.
:::

Here $d_\mathrm{zero}$ is the period of the first zero of $\sin\chi$, the finest detail that the image shows with one sign.
It is usually quoted as the point resolution, often with the prefactor 0.66.
In the units of @eq_chi_reduced, Scherzer focus is $D = -\sqrt{1.5}$, where $\chi$ dips to $-3\pi/4$ before it turns up again.

Let's apply this to a Glaser field with a half-width of 1.8 mm and a peak of 2.1 T, with the specimen 1.8 mm in front of its center, which is close to the objective of an uncorrected 300 kV microscope.
We trace it with `em-ray-tracer`, with rays at three energies, fit `AberrationBasis.axial(5, chromatic=1)`, and divide by $|M|$ to refer the coefficients to the specimen:

```python
V = 300e3
lens = RoundFieldLens.glaser(B0=2.1, a=1.8e-3, z=1.8e-3)
z_image, M = OpticalSystem.from_components(lens).gaussian_image(0.0, voltage=V)
system = OpticalSystem.from_components(lens, Plane(z=float(z_image), name="image"))

cone = Rays.from_cone(5e-3, n_azimuthal=16, n_shells=4, voltage=V)
state = cone.state.repeat(3, 1)
state[:, 4] = torch.tensor([-1e-5, 0.0, 1e-5]).repeat_interleave(cone.num_rays)  # delta

tracer = RayTracer.from_models(
    system, Rays.from_state(state, voltage=V),
    solver=ODESolver.nonparaxial(5, IntegratorParams.RK4(dz=1e-5)),
)
fit = tracer.fit_aberrations(
    AberrationBasis.axial(5, chromatic=1), plane="image", rotation="larmor"
)
kappa = lorentz_factor(V) / (1 + V / (2 * REST_ENERGY_EV))  # from W05
m = abs(complex(M))
cs = float(fit["C30"]) / m
cc = abs(float(fit["C10_d1"])) / m / kappa
print(f"Cs = {cs * 1e3:.2f} mm, Cc = {cc * 1e3:.2f} mm")
```

which prints

```text
Cs = 1.92 mm, Cc = 1.88 mm
```

Its Scherzer focus is an underfocus of 75 nm, and the first zero of $\sin\chi$ is at 0.222 nm, as @eq_scherzer predicts.

(partial-coherence)=
## Partial Coherence

@eq_linear_image assumes that every electron has the same energy and arrives along the same direction.
Real electrons do not, and each spread averages the transfer over slightly different $\chi$.
Where $\chi$ changes quickly with the spread, the oscillations of $\sin\chi$ wash out.
In the quasi-coherent approximation, both effects appear as envelopes that multiply the CTF, $\sin\chi \to E_t E_s \sin\chi$ {cite:p}`10.1007/978-1-4419-6533-2`.

**Energy spread.**
Through chromatic aberration, an electron with the relative energy deviation $\delta$ is imaged with a different defocus.
In [W12](#fitting-chromatic) we fitted this directly, and the specimen-side defocus changes by $\kappa C_c\,\delta$, which is `C10_d1` divided by $|M|$, with $\kappa = \gamma/(1 + e\Phi_0/2mc^2)$ from [W05](#chromatic-aberration), 1.23 at 300 kV.
An energy spread with standard deviation $\sigma_E$ at the beam energy $E$ therefore spreads the focus by

:::{math}
:label: eq_focal_spread
\sigma_f = \kappa\, C_c\, \frac{\sigma_E}{E}.
:::

Averaging the defocus term $e^{-i\pi\lambda C_{10} k^2}$ over a Gaussian distribution of $C_{10}$ with this standard deviation gives the temporal envelope

:::{math}
:label: eq_temporal_envelope
E_t(k) = \exp\left[-\tfrac12\left(\pi\lambda\sigma_f k^2\right)^2\right].
:::

It falls to $e^{-2}$ at $k = \sqrt{2/\pi\lambda\sigma_f}$, which is usually called the **information limit**.
For a Schottky source with an energy spread of 0.7 eV (FWHM), our objective has $\sigma_f$ = 2.28 nm and an information limit of 0.084 nm, well beyond its point resolution.

**Illumination angles.**
A source of finite size lights the specimen from a small cone of directions, with standard deviation $\sigma_\theta$ ([W02](#spatial-coherence)).
Tilting the illumination by $\boldsymbol\theta$ moves the unscattered beam from $\mathbf{k} = 0$ to $\boldsymbol\theta/\lambda$, and changes the phase of the beam scattered to $\mathbf{k}$, relative to it, by about $\boldsymbol\theta\cdot\nabla_{\boldsymbol\alpha}\chi$.
Averaging over a Gaussian cone of tilts gives the spatial envelope

:::{math}
:label: eq_spatial_envelope
E_s(\mathbf{k}) = \exp\left[-\tfrac12\sigma_\theta^2\left|\nabla_{\boldsymbol\alpha}\chi\right|^2\right] = \exp\left[-\frac{|\Delta\mathbf{r}|^2}{2\ell_c^2}\right],
:::

where the second form uses @eq_ray_from_wavefront and @eq_chi_from_w.
Here $\Delta\mathbf{r} = \nabla_{\boldsymbol\alpha} W$ is how far the aberrations move the scattered beam in the image, and $\ell_c = \lambda/2\pi\sigma_\theta$ is the coherence length of @eq_visibility.
This is the [double slit](#double-slit) again, with the scattered and unscattered beams interfering like two slits a distance $|\Delta\mathbf{r}|$ apart, which stop interfering once that distance exceeds the coherence length.
With $\sigma_\theta$ = 0.1 mrad, $\ell_c$ = 3.1 nm, and at Scherzer focus the spatial envelope cuts the transfer off at 0.125 nm, before the energy spread does.

:::{figure} #fig-w13-ctf
:label: fig_w13_ctf
The CTF of the 300 kV objective at Scherzer focus (gray), its temporal envelope for a Schottky source (orange), its spatial envelope for an illumination spread of 0.1 mrad (violet), and the damped CTF (green).
:::

abTEM writes the same envelopes with its own parameters: `focal_spread` enters as $\exp[-(\pi\lambda\Delta k^2/2)^2]$ and `angular_spread` as $\exp[-(\theta/2)^2|\nabla_{\boldsymbol\alpha}\chi|^2]$.
They agree with @eq_temporal_envelope and @eq_spatial_envelope for $\Delta = \sqrt2\,\sigma_f$ and $\theta = \sqrt2\,\sigma_\theta$, so pass those when you use abTEM.

The widget shows the CTF and its envelopes along $k_x$, and the damped $\sin^2\chi$ over the whole diffraction plane, where the Thon rings appear.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/ctf-envelopes.html",
  cells: ["ctfEnvelopes", "readoutView"],
}
:::

:::{tip} Things to try
1. Start from Scherzer focus and turn it off. Change the defocus and watch the first zero and the number of Thon rings. Which defocus shows large details best?
2. Reduce the energy spread from 0.7 eV, a Schottky source, to 0.3 eV, a cold field emitter. How much does the information limit improve?
3. Make the illumination spread larger. Why does the spatial envelope cut harder at large defocus, while the temporal envelope does not?
4. Add astigmatism and find the angle of the long axis of the elliptical rings. How does it relate to $\phi_{12}$?
5. Set $C_{30}$ to a few micrometers, as after correction. Where is Scherzer focus now, and what limits the resolution?
:::

By [reciprocity](#reciprocity), a bright-field STEM image recorded with a small detector on the axis has the same CTF, with the detector's acceptance angle taking the role of the illumination spread, and the probe-forming aperture that of the objective aperture.

> A perfect microscope shows no contrast from a weak phase object, but aberrations turn its phase into contrast through $\sin\chi$, Scherzer focus keeps that contrast one-signed out to $0.64\,C_{30}^{1/4}\lambda^{3/4}$, and the energy spread and the illumination angles damp it beyond.
