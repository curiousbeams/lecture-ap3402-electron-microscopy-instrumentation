---
title: Electrostatic & Magnetic Round Lenses
short_title: Round Lenses
label: w03-round-lenses
numbering:
  enumerator: W03.%s
  equation:
    start: 11
  figure:
    start: 3
---

The [previous page](#w03-laplace-expansion) gave the field near the axis of a round lens.
This page shows how [electrostatic](wiki:Electrostatic_lens) and [magnetic lenses](wiki:Magnetic_lens) use that field to focus a beam, and compares the two kinds.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Explain why round electrodes focus a beam while deflector plates cannot.
2. Explain how a magnetic lens focuses through the rotation of the electrons in its field.
3. Calculate the focal length and the image rotation of a magnetic lens with Busch's thin-lens formula.
4. Compare electrostatic and magnetic lenses in terms of their strength, aberrations, and miniaturization.
:::

(round-lenses)=
## The Ideal Lens

An ideal [thin lens](wiki:Thin_lens) bends every ray toward the axis by an angle proportional to its distance from the axis:

:::{math}
:label: eq_thin_lens_kick
\Delta r' = r'_\text{out} - r'_\text{in} = -\frac{r}{f},
:::

where $r$ is the height at which the ray crosses the lens, $r' = dr/dz$ its slope, and $f$ the focal length.
All rays entering parallel to the axis then cross it at the same distance $f$ behind the lens, and an object at distance $v$ in front of the lens is imaged at distance $b$ behind it, with

:::{math}
:label: eq_lens_equation
\frac{1}{v} + \frac{1}{b} = \frac{1}{f}, \qquad M = -\frac{b}{v},
:::

where $M$ is the lateral magnification.
An electron is deflected by the [Lorentz force](wiki:Lorentz_force), $\mathbf{F} = -e\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right)$.
Focusing therefore requires an $\mathbf{E}$ or $\mathbf{B}$ for which the force is directed toward the axis and grows linearly with $r$, for rays at every azimuth.

(electrostatic-lenses)=
## Electrostatic Lenses

### Deflection Between Plates

A pair of parallel plates with a field $E$ between them, over a length $L$, deflects an electron of beam potential $\Phi_0$ by the small angle

:::{math}
:label: eq_deflector_angle
\alpha = \frac{E L}{2 \Phi_0},
:::

which you will derive in the assignment.
The deflection is the same for every ray, independent of where it enters, so a pair of plates steers the beam but cannot focus it.
Adding more plates around the axis does not help much either, because we need a force that is radial, rotationally symmetric, and linear in $r$.

### Focusing by Round Electrodes

