---
title: Non-Paraxial Ray Tracing
short_title: Non-Paraxial Rays
label: w05-non-paraxial-ray-equations
numbering:
  enumerator: W05.%s
---

The [paraxial ray equation](#w04-paraxial-ray-equation) is linear in the distance from the axis and in the slope, so every ray from an object point meets again at one image plane, and the paraxial picture cannot tell us how sharp that image is.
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
A ray through a magnetic lens does not stay in a plane through the axis, so we write the ray equations in Cartesian coordinates, and need that expansion for the field components.
Let $F(z)$ be the axial profile of the lens: the axial field $B(z)$ for a magnetic lens, or the axial potential $\varphi(z)$ for an electrostatic one.
Laplace's equation then fixes the field at every point near the axis,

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
For an electrostatic lens, the $F_z$ line with $F = \varphi$ is the potential $\Phi(x, y, z)$ itself, and the field is $\mathbf{E} = -\nabla\Phi$.

Each term in the transverse components is one power of $r$ higher than the last.
We call the highest power of $r$ that we keep in $F_x$ and $F_y$ the **expansion order**:

- order 1 keeps $B_x = -\tfrac{x}{2}B'$ and $B_y = -\tfrac{y}{2}B'$, the paraxial field of @eq_near_axis_magnetic;
- order 3 adds the terms in $r^3$, which bring in $B'''$ (or $\varphi''''$ for an electrostatic lens);
- order 5 adds the terms in $r^5$, and so on.

> The expansion order is how much of the off-axis field we keep, which is separate from how accurately we treat the motion of the electron in that field.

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
## Scaling with the Semi-Angle

Let's trace rays through a magnetic lens with @eq_exact_ray and see what changes.
We take a Glaser lens with $k^2 = 0.5$ at 200 kV, place a point object $20a$ in front of it, and launch cones of rays at increasing semi-angles $\alpha_o$.
At the paraxial (Gaussian) image, every paraxial ray would arrive exactly on the axis, but the traced rays do not.

:::{figure} #fig-w05-cubic
:label: fig_w05_cubic
Mean distance from the axis at the Gaussian image of rays from an on-axis point at semi-angle $\alpha_o$, through a Glaser lens ($k^2 = 0.5$, 200 kV), traced with `em-ray-tracer` at three expansion orders.
On these logarithmic axes the points fall on a line of slope 3, and the dashed line is $C_{30}\,\alpha_o^3$ fitted to the order-3 rays.
:::

In @fig_w05_cubic, we see the following.

1. The miss distance grows as $\alpha_o^3$ over more than two decades, so doubling the angle makes the blur eight times larger.
   This is [spherical aberration](wiki:Spherical_aberration), and its coefficient sets the scale of the line.
2. Even at expansion order 1, the rays miss the axis, and they do so as $\alpha_o^3$.
   This comes from the non-linearity of the motion, since the factors $w$ and the slope–field products in @eq_exact_ray are themselves of third order, but the coefficient is only about 60% of the right one.
3. Orders 3 and 5 agree, because the terms in $r^3$ complete the third-order aberration, and the terms in $r^5$ only matter at angles larger than the ones we traced.

> Third-order aberrations need the field to third order (expansion order 3) and the motion to third order, and keeping only one of the two gets the scaling right but the size wrong.

For an electrostatic Schiske lens with $k = 0.9$, the order-1 rays come closer, at about 87% of the right coefficient, but the conclusion is the same.
An order-3 trace therefore needs the fourth derivative of the axial potential, which a field solver must compute accurately ([](#derivatives-matter)).

(non-paraxial-widget)=
## Rays in Three Dimensions

In the Larmor frame, paraxial rays through a magnetic lens stay in planes through the axis.
In the lab frame, in which @eq_exact_ray is written, they turn about the axis while they focus.
The widget below traces @eq_exact_ray in your browser, for a Glaser and a Schiske lens.
Its expansion orders are the same as `em-ray-tracer`'s, and its *paraxial* option uses the linear equations of [W04](#w04-paraxial-ray-equation).
It leaves out the relativistic corrections ($\gamma = 1$, $\hat\Phi = \Phi$), which at its 1 kV and 5 V beams change nothing you could see.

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

The code behind @fig_w05_cubic uses `Rays.from_cone`, which launches rings of rays from one object point, and `ODESolver.nonparaxial`, which integrates @eq_exact_ray with the field expanded to the order we choose:

```{code} python
from em_ray_tracer import IntegratorParams, ODESolver, OpticalSystem, Plane, Rays, RayTracer, RoundFieldLens

a = 1e-3
lens = RoundFieldLens.glaser(B0=2.33, a=a, z=0.0)   # k^2 = 0.5 at 200 kV
system = OpticalSystem.from_components(lens, Plane(z=1.72 * a, name="image"))
rays = Rays.from_cone(semiangle=5e-3, n_azimuthal=8, n_shells=1, z=-20 * a, voltage=200e3)

solver = ODESolver.nonparaxial(3, IntegratorParams.RK4(dz=a / 50))   # expansion order 3
tracer = RayTracer.from_models(system, rays, solver=solver)
image = tracer.trace().planes["image"]
miss = image.w.abs().mean()   # w = x + iy at the image plane
```

The image plane at $z = 1.72a$ comes from the paraxial trace, as in [W04](#cardinal-elements).

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w05-spherical-aberration.ipynb).
:::
