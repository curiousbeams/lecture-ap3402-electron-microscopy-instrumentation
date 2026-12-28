---
title: Off-Axial Aberrations
short_title: Off-Axial Aberrations
label: w11-off-axial-aberrations
numbering:
  enumerator: W11.%s
---

So far, every aberration we met was axial, blurring the image of a point on the axis in the same way for every point near it.
Aberrations that are the same across the field like this are called isoplanatic.
A TEM images a whole field of view, an SEM scans its probe away from the axis, and a multi-beam SEM sends dozens of beams through its objective side by side.
Points away from the axis are imaged with further aberrations, which grow with their distance from the axis.
This page shows where these off-axial aberrations come from and what they look like, and the [next page](#w11-fitting-field-aberrations) computes them for a real lens with `em-ray-tracer`.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the four off-axial third-order aberrations by expanding spherical aberration around an off-axis chief ray.
2. Identify the five third-order aberrations of a round lens from their spot patterns.
3. Explain how a magnetic lens produces anisotropic aberrations.
4. Convert off-axial aberration coefficients between the notation of the course and that of the slides.
:::

(shifted-spherical)=
## Spherical Aberration Seen from Off the Axis

Let's start from a lens that has only spherical aberration for rays through its center.
Write its third-order error at the image, for a ray that leaves the object with complex slope $\alpha$, as $\Delta w = C_s|\alpha|^2\alpha$.
A bundle of rays from an object point off the axis is centered on a chief ray with slope $\alpha_c$, which grows with the distance of the point from the axis, and the rays in the bundle have slopes $\alpha = \alpha_c + \alpha_a$ around it.
Expanding the error in powers of $\alpha_a$ gives

:::{math}
:label: eq_shifted_spherical
\frac{\Delta w}{C_s} =
\underbrace{|\alpha_a|^2\alpha_a}_{\text{spherical}}
+ \underbrace{2|\alpha_a|^2\alpha_c + \alpha_a^2\bar\alpha_c}_{\text{coma}}
+ \underbrace{2|\alpha_c|^2\alpha_a}_{\text{field curvature}}
+ \underbrace{\alpha_c^2\bar\alpha_a}_{\text{astigmatism}}
+ \underbrace{|\alpha_c|^2\alpha_c}_{\text{distortion}}.
:::

The axial spherical aberration is still there, and four new terms appear, each with its own dependence on the aperture ($\alpha_a$) and on the field ($\alpha_c$), which together are the off-axial aberrations of third order.
A real lens has them for more reasons than this one, so each gets its own coefficient, but the structure stays the same.

(five-aberrations)=
## The Five Third-Order Aberrations

`em-ray-tracer` describes a round lens by the object position $w = x + iy$ and the object-side slope $\omega = x' + iy'$ of each ray, and writes its third-order error at the image as

:::{math}
:label: eq_seidel_deviation
\begin{aligned}
\Delta w = {} & C_{30}|\omega|^2\omega + 2c_\mathrm{coma}|\omega|^2 w + \bar c_\mathrm{coma}\,\omega^2\bar w \\
& + c_\mathrm{ast}\,\bar\omega w^2 + c_\mathrm{curv}|w|^2\omega + c_\mathrm{dist}|w|^2 w .
\end{aligned}
:::

These are the only third-order terms that rotational symmetry allows, since turning both $w$ and $\omega$ by an angle must turn $\Delta w$ by the same angle.
@fig_w11_patterns shows the pattern each makes for an object point on the $x$ axis.

- **Spherical aberration** blurs every point the same way, into a round disc.
- **[Coma](wiki:Coma_(optics))** grows linearly with the distance from the axis. Each cone of rays becomes a circle of radius $|c_\mathrm{coma}||\omega|^2|w|$, displaced from the image point by twice its radius, so the circles of all cones fill a comet with a 60° tail pointing away from the axis.
- **[Astigmatism](wiki:Astigmatism_(optical_systems))** grows as the square of the distance. At the image plane it maps each cone of rays onto a circle, traversed the other way round, but it focuses the rays in the radial and in the tangential direction at different distances, into two short lines at right angles.
- **[Field curvature](wiki:Petzval_field_curvature)** also grows as the square of the distance. It is a defocus that depends on $|w|^2$, so the sharp image lies on a curved surface instead of a plane.
- **[Distortion](wiki:Distortion_(optics))** grows as the cube of the distance. It does not blur at all, but moves each image point, so that a square grid is imaged with its lines bent outward (pincushion) or inward (barrel).

A lens free of spherical aberration and coma is called [aplanatic](wiki:Aplanatic_lens).
Its remaining off-axial aberrations grow at least as the square of the distance from the axis, so its image stays sharp over a wider field.

:::{figure} #fig-w11-patterns
:label: fig_w11_patterns
The five third-order aberrations for an object point on the $x$ axis, from three cones of rays (blue, green, orange from the inside out).
Astigmatism is drawn for the outer cone at three focus settings, showing its two line foci.
Distortion is drawn on a grid of object points (gray), whose images it moves (orange).
:::

(anisotropic-aberrations)=
## Anisotropic Aberrations

In a magnetic lens, the electrons spiral around the axis, and the image is rotated.
The coefficients of coma, astigmatism, and distortion then become complex, with real parts that are the isotropic aberrations above and imaginary parts that are anisotropic ones, turned by 90°.

Anisotropic coma tilts the comet sideways, anisotropic astigmatism turns the line foci, and anisotropic distortion twists the image of a square grid into a spiral.
This is why @eq_seidel_deviation writes the second coma term with the complex conjugate $\bar c_\mathrm{coma}$, because anisotropic coma enters it with the opposite sign.
The two coma terms are tied together because all the terms derive from a single aberration function ([](#aberration-function)).
Spherical aberration and field curvature have no anisotropic part, and electrostatic lenses, which do not rotate the image, have only real coefficients.

(notation-off-axial)=
## Notation

The slides write the same terms with the position $u_a = \omega\, h_a$ of a ray in the aperture, where $h_a$ is the height of the axial [fundamental ray](#fundamental-rays) there, and its position $u_0 = w$ in the object, as

$$
C_1|u_a|^2u_a + C_2u_a^2\bar u_0 + C_3|u_a|^2u_0 + C_4|u_0|^2u_a + C_5u_0^2\bar u_a + C_6|u_0|^2u_0.
$$

$C_1$ is spherical aberration, $C_2$ and $C_3$ are coma, tied by $C_3 = 2\bar C_2$, $C_4$ is field curvature, $C_5$ astigmatism, and $C_6$ distortion.
Substituting $u_a$ and $u_0$ into @eq_seidel_deviation converts the coefficients, for example $C_1 = C_{30}/h_a^3$.
The [notation appendix](#notation) lists all six conversions, next to the other conventions we use, including the notation of the GPT code.

(aberration-spots-widget)=
## Interactive Aberration Spots

The widget draws the spots of a grid of object points for any mix of the five aberrations, including the anisotropic ones, and one of them at full size.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/aberration-spots.html",
  cells: ["aberrationSpots", "readoutView"],
}
:::

:::{tip} Things to try
1. With coma only, move the inspected point around the field. Which way does the comet point, and how does its length change with the distance from the axis?
2. Set astigmatism to 0.5 and inspect the point at the edge of the field on the $x$ axis. Find the two defocus settings at which its spot becomes a line.
3. Set field curvature to 0.5 and the defocus to $-0.25$. Which object points are in focus?
4. Compare positive and negative distortion, then switch to anisotropic distortion.
:::

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w11-off-axial.ipynb).
:::
