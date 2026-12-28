---
title: The Paraxial Ray Equation
short_title: Paraxial Ray Equation
label: w04-paraxial-ray-equation
numbering:
  enumerator: W04.%s
---

In [W03](#analytical-expansion) we saw that the field near the axis of a round lens follows from its axial potential $\varphi(z)$ or axial field $B(z)$.
On this page, we derive the paraxial equations of motion from the axial fields.
We keep only terms linear in the distance from the axis $r$ and in the slope $r' = dr/dz$, the [paraxial approximation](wiki:Paraxial_approximation), and drop the higher orders, which are the aberrations of [W05](#w05-non-paraxial-ray-equations).

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the paraxial ray equation of a round electrostatic or magnetic lens.
2. Show with the Picht equation that every round electrostatic lens between two field-free regions converges.
3. Determine the image plane and the magnification of a lens from its two fundamental rays.
4. Derive the Helmholtz–Lagrange relation from the paraxial ray equation.
5. Distinguish the real and the asymptotic cardinal elements of a lens.
:::

(paraxial-electrostatic)=
## Electrostatic Focusing

Near the axis, the radial field of a round electrostatic lens is $E_r = \tfrac{r}{2}\varphi''(z)$ ([%s](#eq_near_axis_field)), so Newton's law for the radial motion reads

$$
m \frac{d^2 r}{dt^2} = -e E_r = -\frac{e}{2}\, \varphi''(z)\, r.
$$

In this course, and in `em-ray-tracer`, we use the axial position $z$ instead of the time $t$ as the independent variable, and describe each ray by its trajectory $r(z)$.
This requires every electron to move forward along a straight axis, so it excludes electron mirrors, in which the electrons turn around, energy filters with a curved axis, such as the omega filter, and Coulomb interactions, which need the positions of all the electrons at the same time.
The electron's speed follows from energy conservation, $\tfrac{1}{2} m v^2 = e\varphi$, and close to the axis nearly all of it is along $z$, so $v_z = \sqrt{2e\varphi/m}$.
With $d/dt = v_z\, d/dz$,

$$
\frac{d^2 r}{dt^2} = v_z \frac{d}{dz}\left(v_z \frac{dr}{dz}\right) = \frac{2e\varphi}{m} r'' + \frac{e\varphi'}{m} r'.
$$

Equating the two and dividing by $2e\varphi/m$ gives the paraxial ray equation of an electrostatic lens:

:::{math}
:label: eq_paraxial_electrostatic
r'' + \frac{\varphi'}{2\varphi}\, r' + \frac{\varphi''}{4\varphi}\, r = 0.
:::

The $\varphi''$ term is the focusing force of the curved potential.
The $\varphi'$ term changes the slope even where there is no radial force, because the slope is $r' = v_r/v_z$, and where the field speeds the electron up along $z$, $v_z$ grows while $v_r$ stays the same.

(paraxial-always-positive)=
### Convergence of Electrostatic Lenses

This section shows that every round electrostatic lens between two field-free regions converges, whatever the signs of its voltages, including the einzel lens of [W03](#electrostatic-lenses) in both its decelerating and its accelerating mode.
With the $r'$ term in @eq_paraxial_electrostatic, the sign of the focusing is not obvious, so we first remove that term.

Any linear equation $r'' + p\, r' + q\, r = 0$ loses its first-derivative term if we write $r = R \exp\left(-\tfrac{1}{2}\int p\, dz\right)$, which turns it into

$$
R'' + \left(q - \tfrac{1}{2} p' - \tfrac{1}{4} p^2\right) R = 0.
$$

Here $p = \varphi'/2\varphi$, so the factor is $\exp\left(-\tfrac{1}{4}\ln\varphi\right) = \varphi^{-1/4}$, and $r = R\, \varphi^{-1/4}$.
With $q = \varphi''/4\varphi$ and $p' = \varphi''/2\varphi - \varphi'^2/2\varphi^2$, the terms in $\varphi''$ cancel, and what remains is the Picht equation,

:::{math}
:label: eq_picht
R'' + \frac{3}{16}\left(\frac{\varphi'}{\varphi}\right)^2 R = 0.
:::

The coefficient of $R$ is never negative, so wherever the potential changes, $R$ is bent toward the axis.
Outside the lens $\varphi$ is constant and $R$ is just a scaled $r$, so a ray that enters a lens parallel to the axis always leaves it converging.

> Every round electrostatic lens between two field-free regions is a converging lens.

(paraxial-magnetic)=
## Magnetic Focusing and Larmor Rotation

Near the axis, the field of a round magnetic lens is $B_z = B(z)$ with $B_x = -\tfrac{x}{2}B'(z)$ and $B_y = -\tfrac{y}{2}B'(z)$ ([%s](#eq_near_axis_magnetic)).
With velocity $\mathbf{v} \approx v_z (x', y', 1)$, the $x$-component of the force $-e\,\mathbf{v}\times\mathbf{B}$ is $-e v_z \left(B y' + \tfrac{1}{2} B' y\right)$.
Dividing by $m v_z^2$ as before, and doing the same for $y$, gives two coupled equations:

:::{math}
:label: eq_paraxial_magnetic_lab
\begin{aligned}
x'' &= -\frac{\eta}{\sqrt{\Phi_0}}\left(B\, y' + \tfrac{1}{2} B'\, y\right), \\
y'' &= \frac{\eta}{\sqrt{\Phi_0}}\left(B\, x' + \tfrac{1}{2} B'\, x\right),
\end{aligned}
:::

where $\eta = \sqrt{e/2m}$ and $\Phi_0$ is the beam potential, which a magnetic field does not change.
The magnetic force mixes $x$ and $y$, so the electron does not stay in a plane through the axis.
Since the field turns the electron about the axis, we write its transverse position as a complex number, $u = x + iy$, in which a rotation by an angle $\theta$ is a multiplication by $e^{i\theta}$.
Adding $i$ times the $y$ equation to the $x$ equation combines the two into one:

$$
u'' = 2i\Omega\, u' + i\Omega'\, u, \qquad \Omega(z) = \frac{\eta B(z)}{2\sqrt{\Phi_0}}.
$$

Let's look at the motion from a frame that rotates about the axis by the angle $\theta(z)$, writing $u = w\, e^{i\theta}$.
Substituting, the terms in $w'$ and $\Omega'$ cancel if the frame turns with $\theta' = \Omega$, and what remains is

:::{math}
:label: eq_paraxial_magnetic
w'' + \frac{\eta^2 B^2(z)}{4\Phi_0}\, w = 0, \qquad \theta(z) = \frac{\eta}{2\sqrt{\Phi_0}} \int_{z_o}^{z} B(\zeta)\, d\zeta.
:::

In the rotating ([Larmor](wiki:Larmor_precession)) frame, $x$ and $y$ decouple, and the same restoring force, proportional to $B^2$, acts on both.

> A magnetic lens focuses through rotation, and in the Larmor frame the rotation disappears, leaving a restoring force that is positive whatever the sign of $B$.

## The General Paraxial Ray Equation

For a round lens with both an electrostatic potential $\varphi(z)$ and a magnetic field $B(z)$, in the Larmor frame,

:::{math}
:label: eq_paraxial_general
\begin{gathered}
r'' + \frac{\gamma\varphi'}{2\hat\varphi}\, r' + \frac{\gamma\varphi'' + \eta^2 B^2}{4\hat\varphi}\, r = 0, \\
\hat\varphi = \varphi\left(1 + \frac{e\varphi}{2mc^2}\right), \qquad \gamma = 1 + \frac{e\varphi}{mc^2}.
\end{gathered}
:::

This is the relativistic form, in which $\hat\varphi$ replaces $\varphi$ and the Lorentz factor $\gamma$ appears in front of the electrostatic terms.
Setting $\gamma = 1$ and $\hat\varphi = \varphi$ recovers @eq_paraxial_electrostatic and @eq_paraxial_magnetic.
At 200 kV, $\hat\varphi$ is 20% larger than $\varphi$, so the correction matters for a TEM.

This is the equation `em-ray-tracer` integrates when we choose `ODESolver.paraxial()`, in the lab frame, where the rotation appears as the $x$–$y$ coupling of @eq_paraxial_magnetic_lab.

(fundamental-rays)=
## Fundamental Rays

@eq_paraxial_general is a linear, second-order ordinary differential equation.
Its solutions form a two-dimensional space, so every paraxial ray is a combination of two independent ones.
The standard choice is two rays that start at the object plane $z_o$:

- the **field ray** $g(z)$, with $g(z_o) = 1$ and $g'(z_o) = 0$, which leaves the object off-axis and parallel to the axis;
- the **axial ray** $h(z)$, with $h(z_o) = 0$ and $h'(z_o) = 1$, which leaves the object on the axis at unit slope.

Any ray that starts at height $r_o$ with slope $r'_o$ is then

:::{math}
:label: eq_ray_combination
r(z) = r_o\, g(z) + r'_o\, h(z).
:::

The course reader and slides call these rays $r_b$ and $r_a$, as the [notation appendix](#notation) lists.
In light optics, $h$ scaled by the aperture angle is the marginal ray, and $g$ is the chief ray when the aperture stop is in the back focal plane, where $g$ crosses the axis.
The fundamental rays give the imaging properties of the lens directly:

- **Image plane.** Where $h(z_i) = 0$, all rays from one object point meet again, whatever their slope.
- **Magnification.** By @eq_ray_combination, an object point at height $r_o$ lands at $r_o\, g(z_i)$, so $M = g(z_i)$.
- **Focal point.** Rays entering parallel to the axis are focused where $g$ crosses the axis.

@fig_w04_fundamental_rays shows both rays through a strong magnetic lens.

:::{figure} #fig-w04-fundamental-rays
:label: fig_w04_fundamental_rays
The field ray $g$ and axial ray $h$ through a Glaser lens with $k^2 = 1$ at 200 kV, in the Larmor frame, for an object at $z = -16a$, off the plot.
The dotted asymptotes of $g$ define the asymptotic focus and principal plane.
The real focus, where $g$ crosses the axis, lies $a/3$ further downstream.
:::

(helmholtz-lagrange)=
### The Helmholtz–Lagrange Relation

The magnification $M = g(z_i)$ and the angular magnification $M_\alpha = h'(z_i)$, the slope at the image of the ray that leaves the object at unit slope, are not independent, because $g$ and $h$ obey the same equation.
To relate them, we multiply @eq_paraxial_general by $\hat\varphi^{1/2}$.
Since $\left(\hat\varphi^{1/2}\right)' = \gamma\varphi'/(2\hat\varphi^{1/2})$, the first two terms combine into one derivative:

$$
\left(\hat\varphi^{1/2}\, r'\right)' + \frac{\gamma\varphi'' + \eta^2 B^2}{4\hat\varphi^{1/2}}\, r = 0.
$$

We write this equation for $h$ and multiply it by $g$, write it for $g$ and multiply it by $h$, and subtract the second from the first.
The terms in $r$ cancel, and what is left, $g\,(\hat\varphi^{1/2} h')' - h\,(\hat\varphi^{1/2} g')'$, is the derivative of $\hat\varphi^{1/2}$ times the [Wronskian](wiki:Wronskian) $gh' - g'h$ of the two rays:

:::{math}
:label: eq_wronskian
\frac{d}{dz}\left[\hat\varphi^{1/2}\left(g h' - g' h\right)\right] = 0
\quad \Rightarrow \quad
\hat\varphi^{1/2}(z)\left(g h' - g' h\right) = \hat\varphi^{1/2}(z_o).
:::

The right-hand side follows from $g = h' = 1$ and $g' = h = 0$ at the object.
At the image, $h = 0$, $g = M$, and $h' = M_\alpha$, so

:::{math}
:label: eq_helmholtz_lagrange
M\, M_\alpha = \sqrt{\frac{\hat\varphi(z_o)}{\hat\varphi(z_i)}}.
:::

This is the [Helmholtz–Lagrange relation](wiki:Lagrange_invariant).
At constant energy it gives $M M_\alpha = 1$, so a lens that demagnifies an object 100 times makes the rays 100 times steeper.
For a beam, the product of its width and its angular spread therefore stays the same through any lens at constant energy, and shrinks as $\hat\varphi^{-1/2}$ when the beam is accelerated.
This is why lenses conserve [brightness](#brightness), and why a [probe](#w07-probe-size) can only be made smaller by making its angle larger.
@fig_w04_wronskian checks @eq_wronskian inside a Schiske lens, where the electrons slow down.

:::{figure} #fig-w04-wronskian
:label: fig_w04_wronskian
Inside a Schiske lens the electrons slow down, so $\hat\varphi$ dips (gray) and $g h' - g' h$ rises (blue).
Their combination in @eq_wronskian stays constant (green), here computed from rays traced with `em-ray-tracer`.
:::

(cardinal-elements)=
## Cardinal Elements: Real and Asymptotic

In geometrical light optics, a thick lens is described by its [focal points and principal planes](wiki:Cardinal_point_(optics)).
The field of an electron lens has no sharp edges, and the specimen often sits inside it, so there are two ways to define these elements, both marked in @fig_w04_fundamental_rays.

- **Asymptotic** elements describe the lens from outside its field. The straight continuation of the outgoing field ray $g$ crosses the axis at the asymptotic focus and reaches the height of the incoming ray at the asymptotic principal plane, and the focal length is the distance between the two. They suit condensers and projectors, whose object and image lie outside the field.
- **Real** elements describe the lens inside its field. The real focus is where $g$ itself crosses the axis, and the real focal length is $f = -1/g'(z_F)$. They suit objective lenses, whose specimen sits in the field.

For the Glaser field both kinds of focal length are known in closed form.
Writing $\omega = \sqrt{1 + k^2}$, the real focal length is $a / \sin(\pi/\omega)$ and the asymptotic one is $\omega a / |\sin \pi\omega|$.

:::{figure} #fig-w04-cardinal
:label: fig_w04_cardinal
Real and asymptotic focal lengths of a Glaser lens against its strength, exact (lines) and traced with `em-ray-tracer` (dots).
:::

For weak lenses the two agree, but as the lens strengthens, the real focal length keeps decreasing toward $a$, which is why objective lenses are operated at high excitation.
The asymptotic focal length instead grows again and diverges at $k^2 = 3$.
There, a ray that enters parallel to the axis crosses it once inside the field and leaves parallel again, so the lens is telescopic.
This explains the turn-around of @fig_w03_glaser_focal_length, which used the asymptotic focal length.

## Tracing with `em-ray-tracer`

For the figures on this page, `Rays.principal` launches unit rays in $x$, $x'$, $y$, and $y'$, which are the fundamental rays $g$ and $h$ in each direction.
Tracing them gives the trajectories and, through `gaussian_image`, the image position, where the axial ray crosses the axis, and the complex magnification $M e^{i\theta}$ ([](#ert-paraxial)):

```{code} python
from em_ray_tracer import IntegratorParams, ODESolver, OpticalSystem, Plane, Rays, RayTracer, RoundFieldLens

a = 2e-3
lens = RoundFieldLens.glaser(B0=1.65, a=a, z=0.0)   # k^2 = 1 at 200 kV
system = OpticalSystem.from_components(lens, Plane(z=16 * a, name="end"))
rays = Rays.principal(z=-16 * a, voltage=200e3)     # g and h, in x and in y

solver = ODESolver.paraxial(IntegratorParams.RK4(dz=a / 50))
tracer = RayTracer.from_models(system, rays, solver=solver)
trace = tracer.trace(record=True)    # trace.trajectory.z and .state hold every step
z_image, M = tracer.gaussian_image() # image and complex magnification
```

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w04-paraxial-rays.ipynb).
:::
