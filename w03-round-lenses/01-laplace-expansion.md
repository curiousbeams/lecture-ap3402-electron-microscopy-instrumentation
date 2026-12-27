---
title: Axial Fields & the Laplace Expansion
short_title: Laplace Expansion
label: w03-laplace-expansion
numbering:
  enumerator: W03.%s
---

For a round lens, the electromagnetic field values near the optic axis follow from a single function of $z$, the potential (or field) on the axis.
This page derives the near-axis expansion and tests how far from the axis it holds, and both [paraxial focusing](#w04-paraxial-ray-equation) and [spherical aberration](#w05-spherical-aberration) follow from it.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the near-axis expansion of the potential of a round lens from Laplace's equation.
2. Calculate the radial and axial fields near the axis of an electrostatic or magnetic lens from its axial potential or field.
3. Assess how far from the axis a truncated expansion agrees with a numerically computed potential.
:::

(laplace-cylindrical)=
## Laplace's Equation with Rotational Symmetry

In the space between the electrodes of an electrostatic lens there is no charge, so

$$
\nabla \cdot \mathbf{E} = 0, \qquad \nabla \times \mathbf{E} = 0,
$$

and the field is the gradient of a potential that satisfies [Laplace's equation](wiki:Laplace's_equation),

$$
\mathbf{E} = -\nabla \Phi, \qquad \nabla^2 \Phi = 0.
$$

For a round lens nothing depends on the azimuth, $\partial \Phi / \partial \theta = 0$, and in cylindrical coordinates $(r, \theta, z)$ Laplace's equation becomes

:::{math}
:label: eq_laplace_cylindrical
\frac{1}{r}\frac{\partial}{\partial r}\left(r \frac{\partial \Phi}{\partial r}\right) + \frac{\partial^2 \Phi}{\partial z^2} = 0.
:::

Throughout the course, $\Phi(r, z)$ is measured from the cathode, so that an electron that left the cathode at rest has kinetic energy $e\Phi$.
We write the potential on the axis as

$$
\varphi(z) \equiv \Phi(0, z).
$$

(analytical-expansion)=
## The Near-Axis Expansion

Solutions of Laplace's equation are analytic, so near the axis we can expand $\Phi$ in powers of $r$.
The potential must also be a smooth function of $x$ and $y$ on the axis, which rules out odd powers of $r = \sqrt{x^2 + y^2}$:

$$
\Phi(r, z) = \sum_{n=0}^{\infty} a_n(z)\, r^{2n}, \qquad a_0(z) = \varphi(z).
$$

We can now substitute this into @eq_laplace_cylindrical.
The radial part acts on each power as $\frac{1}{r}\frac{\partial}{\partial r}\left(r \frac{\partial}{\partial r}\right) r^{2n} = (2n)^2\, r^{2n-2}$, so

$$
\sum_{n=1}^{\infty} (2n)^2\, a_n\, r^{2n-2} + \sum_{n=0}^{\infty} a_n''\, r^{2n} = 0,
$$

where primes denote derivatives with respect to $z$, and $\varphi^{(n)}$ is the $n$th derivative of $\varphi$.
For this to hold at every $r$, the coefficient of each power must vanish separately.
Collecting the terms in $r^{2n}$ gives the recursion

$$
a_{n+1}(z) = -\frac{a_n''(z)}{4(n+1)^2},
$$

which, starting from $a_0 = \varphi$, we can unroll in one go: $a_n = (-1)^n \varphi^{(2n)} / \left(4^n (n!)^2\right)$.

:::{math}
:label: eq_near_axis_expansion
\begin{aligned}
\Phi(r, z) &= \sum_{n=0}^{\infty} \frac{(-1)^n}{(n!)^2} \left(\frac{r}{2}\right)^{2n} \varphi^{(2n)}(z) \\
&= \varphi(z) - \frac{r^2}{4}\, \varphi''(z) + \frac{r^4}{64}\, \varphi^{(4)}(z) - \frac{r^6}{2304}\, \varphi^{(6)}(z) + \cdots
\end{aligned}
:::

> The electrostatic potential of a round lens near the axis is fixed by the axial potential $\varphi(z)$ and its even derivatives.

The field components follow by differentiation, $\mathbf{E} = -\nabla \Phi$:

:::{math}
:label: eq_near_axis_field
\begin{aligned}
E_r(r, z) &= \frac{r}{2}\, \varphi''(z) - \frac{r^3}{16}\, \varphi^{(4)}(z) + \cdots, \\
E_z(r, z) &= -\varphi'(z) + \frac{r^2}{4}\, \varphi'''(z) - \cdots
\end{aligned}
:::

Close to the axis the radial field grows linearly with $r$, the defining property of a lens.
The $r^2$ term of @eq_near_axis_expansion is responsible for focusing, and the $r^4$ term for spherical aberration.

(magnetic-expansion)=
### Magnetic Lenses

The same argument holds for magnetic lenses, since in their current-free bore

$$
\nabla \times \mathbf{B} = 0, \qquad \nabla \cdot \mathbf{B} = 0,
$$

so $\mathbf{B} = -\mu_0 \nabla \psi$ with a magnetic scalar potential $\psi$ that again satisfies Laplace's equation.
Writing the axial field as $B(z) \equiv B_z(0, z) = -\mu_0\, \psi'(z)$, @eq_near_axis_expansion applied to $\psi$ gives

:::{math}
:label: eq_near_axis_magnetic
\begin{aligned}
B_z(r, z) &= B(z) - \frac{r^2}{4}\, B''(z) + \cdots, \\
B_r(r, z) &= -\frac{r}{2}\, B'(z) + \frac{r^3}{16}\, B'''(z) - \cdots
\end{aligned}
:::

The radial field $B_r$ appears wherever the axial field changes, at the entrance and exit of the lens, and this fringe field starts the electrons rotating about the axis ([](#magnetic-focusing)).

(fem-fields)=
## Validity of the Expansion

Let's check @eq_near_axis_expansion numerically on a simple electrode geometry, an [einzel lens](wiki:Einzel_lens) of three plates with a round bore, with the middle plate at a different voltage from the two grounded outer plates.
We compute its potential with the ring-charge solver in `lens_solvers.py`, described in [](#boundary-elements).
For now we only need two things from it: the potential $\Phi(r, z)$ at any point, and the exact derivatives $\varphi^{(n)}(z)$ on the axis.

```{code} python
from lens_solvers import RingBEM

mm = 1e-3
lens = RingBEM()
for z0, z1, v in [(-4.5 * mm, -3.5 * mm, 0.0), (-0.5 * mm, 0.5 * mm, -8000.0), (3.5 * mm, 4.5 * mm, 0.0)]:
    # each plate is the outline of its cross-section in the (r, z) half-plane
    outline = [(2 * mm, z0), (2 * mm, z1), (10 * mm, z1), (10 * mm, z0), (2 * mm, z0)]
    lens.electrode(outline, v, n=40, grade=0.5)
lens.electrode([(0, -30 * mm), (15 * mm, -30 * mm), (15 * mm, 30 * mm), (0, 30 * mm)], 0.0, n=120, grade=0.5)
lens.solve()

lens.potential(r, z)            # Phi(r, z) anywhere
lens.axial_derivative(z, n=4)   # the fourth derivative of phi(z), exact
```

:::{figure} #fig-w03-einzel
:label: fig_w03_einzel
Top: equipotentials inside the bore of an einzel lens whose middle plate (orange) is at −8 kV relative to the grounded outer plates (gray).
Bottom: the axial potential $\varphi(z)$ and its second derivative $\varphi''(z)$, which sets the radial field near the axis through @eq_near_axis_field.
:::

Inside the bore the equipotentials bulge toward the low-potential middle plate.
The force on an electron is $-e\mathbf{E}$, so by @eq_near_axis_field its radial part is $-\tfrac{e r}{2}\varphi''(z)$.
Around the middle electrode, where $\varphi''(z) > 0$, the force pushes electrons toward the axis, and near the outer plates, where $\varphi''(z) < 0$, it pushes them away.
Overall the lens focuses, as every electrostatic lens between two field-free regions does ([](#paraxial-always-positive)).

Now we truncate the series @eq_near_axis_expansion after the term in $r^{2N}$ and compare it with the potential the solver computes directly:

:::{figure} #fig-w03-expansion-error
:label: fig_w03_expansion_error
Largest difference along $z$ between the truncated expansion and the directly computed potential, as a function of distance from the axis in units of the bore radius, for truncations up to $r^2$ through $r^{10}$.
:::

Near the axis, each extra term gains several orders of magnitude, and at a tenth of the bore radius the expansion to $r^{10}$ agrees with the direct calculation to numerical precision.
Closer to the electrodes the gains shrink, and near the bore radius adding terms barely helps.

> A Taylor series converges only up to the nearest point where the function stops being analytic, which for a lens is the electrode surface, so the near-axis expansion describes the region well inside the bore, where the electrons are.

(lens-fields-widget)=
## Interactive Lens Fields

The widget below computes the potential of the einzel lens in the browser, with a slider for the voltage of each plate.
It shows the equipotentials, the axial potential and its second derivative, and the error of the truncated expansion along a line at a distance $r$ from the axis.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/lens-fields.html",
  cells: ["lensFields", "readoutView"],
}
:::

:::{tip} Things to try
1. Move the dashed line from near the axis to near the bore with the distance slider. Where along $z$ does the expansion fail first, and how quickly does each extra term stop helping?
2. Switch between the decelerating and accelerating einzel lens. The axial potential and its second derivative both change sign, yet both lenses focus. For a beam of a few kilovolts, which of the two would you expect to be stronger, and why?
3. Start from the immersion lens, where the beam leaves at a different potential than it enters. Find where $\varphi''(z)$ changes sign, and compare the field at the entrance and at the exit.
4. Set all three plates to the same voltage. The potential between the plates is then nearly uniform, and the field is concentrated where the beam enters and leaves the stack. Where would such an arrangement focus the beam?
:::

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w03-laplace-expansion.ipynb), which you can run and modify.
:::
