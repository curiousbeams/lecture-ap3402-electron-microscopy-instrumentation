---
title: The Size of a Focused Probe
short_title: Probe Size
label: w07-probe-size
numbering:
  enumerator: W07.%s
---

SEMs, STEMs, electron-beam lithography (EBL) systems, and focused electron-beam induced deposition (FEBID) tools all focus the electrons from a source into a small spot on a target, the probe. 
The size of this probe and the current in it control the performance of these tools.
The probe size depends on the brightness and energy spread of the source ([W02](#w02-electron-sources)), the demagnification of the lens system ([W04](#transfer-matrix)), and the aberrations of the final lens ([W05](#w05-spherical-aberration) and [W06](#w06-lens-properties)).
This page works out how they combine into an effective probe size, and the [next page](#w07-probe-current) how much current a probe of a given size can carry.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the four FW50 contributions to the size of a probe from the properties of the source and the final lens.
2. Calculate the size of a probe from its contributions with the rule of Barth and Kruit.
3. Determine the half-angle that gives the smallest probe at a given current.
4. Explain why the FW50 describes an aberrated probe better than the FWHM.
:::

(probe-column)=
## A Probe-Forming Column

A probe-forming column has three main parts.

- **The source**, with its reduced brightness $B_r$, virtual source size $d_v$, and the energy spread $\Delta E$ of its electrons.
- **The condenser lenses**, which image the source onto the target with a magnification $M$. Changing their strength changes $M$ and, at a fixed angle, the current.
- **The final objective lens**, with an aperture that limits the half-angle $\alpha$ of the beam at the target. Its aberration coefficients $C_s$ and $C_c$, referred to the target side, set the blur.

In the [electron-column widget](#microscope-types) we can build such a column and follow the rays through it.
Here we only need the properties of the source, $M$ and $\alpha$, and the $C_s$ and $C_c$ coefficients.

(fw50)=
## Definitions of Probe Size

A probe has no sharp edge, since the current density falls off with the distance from the center, in a distribution called the [point spread function](wiki:Point_spread_function).
For a Gaussian distribution, the full width at half maximum (FWHM) is a fine measure of size, but many probes are far from Gaussian.
A probe limited by spherical aberration can have a bright core on a broad halo, so that its FWHM is small but contains almost none of the current.
We therefore use the **FW50**, the diameter of the circle that contains half of the current, which for a Gaussian probe equals the FWHM.

(probe-contributions)=
## Contributions to the Probe Size

The probe is the image of the source, blurred by diffraction and by the aberrations of the lens, and each of these contributes an FW50 diameter.

**The source image.**
The source is imaged with magnification $M$ to a size $d_I = M d_v$.
Rather than tracking $M$, we can use the conservation of brightness, by which a probe of diameter $d_I$ and half-angle $\alpha$ carries the current $I = (\pi^2/4) B_r \hat\Phi d_I^2\alpha^2$ @eq_probe_current, so

:::{math}
:label: eq_source_image
d_I = \frac{2}{\pi}\sqrt{\frac{I}{B_r\hat\Phi}}\,\frac{1}{\alpha},
:::

with $\hat\Phi$ the relativistic beam potential at the target.
At a given current, a larger angle allows a smaller source image, and this is the only contribution that involves current.

**Diffraction.**
An aperture of half-angle $\alpha$ focuses a wave into an [Airy pattern](wiki:Airy_disk).
Its first dark ring has a diameter of $1.22\lambda/\alpha$, but half of the current lies within

:::{math}
:label: eq_diffraction_fw50
d_A = 0.54\,\frac{\lambda}{\alpha}.
:::

**Spherical aberration.**
In [W05](#through-focus) we found that the narrowest cross-section of a spherically aberrated bundle, the disk of least confusion, has a diameter of $0.5\, C_s\alpha^3$, set by the outermost rays.
Half of the current fits into a much smaller circle:

:::{math}
:label: eq_spherical_fw50
d_S = 0.18\, C_s\alpha^3.
:::

**Chromatic aberration.**
Electrons with less energy are focused closer to the lens, and for an energy distribution whose FW50 width is $\Delta E$, at beam energy $E = eV$,

:::{math}
:label: eq_chromatic_fw50
d_C = 0.6\, C_c\, \frac{\Delta E}{E}\, \alpha.
:::

For a Gaussian energy distribution, the FWHM is 1.75 times its FW50, and the prefactor becomes 0.34 if $\Delta E$ is the FWHM.
At high voltage, $\Delta E/E$ should be read as $\Delta\hat\Phi/\hat\Phi = \kappa\,\Delta E/E$, which is slightly larger ([W05](#chromatic-aberration)).

The prefactors 0.18 and 0.6 come from the ray picture, so we can check them with `em-ray-tracer`.
@fig_w07_fw50_trace shows a cone of rays, filled uniformly so that every ray carries the same current, focused by a Glaser lens.
For spherical aberration, the smallest FW50 is $0.177\, C_s\alpha^3$, found $0.375\, C_s\alpha^2$ before the Gaussian image, while the full width of the bundle is smallest, $0.50\, C_s\alpha^3$, at $0.75\, C_s\alpha^2$, the [disk of least confusion](#through-focus).
For chromatic aberration with a Gaussian energy spread, the smallest FW50 is $0.600\, C_c\alpha\,\Delta E/E$.

:::{figure} #fig-w07-fw50-trace
:label: fig_w07_fw50_trace
Size of a uniformly filled cone of rays focused by a Glaser lens and traced with `em-ray-tracer`, against the defocus from the Gaussian image.
Left: spherical aberration only, as the FW50 and the full diameter.
Right: chromatic aberration only, for a Gaussian energy distribution.
The dotted lines are 0.18, 0.5, and 0.6.
:::

The corners in the left panel are not a sampling artifact, since the traced FW50 matches that of an ideal uniformly filled cone, $r = C_s\alpha^3(\rho^3 + D\rho)$, to within $5\times10^{-4}\, C_s\alpha^3$, with $\rho$ the fraction of the aperture angle and $D$ the defocus in units of $C_s\alpha^2$.
The full width has its corner where the outermost ray and the caustic set the same radius, at the disk of least confusion, and the FW50 has corners where the circle that holds half of the current passes through the outermost ray, at $-0.81\, C_s\alpha^2$, and through the caustic, at its minimum.
Diffraction rounds these corners in a real probe.

(barth-kruit)=
## Adding the Contributions

If all four distributions were Gaussian, their FW50 diameters would add in quadrature, but they are not, and there is no exact rule.
Barth and Kruit (*Optik* **101**, 101, 1996) computed the probe size including the wave optics of diffraction and spherical aberration at the best focus, the convolution with the source image, and the spread over energies, for a wide range of parameters.
The rule that fits their results best is

:::{math}
:label: eq_barth_kruit
d_p = \left[\left(\left(d_A^4 + d_S^4\right)^{1.3/4} + d_I^{1.3}\right)^{2/1.3} + d_C^2\right]^{1/2}.
:::

Diffraction and spherical aberration combine first, with a fourth-power rule, because both are part of the same wave and partly compensate at the best focus.
The source image is then added with a 1.3-power rule, and chromatic aberration last, in quadrature.
Because every exponent is larger than one, the total is always smaller than the plain sum of the contributions.

(optimum-angle)=
## The Optimum Angle

At a fixed current, the source image and diffraction shrink as the angle grows, as $1/\alpha$, while the aberrations grow, as $\alpha$ and $\alpha^3$, so there is a best angle.
@fig_w07_contributions shows the contributions for a Schottky source in a 30 kV SEM, with 50 pA in the probe and an objective with $C_s = C_c$ = 5 mm.
The smallest probe is 0.84 nm, at $\alpha$ = 7.6 mrad, where all four contributions are between 0.34 and 0.50 nm.
This is typical, since at the best angle the contributions that fall with $\alpha$ are balanced against those that grow.

:::{figure} #fig-w07-contributions
:label: fig_w07_contributions
FW50 contributions to the size of a 50 pA probe in a 30 kV SEM ($B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, $\Delta E$ = 0.5 eV, $C_s = C_c$ = 5 mm), and their sum by @eq_barth_kruit, against the half-angle at the probe.
:::

The physical aperture that sets $\alpha$ has fixed sizes, so in practice $\alpha$ can only take a few values.
Changing the current at a fixed angle means changing the condenser lenses, and so $M$.

(probe-widget)=
## Interactive Probe Size

The widget below evaluates @eq_barth_kruit for a given source, beam voltage, probe current, $C_s$, and $C_c$.
The left panel shows the contributions against the angle, as in @fig_w07_contributions, and the right panel the current against the probe size at the best angle, which is the subject of the [next page](#w07-probe-current).

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/probe-size.html",
  cells: ["probeSize", "readoutView"],
}
:::

:::{tip} Things to try
1. Start from the 30 kV Schottky SEM and lower the voltage to 1 kV. Which contribution dominates, and how large is the probe now?
2. At 1 kV, switch the source to a cold field emitter. Its brightness is ten times higher and its energy spread smaller. Which of the two matters more for the smallest probe?
3. Halve $C_s$, then halve $C_c$ instead. At 30 kV, which one helps? At 1 kV?
4. Raise the current by a factor of a hundred. How do the best angle and the dominant contributions change?
:::

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w07-probe-size.ipynb).
:::
