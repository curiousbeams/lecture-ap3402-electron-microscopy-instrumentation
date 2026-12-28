---
title: The Quadrupole Lens
short_title: Quadrupole Optics
label: w09-quadrupole-optics
numbering:
  enumerator: W09.%s
  equation:
    start: 6
  figure:
    start: 4
---

On the [previous page](#w09-multipole-fields) we saw that a [quadrupole](wiki:Quadrupole_magnet) has a field that grows linearly with the distance from the axis, like a lens, but focuses in one plane while it defocuses in the other.
Here we work out its first-order optics, check it with `em-ray-tracer`, and see how two quadrupoles together can focus in both planes.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the transfer matrices of a quadrupole in the sharp-cut-off model.
2. Calculate the focal lengths of a quadrupole in its focusing and defocusing planes.
3. Compare the sharp-cut-off model with a quadrupole traced in `em-ray-tracer`.
4. Explain why a quadrupole doublet focuses in both planes.
:::

(quadrupole-ray-equations)=
## The Ray Equations

Take a quadrupole that focuses in the $x$–$z$ plane, with a strength that we allow to vary along the axis as $k(z)$, between 0 outside and 1 inside.
From @eq_thin_multipole with $n = 2$, the paraxial ray equations separate into one for each plane:

:::{math}
:label: eq_quad_ray_equations
x'' + \beta^2 k(z)\,x = 0, \qquad y'' - \beta^2 k(z)\,y = 0.
:::

The strength parameter $\beta$ depends on the kind of quadrupole:

:::{math}
:label: eq_quad_beta
\beta^2 = \frac{\gamma\,\phi_2}{a^2\hat\Phi}\quad\text{(electrostatic)}, \qquad
\beta^2 = \frac{2\eta\,\mu_0\Phi_2}{a^2\sqrt{\hat\Phi}}\quad\text{(magnetic)},
:::

with $\phi_2$ the quadrupole strength at the bore wall in volts, $\Phi_2$ its magnetic counterpart in ampere-turns, $a$ the bore radius, and $\eta = \sqrt{e/2m}$.
Unlike a round lens, whose power grows with the square of its field ([W03](#magnetic-focusing)), a quadrupole's power grows linearly with its field.
At high beam energies, where round lenses become weak, quadrupoles therefore focus much more strongly for the same field, which is why particle accelerators use them.

(scoff-model)=
## The Sharp-Cut-Off Model

The simplest model of a quadrupole of length $L$ takes $k(z)$ as a block, 1 inside and 0 outside.
This is the sharp-cut-off fringe field (SCOFF) model.
Inside, @eq_quad_ray_equations has constant coefficients, and the solutions are cosines and sines in the focusing plane and their hyperbolic versions in the defocusing plane.
From entrance to exit, the transfer matrices are

:::{math}
:label: eq_quad_matrices
M_x = \begin{pmatrix}\cos\beta L & \dfrac{\sin\beta L}{\beta}\\[4pt] -\beta\sin\beta L & \cos\beta L\end{pmatrix}, \qquad
M_y = \begin{pmatrix}\cosh\beta L & \dfrac{\sinh\beta L}{\beta}\\[4pt] \beta\sinh\beta L & \cosh\beta L\end{pmatrix}.
:::

As in [W04](#transfer-matrix), the focal length is $-1/C$, from the lower-left element:

:::{math}
:label: eq_quad_focal_lengths
f_x = \frac{1}{\beta\sin\beta L}, \qquad f_y = -\frac{1}{\beta\sinh\beta L}.
:::

For a weak quadrupole, $\beta L \ll 1$, both reduce to $f_x = -f_y = 1/(\beta^2 L)$, which is a converging lens in one plane and an equally strong diverging lens in the other.
For a stronger one, the focusing plane is weaker and the defocusing plane stronger than that, with $-f_x/f_y = \sinh\beta L/\sin\beta L$, which is 1.09 at $\beta L = 0.5$, 1.40 at 1, and 2.13 at 1.5.
At $\beta L = \pi$, $f_x$ is infinite, and a ray that enters parallel to the axis leaves parallel to it, on the other side.

(quadrupole-check)=
## Checking the Model with `em-ray-tracer`

`em-ray-tracer` describes a multipole field by the strengths of its harmonics along the axis, `MultipoleFieldLens.from_axial_analytical({2: (a2, b2)}, ...)`, and traces rays through it with the full non-paraxial equations.
In @fig_w09_quadrupole, the skew strength $b_2(z)$ of a magnetic quadrupole is a block of length 20 mm with edges 0.1 mm wide.

On the left, rays that enter parallel to the axis converge in $x$ and diverge in $y$.
On the right, the focal lengths come from the transfer matrix that `em-ray-tracer` builds by tracing the principal rays, `transfer_map(z_start, z_end, r_interest=...)`.
They agree with @eq_quad_focal_lengths to three digits over the whole range.

:::{figure} #fig-w09-quadrupole
:label: fig_w09_quadrupole
A magnetic quadrupole traced with `em-ray-tracer`.
Left: rays entering parallel to the axis at three heights, in the focusing ($x$) and defocusing ($y$) planes, for $\beta L = 1$, and the shaded band is the quadrupole.
Right: ratio of the focal lengths in the two planes from the traced transfer matrix, against the sharp-cut-off model.
:::

A real quadrupole has fringe fields that extend about one bore radius beyond its ends.
For a weak quadrupole, the model still works if $L$ is replaced by an effective length, $\int k\,dz$ divided by the peak value.
For a strong one, the shape of the fringe field matters, and the rays have to be traced through it.

(quadrupole-doublet)=
## Two Quadrupoles

A single quadrupole cannot form a round image, but two can focus in both planes.
Put a quadrupole that focuses in $x$ and one that focuses in $y$, with the same strength, a distance $d$ apart.
In the thin-lens limit, the combination has the focal length $1/f = 1/f_1 + 1/f_2 - d/(f_1 f_2)$ in each plane, and with $f_2 = -f_1$ this is $1/f = d/f_1^2$ in both planes.
In the plane where the first quadrupole focuses, a ray reaches the second one closer to the axis, where its defocusing is weaker.
In the other plane, the ray reaches the second one further out, where its focusing is stronger, so in both planes the focusing outweighs the defocusing.
This is the principle of strong focusing that keeps the beams of particle accelerators together.

@fig_w09_doublet traces such a doublet with `em-ray-tracer`: two block quadrupoles with $\beta L = 0.5$, the first focusing in $x$, with their centers 40 mm apart.
Rays that enter parallel to the axis converge in both planes, and the traced focal lengths in $x$ and $y$ are equal, as the thin-lens estimate says.
The estimate, $f_1^2/d$, with $f_1$ the focal length of one quadrupole, is 20% short of the traced value when the quadrupoles nearly touch, at $d$ = 25 mm, and within 5% of it beyond 55 mm.

:::{figure} #fig-w09-doublet
:label: fig_w09_doublet
A quadrupole doublet traced with `em-ray-tracer`: two block quadrupoles (shaded) with $\beta L = 0.5$, the first focusing in $x$.
Left: rays entering parallel to the axis in the $x$ and $y$ planes, for centers 40 mm apart, with the two foci (dotted).
Right: focal lengths in both planes from the traced transfer matrix, which coincide, against the distance between the centers, with the thin-lens estimate.
:::

The two planes still focus at different distances, here at $z$ = 140 mm in $x$ and 332 mm in $y$, because their principal planes are in different places, so a doublet makes a stretched, astigmatic image of a point.
Three or four quadrupoles, set up symmetrically, can make the image round, and such quadrupole multiplets, together with octupoles or hexapoles, correct the aberrations of round lenses ([](#w10-aberration-correctors)).

> A quadrupole is a lens that focuses in one plane and defocuses in the other, with a power that grows linearly with its field, and pairs and multiplets of quadrupoles focus in both planes.
