---
title: Non-Paraxial Ray Tracing
short_title: Non-Paraxial Rays
label: w05-non-paraxial-ray-equations
numbering:
  enumerator: W05.%s
---

The [paraxial ray equation](#w04-paraxial-ray-equation) is linear in the distance from the axis and in the slope, so every ray from an object point meets again at one image plane, and the paraxial picture cannot capture imperfections in the lenses.
Real rays leave the object at finite angles and pass through the lens at finite distances from the axis, where the field is not exactly linear in $r$, and the difference between these rays and the paraxial ones is the aberration of the lens.
On this page we write the field off the axis to higher order, write the exact equations of motion, and trace rays through them.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the field of a round lens off the axis to a given expansion order.
2. Explain the two sources of non-linearity in the exact ray equations, in the field and in the motion.
3. Trace non-paraxial rays through a lens with `em-ray-tracer` at a chosen expansion order.
4. Determine the spherical aberration of a lens from the growth of the ray deviation with the aperture angle.
:::

(cartesian-expansion)=
## The Field Off the Axis

We expanded the potential of a round lens in powers of $r$ in [W03](#analytical-expansion) ([%s](#eq_near_axis_expansion)).
A ray through a magnetic lens rotates and thus does not stay in a plane through the axis, so instead we'll write the ray equations in Cartesian coordinates.

Let $F(z)$ be the axial profile of the lens: the axial field $B(z)$ for a magnetic lens, or the axial potential $\varphi(z)$ for an electrostatic one.
Laplace's equation in Cartesian coordinates then fixes the field at every point near the axis,

:::{math}
:label: eq_cartesian_expansion
\begin{aligned}
F_z(x, y, z) &= \sum_{n=0}^{N} \frac{(-1)^n}{2^{2n}(n!)^2}\, r^{2n}\, F^{(2n)}(z), \\
F_x(x, y, z) &= \sum_{n=1}^{N} \frac{(-1)^n}{2^{2n-1}(n-1)!\,n!}\, x\, r^{2n-2}\, F^{(2n-1)}(z), \\
F_y(x, y, z) &= \sum_{n=1}^{N} \frac{(-1)^n}{2^{2n-1}(n-1)!\,n!}\, y\, r^{2n-2}\, F^{(2n-1)}(z),
\end{aligned}
:::

where $r^2 = x^2 + y^2$ and $F^{(k)}$ is the $k$-th derivative of the axial profile.
For a magnetic lens, $(F_x, F_y, F_z)$ is the field $\mathbf{B}$.
For an electrostatic lens, $F_z$ with $F = \varphi$ is the potential $\Phi(x, y, z)$ itself, and the field is $\mathbf{E} = -\nabla\Phi$.

Each term in the transverse components is one power of $r$ higher than the last.
We call the highest power of $r$ that we keep in $F_x$ and $F_y$ the **expansion order**:

- order 1 keeps $B_x = -\tfrac{x}{2}B'$ and $B_y = -\tfrac{y}{2}B'$, the paraxial field of @eq_near_axis_magnetic;
- order 3 adds the terms in $r^3$, which bring in $B'''$ (or $\varphi''''$ for an electrostatic lens);
- order 5 adds the terms in $r^5$, and so on.

> The expansion order determines how much of the off-axis field we keep, which is separate from how accurately we treat the motion of the electron in that field.

(exact-ray-equations)=
## The Exact Ray Equations

In [W04](#paraxial-electrostatic) we approximated the velocity as $v_z (x', y', 1)$ and the speed as constant across the beam, and here we drop both approximations.
The electron moves along the unit vector $(x', y', 1)/w$, with

$$
w = \sqrt{1 + x'^2 + y'^2},
$$

so $d/dt = (v/w)\, d/dz$, where $v$ is its full speed.
By energy conservation, the magnitude of the relativistic momentum depends only on the local potential, $p = \sqrt{2me\hat\Phi}$, with $\hat\Phi = \Phi\left(1 + e\Phi/2mc^2\right)$ evaluated where the electron is.

With $\mathbf{p} = p\,(x', y', 1)/w$, the $x$ and $z$ components of the force law $\dot{\mathbf{p}} = \mathbf{F} = -e\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right)$ read

$$
\frac{d}{dz}\left(\frac{p\, x'}{w}\right) = \frac{w}{v} F_x, \qquad \frac{d}{dz}\left(\frac{p}{w}\right) = \frac{w}{v} F_z.
$$

Expanding the first with the product rule and using the second to eliminate $(p/w)'$ gives

$$
x'' = \frac{w^2}{p\, v}\left(F_x - x' F_z\right).
$$

With $p v = 2e\hat\Phi/\gamma$ and $e/p = \eta/\sqrt{\hat\Phi}$, the electric and magnetic parts of $F_x - x' F_z$, and the same steps for $y$, give

:::{math}
:label: eq_exact_ray
\begin{aligned}
x'' &= -\frac{\gamma\, w^2}{2\hat\Phi}\left(E_x - x' E_z\right)
+ \frac{\eta\, w}{\sqrt{\hat\Phi}}\left[B_y\left(1 + x'^2\right) - B_z\, y' - x' y'\, B_x\right], \\
y'' &= -\frac{\gamma\, w^2}{2\hat\Phi}\left(E_y - y' E_z\right)
- \frac{\eta\, w}{\sqrt{\hat\Phi}}\left[B_x\left(1 + y'^2\right) - B_z\, x' - x' y'\, B_y\right],
\end{aligned}
:::

where $\gamma = 1 + e\Phi/mc^2$ and $\eta = \sqrt{e/2m}$, as before.
The fields and $\hat\Phi$ are evaluated at the electron's position $(x, y, z)$, using @eq_cartesian_expansion.

@eq_exact_ray makes no approximation other than the truncation of the field expansion, and it holds as long as the electron keeps moving forward along $z$.
It is non-linear in two separate ways:

- **in the field**, through the higher-order terms of @eq_cartesian_expansion;
- **in the motion**, through the factors $w$ and $w^2$, the products of slopes with field components such as $x' E_z$ and $x' y' B_x$, and the dependence of $\hat\Phi$ on the position.

The second kind is present even at expansion order 1.
If we keep only the terms linear in $x$, $y$, $x'$ and $y'$, then $w = 1$, $\hat\Phi = \hat\varphi(z)$, and @eq_exact_ray reduces to the lab-frame [paraxial equations](#w04-paraxial-ray-equation).

:::{note} Checking the paraxial limit
:class: dropdown

For an electrostatic lens at order 1, $E_x = \tfrac{x}{2}\varphi''$ and $E_z = -\varphi'$.
Keeping the linear terms, the first line of @eq_exact_ray becomes

$$
x'' = -\frac{\gamma}{2\hat\varphi}\left(\frac{x}{2}\varphi'' + x'\varphi'\right),
$$

which is @eq_paraxial_general with $B = 0$.
For a magnetic lens, $B_y = -\tfrac{y}{2}B'$ and $B_z = B$, and the first line becomes $x'' = -\frac{\eta}{\sqrt{\hat\Phi_0}}\left(B y' + \tfrac{1}{2}B' y\right)$, which is @eq_paraxial_magnetic_lab.
:::

(expansion-order)=
## Rays Near the Image

Let's trace rays through a magnetic lens with @eq_exact_ray and see what changes.
We take a Glaser lens with $k^2 = 0.5$ at 200 kV and place a point object $20a$ in front of it.
@fig_w05_traces follows rays that leave the object at five angles on either side of the axis, up to $\alpha_o = 10$ mrad, traced with the paraxial equations and with @eq_exact_ray at expansion orders 1 and 3.

:::{figure} #fig-w05-traces
:label: fig_w05_traces
Rays from an on-axis point through a Glaser lens ($k^2 = 0.5$, 200 kV, field in gray), traced with `em-ray-tracer` in the Larmor frame, with steeper rays in orange.
Left, the whole path at order 3.
Right, each solver near the Gaussian image (dotted), with the narrowest cross-section in green.
:::

On the scale of the lens, the three solvers give the same rays, and they differ only near the image.
The paraxial rays all cross the axis at the paraxial, or Gaussian, image.
The rays traced at order 3 cross it before the Gaussian image, the steeper rays first, so they never meet at one point.
The rays at 10 mrad cross 30 µm upstream and miss the Gaussian image by 3.1 µm.
The bundle is narrowest between these two planes, where its radius is 0.75 µm, and this narrowest cross-section is the disk of least confusion ([](#through-focus)).

The rays traced at order 1 also cross the axis upstream, the rays at 10 mrad by 18 µm, although at order 1 the field is the same as in the paraxial equations.
The difference comes from the non-linearity of the motion.
A ray at slope $r'$ travels a distance $w\,dz$ while it advances by $dz$, so it spends a factor $w$ longer in each slice of the field than a paraxial ray, and is bent more.
This factor, and the slope–field products in @eq_exact_ray, are of third order in the slopes and positions, so they change the focusing of steep rays even in a field that is linear in $r$.

(semi-angle-scaling)=
## Scaling with the Semi-Angle

To see how the miss grows with the angle, we launch cones of rays at increasing semi-angles $\alpha_o$ through the same lens, and measure how far from the axis they arrive at the Gaussian image.

:::{figure} #fig-w05-cubic
:label: fig_w05_cubic
Mean distance from the axis at the Gaussian image of rays from an on-axis point at semi-angle $\alpha_o$, through the lens of @fig_w05_traces, traced with `em-ray-tracer` at three expansion orders.
On these logarithmic axes the points fall on a line of slope 3, and the dashed line is $C_{30}\,\alpha_o^3$ fitted to the order-3 rays.
:::

In @fig_w05_cubic, we see the following.

1. The miss distance grows as $\alpha_o^3$ over more than two decades, so doubling the angle makes the blur eight times larger.
   This is [spherical aberration](wiki:Spherical_aberration), and its coefficient sets the scale of the line.
2. At expansion order 1, the rays also miss the axis as $\alpha_o^3$, because the non-linear terms of the motion are of third order, but the coefficient is only about 60% of the right one, as in @fig_w05_traces.
3. Orders 3 and 5 agree, because the terms in $r^3$ complete the third-order aberration, and the terms in $r^5$ only matter at angles larger than the ones we traced.

> Third-order aberration fitting requires the field expansion _and_ the motion to third order, and keeping only one of the two gets the scaling right but the size wrong.

For an electrostatic Schiske lens with $k = 0.9$, the order-1 rays come closer, at about 87% of the right coefficient, but the conclusion is the same.
An order-3 trace therefore needs the fourth derivative of the axial potential, which a field solver must compute accurately ([](#derivatives-matter)).

(non-paraxial-widget)=
## Rays in Three Dimensions

In the Larmor frame, paraxial rays through a magnetic lens stay in planes through the axis ([](#magnetic-lenses)).
In the lab frame, in which @eq_exact_ray is written, they turn about the axis while they focus.
The widget below traces @eq_exact_ray in your browser, for a Glaser and a Schiske lens.
Its expansion orders are the same as `em-ray-tracer`'s, and its *paraxial* option uses the linear equations of [W04](#w04-paraxial-ray-equation).

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/non-paraxial-rays.html",
  cells: ["nonParaxialRays", "readoutView"],
}
:::

:::{tip} Things to try
1. With the magnetic lens, drag the scene to look along the axis.
   The rays are helices, and the readout gives the Larmor rotation between object and image.
   Switch to the electrostatic lens, and the rotation disappears.
2. Set the expansion order to *paraxial*.
   The spot in the inset closes to a point, and the narrowest part of the bundle is the Gaussian image.
   Switch back to order 3 and watch the spot open into a disk, with its narrowest point moving upstream of the Gaussian image.
3. Halve the cone angle at order 3 and check that the spot radius shrinks by about a factor of eight.
   Now switch between orders 1 and 3 for each lens.
   Order 1 gives about a seventh of the magnetic lens's spot, but about four fifths of the electrostatic lens's.
4. Move the detector upstream of the waist (negative defocus) and follow the colors in the inset.
   The outermost cone shrinks while the inner ones grow, because the outer rays cross the axis first.
:::

## Tracing with `em-ray-tracer`

@fig_w05_traces and @fig_w05_cubic come from the same steps:

1. build the lens, with a `Plane` at the Gaussian image, which `gaussian_image` finds from a paraxial trace ([](#ert-paraxial));
2. launch the rays at the object;
3. choose a solver: `ODESolver.paraxial` integrates the paraxial equations, and `ODESolver.nonparaxial` integrates @eq_exact_ray with the field expanded to the order we choose;
4. trace, and read the rays at the image plane.

For @fig_w05_cubic, `Rays.from_cone` launches `n_azimuthal` rays around a cone of semi-angle `semiangle` from one object point, and we repeat the trace for each angle and order:

```{code} python
from em_ray_tracer import IntegratorParams, ODESolver, OpticalSystem, Plane, Rays, RayTracer, RoundFieldLens

a = 1e-3
lens = RoundFieldLens.glaser(B0=2.33, a=a, z=0.0)   # k^2 = 0.5 at 200 kV
z_image, M = OpticalSystem.from_components(lens).gaussian_image(z_object=-20 * a, voltage=200e3)
system = OpticalSystem.from_components(lens, Plane(z=float(z_image), name="image"))   # z_image = 1.72 a
rays = Rays.from_cone(semiangle=5e-3, n_azimuthal=8, n_shells=1, z=-20 * a, voltage=200e3)

solver = ODESolver.nonparaxial(3, IntegratorParams.RK4(dz=a / 50))   # expansion order 3
tracer = RayTracer.from_models(system, rays, solver=solver)
trace = tracer.trace(record=True)
miss = trace.planes["image"].w.abs().mean()   # mean distance from the axis at the image
```

Here `w` is the position $x + iy$ of each ray as a complex number, not the factor $w$ of @eq_exact_ray.
For @fig_w05_traces, `Rays.from_state` launches rays at five angles on either side of the axis instead, and `record=True` keeps their state at every step in `trace.trajectory`, which the notebook turns into the Larmor frame with @eq_larmor_angle_preview.

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w05-spherical-aberration.ipynb).
:::
