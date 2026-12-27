---
title: The Paraxial Ray Equation
short_title: Paraxial Ray Equation
label: w04-paraxial-ray-equation
numbering:
  enumerator: W04.%s
---

In [W03](#analytical-expansion) we saw that the field near the axis of a round lens follows from its axial potential $\varphi(z)$ or axial field $B(z)$, and this page turns that into an equation of motion.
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

We would rather know the trajectory $r(z)$ than $r(t)$.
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

> The term in $\varphi''$ is the focusing force of the curved potential, and the term in $\varphi'$ damps the slope, because an electron that speeds up along $z$ keeps its transverse momentum, so its slope decreases.

(paraxial-always-positive)=
### Convergence of Electrostatic Lenses

In [W03](#electrostatic-lenses) we claimed that an einzel lens converges whether its middle electrode is more positive or more negative than the outer ones, and we can now prove it.
Substitute $r = R\, \varphi^{-1/4}$ in @eq_paraxial_electrostatic.
After a few lines of algebra, the terms in $R'$ cancel and we are left with the Picht equation,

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
x'' = -\frac{\eta}{\sqrt{\Phi_0}}\left(B\, y' + \tfrac{1}{2} B'\, y\right), \qquad
y'' = \frac{\eta}{\sqrt{\Phi_0}}\left(B\, x' + \tfrac{1}{2} B'\, x\right),
\qquad \eta = \sqrt{\frac{e}{2m}},
:::

where $\Phi_0$ is the beam potential, which a magnetic field does not change.
The magnetic force mixes $x$ and $y$, so the electron does not stay in a plane through the axis.
Rotations are easiest in complex notation, and with $u = x + iy$, the two equations become one:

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
r'' + \frac{\gamma\varphi'}{2\hat\varphi}\, r' + \frac{\gamma\varphi'' + \eta^2 B^2}{4\hat\varphi}\, r = 0,
\qquad \hat\varphi = \varphi\left(1 + \frac{e\varphi}{2mc^2}\right), \qquad \gamma = 1 + \frac{e\varphi}{mc^2}.
:::

This is the relativistic form, in which $\hat\varphi$ replaces $\varphi$ and the Lorentz factor $\gamma$ appears in front of the electrostatic terms.
Setting $\gamma = 1$ and $\hat\varphi = \varphi$ recovers @eq_paraxial_electrostatic and @eq_paraxial_magnetic.
At 200 kV, $\hat\varphi$ is 20% larger than $\varphi$, so the correction matters for a TEM.
This is the equation `em-ray-tracer` integrates when we choose `ODESolver.paraxial()`, in the lab frame, where the rotation appears as the $x$–$y$ coupling of @eq_paraxial_magnetic_lab.

(fundamental-rays)=
## Fundamental Rays

@eq_paraxial_general is a linear, second-order ordinary differential equation.
Its solutions form a two-dimensional space, so every paraxial ray is a combination of two independent ones.
We pick two with a clear meaning, starting at the object plane $z_o$:

- the **field ray** $g(z)$, with $g(z_o) = 1$ and $g'(z_o) = 0$, which leaves the object off-axis and parallel to the axis;
- the **axial ray** $h(z)$, with $h(z_o) = 0$ and $h'(z_o) = 1$, which leaves the object on the axis at unit slope.

Any ray that starts at height $r_o$ with slope $r'_o$ is then

:::{math}
:label: eq_ray_combination
r(z) = r_o\, g(z) + r'_o\, h(z).
:::

The course reader and slides call these rays $r_b$ and $r_a$, as the [notation appendix](#notation) lists.
The fundamental rays give the imaging properties of the lens directly:

- **Image plane.** Where $h(z_i) = 0$, all rays from one object point meet again, whatever their slope.
- **Magnification.** By @eq_ray_combination, an object point at height $r_o$ lands at $r_o\, g(z_i)$, so $M = g(z_i)$.
- **Focal point.** Rays entering parallel to the axis are focused where $g$ crosses the axis.

### A Conserved Quantity

Multiply @eq_paraxial_general by $\hat\varphi^{1/2}$.
Since $\left(\hat\varphi^{1/2}\right)' = \gamma\varphi'/(2\hat\varphi^{1/2})$, the first two terms combine into one derivative:

$$
\left(\hat\varphi^{1/2}\, r'\right)' + \frac{\gamma\varphi'' + \eta^2 B^2}{4\hat\varphi^{1/2}}\, r = 0.
$$

Write this for $g$ and for $h$, multiply each by the other ray and subtract.
The second terms cancel, and what is left is a total derivative of the [Wronskian](wiki:Wronskian) $gh' - g'h$ of the two rays:

:::{math}
:label: eq_wronskian
\frac{d}{dz}\left[\hat\varphi^{1/2}\left(g h' - g' h\right)\right] = 0
\quad \Rightarrow \quad
\hat\varphi^{1/2}(z)\left(g h' - g' h\right) = \hat\varphi^{1/2}(z_o).
:::

At the image, $h = 0$, $g = M$ and $h' = M_\alpha$, the angular magnification, so

:::{math}
:label: eq_helmholtz_lagrange
M\, M_\alpha = \sqrt{\frac{\hat\varphi(z_o)}{\hat\varphi(z_i)}}.
:::

This is the [Helmholtz–Lagrange relation](wiki:Lagrange_invariant), which at constant energy gives $M M_\alpha = 1$, so an image that is demagnified 100 times is formed by rays whose angles are 100 times larger.
It underlies the conservation of [brightness](#brightness) and the design of [probe-forming columns](#w07-probe-size).

:::{figure} #fig-w04-wronskian
:label: fig_w04_wronskian
Inside a Schiske lens the electrons slow down, so $\hat\varphi$ dips (gray) and $g h' - g' h$ rises (blue).
Their combination in @eq_wronskian stays constant (green), here computed from rays traced with `em-ray-tracer`.
:::

(cardinal-elements)=
## Cardinal Elements: Real and Asymptotic

In geometrical light optics, a thick lens is described by its [focal points and principal planes](wiki:Cardinal_point_(optics)).
For electron lenses we have to be careful, because the field has no sharp edges and the specimen often sits inside it.
There are two ways to define these elements.

- **Asymptotic** cardinal elements describe the lens as seen from outside its field.
  We extend the straight line of the outgoing field ray $g$ until it crosses the axis (the asymptotic focus) and until it reaches the height of the incoming ray (the asymptotic principal plane).
  The asymptotic focal length is the distance between the two.
  This description is right for lenses with the object and image both outside the field, such as condensers and projectors.
- **Real** cardinal elements describe what happens inside the field.
  The real focus is where $g$ actually crosses the axis, and the real focal length is $f = -1/g'(z_F)$.
  This description is right for objective lenses, where the specimen sits in the field.

:::{figure} #fig-w04-fundamental-rays
:label: fig_w04_fundamental_rays
The field ray $g$ and axial ray $h$ through a Glaser lens with $k^2 = 1$ at 200 kV, in the Larmor frame, for an object at $z = -16a$, off the plot.
The dotted asymptotes of $g$ define the asymptotic focus and principal plane.
The real focus, where $g$ crosses the axis, lies $a/3$ further downstream.
:::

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
Tracing them gives the trajectories and, through `gaussian_image`, the asymptotic image position and the complex magnification $M e^{i\theta}$:

```{code} python
from em_ray_tracer import IntegratorParams, ODESolver, OpticalSystem, Plane, Rays, RayTracer, RoundFieldLens

a = 2e-3
lens = RoundFieldLens.glaser(B0=1.65, a=a, z=0.0)   # k^2 = 1 at 200 kV
system = OpticalSystem.from_components(lens, Plane(z=16 * a, name="end"))
rays = Rays.principal(z=-16 * a, voltage=200e3)     # g and h, in x and in y

solver = ODESolver.paraxial(IntegratorParams.RK4(dz=a / 50))
tracer = RayTracer.from_models(system, rays, solver=solver)
trace = tracer.trace(record=True)    # trace.trajectory.z and .state hold every step
z_image, M = tracer.gaussian_image() # asymptotic image and complex magnification
```

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w04-paraxial-rays.ipynb).
:::