In [](#analytical-expansion) we found that near the axis of any round electrode arrangement, the radial field is $E_r = \tfrac{r}{2}\varphi''(z)$.
It is linear in $r$ and the same at every azimuth, as @eq_thin_lens_kick requires.

However, $E_r$ is only non-zero where $\varphi''(z) \neq 0$, so the axial potential must change along the axis.
By Gauss's law, a field that converges radially somewhere must be accompanied by a change of $E_z$.

> A round electrostatic lens always accelerates or decelerates an electron beam, and conversely every acceleration or deceleration acts as a lens.

(classic-geometries)=
### Electrode Geometries

@fig_w03_electrodes shows the three basic geometries, with their equipotentials and paraxial rays computed with the ring-charge solver of [](#boundary-elements).

:::{figure} ../figures/w03_electrode_geometries.svg
:label: fig_w03_electrodes
Equipotentials (orange) and paraxial rays (green) of three electrostatic lenses (gray).
Top: a single aperture followed by an accelerating field up to a mesh.
Middle: an immersion lens with $\Phi_2 = 6\,\Phi_1$.
Bottom: a decelerating einzel lens with $\Phi_2 = 0.15\,\Phi_1$.
:::

**Single-aperture lens.**
A plate with a round hole, with field $E_1$ on one side and $E_2$ on the other, is a thin lens with the focal length found by Davisson and Calbick in 1932 [@10.1103/PhysRev.42.580],

:::{math}
:label: eq_davisson_calbick
f = \frac{4 \Phi}{E_1 - E_2},
:::

where $E_1$ and $E_2$ are the axial fields $E_z$ before and after the plate, and $\Phi$ is the potential of the plate relative to the cathode.
For example, an electrode at $\Phi$ = 1 kV with a field of 1 kV/mm on one side and none on the other has a focal length of 4 mm.
The lens converges if the field accelerates the beam after the plate, as in @fig_w03_electrodes, and diverges if it accelerates the beam before the plate, as at the anode of an electron gun.

**Immersion lens.**
Two coaxial tubes or apertures at different potentials, so that the beam leaves with a different energy than it entered with.
The two-tube lens is one of the few geometries for which the potential is known exactly.

**Einzel (unipotential) lens.**
Three electrodes, with the two outer ones at the same potential and the middle one at a different potential, as in @fig_w03_einzel, so the beam leaves with the energy it entered with.
The middle electrode can be more negative (decelerating mode) or more positive (accelerating mode) than the outer ones, and in both cases the lens converges, because an electrostatic lens between two field-free regions is always a positive lens ([](#paraxial-always-positive)).

A convenient analytical model of the einzel lens is Schiske's potential,

:::{math}
:label: eq_schiske
\varphi(z) = \Phi_0 \left( 1 - \frac{k^2}{1 + z^2/a^2} \right),
:::

with $\Phi_0$ the potential outside the lens, $a$ the half-width of the field, and $k^2 < 1$ setting how deeply the potential dips (@fig_w03_schiske).

:::{figure} ../figures/w03_schiske_field.svg
:label: fig_w03_schiske
Schiske's model of the axial potential of an einzel lens, @eq_schiske, for three depths $k^2$, with the half-width $a$ at which the dip is half as deep.
:::

### Aberrations of Electrostatic Lenses

We compare lenses by their aberrations, chiefly the spherical aberration coefficient $C_s$ and the chromatic aberration coefficient $C_c$ (defined in [](#w05-spherical-aberration)).
For an einzel lens with a focal length of a few times the electrode spacing $d$, the course reader compares three electrode shapes adjusted to the same $f/d = 2.5$, listed in @table_einzel_shapes.

:::{table}
:label: table_einzel_shapes
:align: center

| electrode shape | $\varphi_2/\varphi_1$ | $C_s/d$ | $C_c/d$ |
|:--:|:--:|:--:|:--:|
| A | 5 | 11.9 | 2.1 |
| B | 3.7 | 66.7 | 2.6 |
| C | 4.1 | 24.0 | 2.4 |

Aberrations of einzel lenses with three electrode shapes, all with $f/d = 2.5$, from the course reader.
:::

Here $\varphi_2/\varphi_1$ is the ratio of the middle to outer electrode potentials.
The same focal length can come with very different aberrations, and much of lens design is about keeping $C_s$ and $C_c$ small.
The best electrostatic lenses have $C_s$ of several focal lengths, which is one reason most lenses in electron microscopes are magnetic.

(magnetic-lenses)=
## Magnetic Lenses

### An Electron in a Uniform Field

An electron moving perpendicular to a uniform field $B$ circles at the [cyclotron frequency](wiki:Cyclotron_motion) $\omega_c = eB/m$ with radius $r_c = mv_\perp/(eB)$.
With a forward velocity $v_z$ added, it follows a helix and returns to the axis after one period $2\pi m/(eB)$, a distance $2\pi m v_z/(eB)$ downstream.
Every electron leaving an on-axis point returns to the axis at the same place, whatever its angle (@fig_w03_uniform_field), so a long uniform field forms an image with unit magnification.

:::{figure} ../figures/w03_uniform_field.svg
:label: fig_w03_uniform_field
Electrons that leave an on-axis point at the same angle to a uniform field $B$, in five directions.
Seen along $z$ (right), each circles through the axis, and all return to it after every cyclotron period, a distance $2\pi m v_z/eB$ apart.
:::

### Coils and Pole Pieces

A coil alone gives a weak and spread-out field, so real lenses enclose the coil in iron, which guides the flux to a narrow gap of width $S$ between two pole pieces.
By [Ampère's law](wiki:Ampère's_circuital_law), $\oint \mathbf{H}\cdot d\mathbf{l} = NI$, and since $H$ is small in the iron, nearly all of the excitation $NI$ drops across the gap:

$$
B_\text{gap} \approx \frac{\mu_0 N I}{S}.
$$

The field leaks out of the gap into the bore and has a bell-shaped axial profile (@fig_w03_magnetic_lens), which we model with Glaser's field,

:::{math}
:label: eq_glaser
B(z) = \frac{B_0}{1 + z^2/a^2},
:::

with $B_0$ the peak field and $a$ the half-width at half maximum.
Iron [saturates](wiki:Saturation_(magnetic)) at about 2 T, which limits $B_0$.

:::{figure} ../figures/w03_magnetic_lens.svg
:label: fig_w03_magnetic_lens
Top: half a cross-section of a magnetic lens, with the coil (orange) in an iron yoke (gray) whose pole pieces leave a gap $S$ at the bore of radius $R$, and field lines (blue) computed for ideal iron.
Bottom: Glaser's model of the axial field, @eq_glaser, with the half-width $a$ of the computed field.
:::

(magnetic-focusing)=
### Focusing in a Magnetic Lens

An electron that enters the lens parallel to the axis at height $r_0$ first crosses the fringe field, where $B_r = -\tfrac{r}{2}B'(z)$ by @eq_near_axis_magnetic.
The force $-e\,\mathbf{v}\times\mathbf{B}$ from $v_z$ and $B_r$ is azimuthal, so the electron starts to rotate about the axis.
Once it rotates, the force from its azimuthal velocity and $B_z$ points toward the axis.
The radial force is therefore second order in the field, which is why a magnetic lens focuses whatever the sign of $B$.

In a frame that rotates about the axis with the electron, the paraxial ray equation reads

:::{math}
:label: eq_paraxial_magnetic_preview
r''(z) + \frac{\eta^2 B^2(z)}{4\hat\Phi_0}\, r(z) = 0,
\qquad \eta = \sqrt{\frac{e}{2m}},
:::

where $\hat\Phi_0 = \Phi_0 \left(1 + e\Phi_0/2mc^2\right)$ is the relativistically corrected beam potential, which at 200 kV is 20% larger than $\Phi_0$.
For a weak lens the ray height barely changes inside the field, and integrating @eq_paraxial_magnetic_preview once gives the change of slope, which by @eq_thin_lens_kick is $-r/f$.
This is the thin-lens formula of [Busch](wiki:Hans_Busch),

:::{math}
:label: eq_busch
\frac{1}{f} = \frac{\eta^2}{4\hat\Phi_0} \int_{-\infty}^{\infty} B^2(z)\, dz.
:::

The frame turns at the [Larmor frequency](wiki:Larmor_precession), half the cyclotron frequency, and the angle through which it turns in the lens is the **Larmor rotation** of the image,

:::{math}
:label: eq_larmor_angle_preview
\theta = \frac{\eta}{2\sqrt{\hat\Phi_0}} \int_{-\infty}^{\infty} B(z)\, dz.
:::

For the Glaser field both integrals are elementary, and the lens has one dimensionless strength,

$$
k^2 = \frac{\eta^2 B_0^2 a^2}{4 \hat\Phi_0}, \qquad \frac{1}{f} = \frac{\pi k^2}{2a}, \qquad \theta = \pi k.
$$

Let's check these predictions against `em-ray-tracer`, which integrates the full paraxial equation through the field:

```{code} python
from em_ray_tracer import OpticalSystem, RoundFieldLens

lens = RoundFieldLens.glaser(B0=1.65, a=2e-3, z=0.0)  # T, m
system = OpticalSystem.from_components(lens)
system.focal_length(voltage=200e3)                    # complex: |f| e^(i theta)
system.larmor_angle(lens.z_start, lens.z_end, voltage=200e3)
```

:::{figure} #fig-w03-glaser-focal-length
:label: fig_w03_glaser_focal_length
Top: the ray that enters a Glaser field (gray) parallel to the axis, for three strengths, traced with `em-ray-tracer` in the rotating frame.
Bottom: focal length against $k^2$ from Busch's formula (dashed), the exact solution (line), and `em-ray-tracer` (dots), and image rotation against $k$.
:::

For weak lenses ($k^2 \lesssim 0.1$) all three agree, but for stronger lenses Busch's formula underestimates the focal length, because the ray height changes inside the field (top of @fig_w03_glaser_focal_length) and the thin-lens assumption fails.
Beyond $k^2 \approx 1$, the focal length grows again, because the ray crosses the axis inside the field, and the rest of the field bends it back toward the axis, so that it leaves the lens at a smaller angle.
The traced rotation is slightly below $\pi k$, because `em-ray-tracer` cuts off the slowly decaying tails of the Glaser field.

### Advantages of Magnetic Lenses

- **Strength.** Focusing a beam of 100 keV or more electrostatically needs fields close to vacuum breakdown, around 10 kV/mm, across centimeters. A magnetic lens of the same strength needs only a modest coil current.
- **Aberrations.** For the same focal length, magnetic lenses reach smaller $C_s$ and $C_c$ than electrostatic ones. A good objective lens has $C_s \approx 1$ mm.
- **No high voltage near the beam.** The excitation is a current outside the vacuum, and the beam energy does not change.

Magnetic lenses do not scale down well, because shrinking a lens by a factor $s$ at a fixed peak field needs $NI \propto s$, so the current density in the coil grows as $1/s$ and the coil overheats.
Electrostatic lenses scale the other way, which is why miniaturized and multi-beam columns are built with electrostatic lenses ([](#w15-scaling)).

(lens-widget)=
## Interactive Paraxial Rays

The widget integrates the paraxial equation through a Schiske (electrostatic) or Glaser (magnetic) field, and marks where the rays cross.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/paraxial-rays.html",
  cells: ["paraxialRays", "readoutView"],
}
:::

Things to try:

1. **Strengthen the Glaser lens** by raising $B_0$. The focal plane moves toward the lens, and the thin-lens estimate drifts away from the traced focus, as in @fig_w03_glaser_focal_length.
2. **Narrow the field** at a fixed $B_0$. Is the lens stronger or weaker? Compare with Busch's formula, in which $\int B^2\,dz \propto B_0^2 a$.
3. **Switch to the Schiske lens** and vary $k$. The potential dips more deeply, the electrons slow down more, and the lens strengthens quickly as $k \to 1$.
4. **Move the object plane** toward the lens until the image jumps to the other side. Where is the object then, relative to the focal plane?

:::{tip} Notebook
The figure on this page is made in [](../notebooks/w03-round-lenses.ipynb).
:::
