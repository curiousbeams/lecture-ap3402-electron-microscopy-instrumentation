---
title: Coherence
label: w02-coherence
numbering:
  enumerator: W02.%s
  equation:
    start: 4
  figure:
    start: 2
---

A TEM forms its images by interference between the unscattered wave and the waves scattered by the specimen ([W13](#w13-contrast-transfer)).
This interference is only observable if the waves have a fixed phase relation, which is called [coherence](wiki:Coherence_(physics)).
This page relates the coherence of an electron beam to the size of its source and to its brightness.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the visibility of double-slit fringes from the angular spread of the illumination.
2. Determine the transverse coherence length and the reduced brightness of a beam from a measured double-slit pattern.
3. Calculate the coherent current of a source from its reduced brightness.
4. Explain how an electron biprism produces interference fringes.
:::

(double-slit)=
## Young's Experiment with Electrons

A [double slit](wiki:Double-slit_experiment) shows the wave nature of electrons directly.
Jönsson first did the experiment in 1961, with micrometer-sized slits in a dedicated apparatus {cite:p}`10.1007/BF01342460`.
In 2008, Frabboni, Gazzadi, and Pozzi repeated it in a TEM at 200 kV, with two slits 83 nm wide and 420 nm apart, milled with a focused ion beam in a gold film {cite:p}`10.1063/1.2962987`.

For two slits of width $a$, a distance $d$ apart, illuminated by a plane wave of wavelength $\lambda$, the far-field intensity at a small angle $\theta$ is

:::{math}
:label: eq_two_slits
I(\theta) = I_0 \left(\frac{\sin\beta}{\beta}\right)^2 \left[1 + V \cos\left(\frac{2\pi d\, \theta}{\lambda}\right)\right], \qquad \beta = \frac{\pi a\, \theta}{\lambda}.
:::

The first factor is the diffraction pattern of a single slit, and the cosine gives the interference fringes, with an angular period $\lambda/d$.
At 200 kV, $\lambda = 2.51$ pm, so the fringes of the 420 nm slits are 6 µrad apart.
The **visibility**

$$
V = \frac{I_\text{max} - I_\text{min}}{I_\text{max} + I_\text{min}}
$$

measures the contrast of the fringes.
For a perfect plane wave, $V = 1$, and the intensity drops to zero between the fringes, but in practice electron fringes fall short of that.

(spatial-coherence)=
## Spatial Coherence

The reason is that the slits are not illuminated by one plane wave.
Each point of the source sends its own spherical wave, and waves from different points have no fixed phase relation.
Unlike the photons of a laser, different electrons are never coherent with each other, so each electron interferes only with itself, and the pattern is the sum of the intensities of the patterns from all source points.

Let's take two source points whose waves reach the slits at directions that differ by a small angle $\delta$.
Each produces the fringes of @eq_two_slits, but the second pattern is shifted by $\delta$.
When the shift is half a fringe, $\delta = \lambda/2d$, the maxima of one fall on the minima of the other, and the fringes disappear.

For a Gaussian distribution of directions with rms width $\sigma$, the total pattern is the coherent one convolved with that Gaussian.
The envelope is much wider than $\sigma$ and barely changes, while the fringes are washed out, to a visibility

:::{math}
:label: eq_visibility
V = \exp\left(-\frac{2\pi^2 \sigma^2 d^2}{\lambda^2}\right) = \exp\left(-\frac{d^2}{2\ell_c^2}\right), \qquad \ell_c = \frac{\lambda}{2\pi\sigma}.
:::

@eq_visibility defines the **transverse coherence length** $\ell_c$ as the distance over which two points in the beam can still interfere.
Slits much closer together than $\ell_c$ give clear fringes, and slits much further apart give none.

:::{figure} #fig-w02-visibility
:label: fig_w02_visibility
Left: the double-slit pattern of @eq_two_slits for the slits of Frabboni et al. at 200 kV, for three rms illumination angles $\sigma$.
Right: the visibility of @eq_visibility against the slit distance in units of the coherence length.
:::

Coherence is therefore set by the range of angles at which the illumination arrives, which depends on the size of the source as seen from the specimen.
More generally, the degree of coherence between two points a distance $x$ apart is the Fourier transform of the angular distribution of the illumination, a result known as the [van Cittert–Zernike theorem](wiki:Van_Cittert–Zernike_theorem), which for a Gaussian distribution gives @eq_visibility.
For illumination from a uniform disk of semi-angle $\theta_c$, it is the amplitude of the [Airy pattern](wiki:Airy_disk), $2J_1(v)/v$ with $v = 2\pi\theta_c x/\lambda$, which has fallen by 12% at $x = \lambda/(2\pi\theta_c)$ and reaches zero at $x = 0.61\lambda/\theta_c$.

> Spatial coherence is set by the angular spread of the illumination, not by the source alone, so an electron beam can be made more coherent by spreading it over a larger area or by cutting it with an aperture, at the cost of current density.

(coherent-current)=
### Coherence and Brightness

To estimate how much current a beam can carry and still be coherent, let's take a disk of radius $\ell_c$ as the coherent area and a cone of half-angle $\sigma$ as the solid angle.
By @eq_brightness, the current through that area is

:::{math}
:label: eq_coherent_current
I_c = B\, \pi\ell_c^2\, \pi\sigma^2 = \frac{B\lambda^2}{4} = \frac{h^2}{8me}\, B_r,
:::

where we used $B = B_r \hat\Phi$ and $\lambda^2 = h^2/(2me\hat\Phi)$, so the accelerating voltage drops out.
With $h^2/8me = 3.8 \times 10^{-19}~\mathrm{V\,m^2}$, a Schottky source with $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$ can deliver about 40 pA of coherent current, and a cold field emitter ten times more.
The prefactor depends on how exactly we define the coherent area, but in every definition the coherent current is fixed by the reduced brightness.
The same bound limits the current in a diffraction-limited probe ([](#current-i-lambda)).

(temporal-coherence)=
### Temporal Coherence

Electrons with slightly different energies have slightly different wavelengths, and their fringes have slightly different spacings.
Two waves that travel paths differing by many wavelengths therefore lose their phase relation.
The length over which this happens, the longitudinal or temporal coherence length, is $\ell_t = \lambda^2/\Delta\lambda$.
Non-relativistically, $\Delta\lambda/\lambda = \Delta E/2E$, so $\ell_t = 2\lambda E/\Delta E$.
At 200 kV with $\Delta E = 0.7$ eV, $\ell_t \approx 1.4$ µm, far longer than the path differences in a double slit or a microscope, so we are rarely limited by the longitudinal coherence length.
The energy spread still limits the resolution of a microscope, through the chromatic aberration of its lenses ([](#partial-coherence)).

(biprism)=
## The Electron Biprism

The electron version of an interferometer is the biprism, introduced by Möllenstedt and Düker {cite:p}`10.1007/BF01326780`, a thin wire a fraction of a micrometer across, at a positive potential between two grounded electrodes.
Electrons passing on either side of the wire are deflected toward it by a small angle $\alpha$, proportional to the wire voltage, so the two halves of the beam overlap below it.

:::{figure} #fig-w02-biprism
:label: fig_w02_biprism
Rays from a point source through a biprism, traced with `em-ray-tracer`, with the angles exaggerated.
Rays passing left of the wire are deflected to the right, and vice versa.
Extended backward (dotted), each half of the beam appears to come from its own virtual source, and the two halves overlap at the detector.
:::

Seen from below, the two halves of the beam come from two virtual sources, a distance $2a\,\alpha$ apart for a source a distance $a$ above the wire (@fig_w02_biprism).
They act like the two slits of Young's experiment and produce fringes in the overlap region, with a spacing $\lambda (a + b) / 2a\,\alpha$ at a detector a distance $b$ below the wire.
Raising the wire voltage widens the overlap region and narrows the fringes, so the number of fringes grows as $\alpha^2$.
Tonomura and coworkers used a biprism to show that the fringes build up one electron at a time {cite:p}`10.1119/1.16104`.
Off-axis [electron holography](wiki:Electron_holography) uses a biprism in the same way to measure the phase of the electron wave.

(interference-widget)=
## Interactive Interferometers

The widget below simulates both interferometers, for a source with a Gaussian spread of illumination angles, and counts the electrons as they arrive at the detector.
In biprism mode, the source sits 0.1 m above the wire and the detector 0.3 m below it.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/electron-interference.html",
  cells: ["electronInterference", "readoutView"],
}
:::

:::{tip} Things to try
1. Start from the slits of Frabboni et al. and raise the illumination angle until the fringes disappear. Compare the slit distance with the coherence length in the readout at that point.
2. Lower the number of electrons to a few tens. Each electron lands at a single point, and only the accumulation of many shows the fringes.
3. Raise the voltage at a fixed illumination angle. The wavelength shrinks, and so do the fringe spacing and the coherence length. What happens to the visibility?
4. Switch to the biprism and raise the deflection. The overlap widens and the fringes narrow, so their number grows quickly, but the visibility drops. Find the largest number of fringes you can see with a visibility above 0.5.
:::


:::{tip} Notebook
The figures on this page are made in [](../notebooks/w02-sources-coherence.ipynb).
:::
