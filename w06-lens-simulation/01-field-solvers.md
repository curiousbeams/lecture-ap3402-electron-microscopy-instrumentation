---
title: Computing Lens Fields
short_title: Field Solvers
label: w06-field-solvers
numbering:
  enumerator: W06.%s
---

Up to now our lenses have been either analytic models, such as the Glaser and Schiske fields, or fields computed by the solvers in `lens_solvers.py`, which we used without explaining.
Real lenses are often designed iteratively as follows: we propose a geometry of electrodes or pole pieces, compute its field, trace rays through it, and change the geometry until the lens meets its specifications.
On this page we develop simple versions of the field solvers used in practice and test their accuracy.
On the [next page](#w06-lens-properties) we turn these computed fields into focal lengths and aberration coefficients.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Compute the potential of a round electrode geometry with the finite-difference and the boundary-element method.
2. Assess the accuracy of a computed axial potential and its derivatives against an exact solution.
3. Explain why noise in a sampled axial potential is amplified in the aberration coefficients.
4. Calculate the axial field of a magnetic lens with ideal iron pole pieces.
:::

(simulation-workflow)=
## The Simulation Workflow

A lens simulation has four main steps.

1. **Geometry.** The shapes of the electrodes or pole pieces, and their voltages or excitations.
2. **Field.** The potential in the space around them, together with its derivatives.
3. **Paraxial rays.** The two fundamental rays, and from them the focal length, the image position, and the magnification ([W04](#fundamental-rays)).
4. **Aberrations.** Either from integrals over the paraxial rays ([W05](#cs-integrals)) or by tracing non-paraxial rays and fitting.

(three-methods)=
## Methods for Solving Laplace's Equation

In the space between the electrodes, the potential satisfies Laplace's equation, and the electrodes fix its value on their surfaces.
There are three common ways to solve this problem numerically.

- **[Finite differences](wiki:Finite_difference_method) (FD).** 
    Tile space with a regular grid and compute the derivatives in Laplace's equation by differences between neighboring nodes. 
    Each node's potential becomes a weighted average of its neighbors'. 
    The method is simple and fast, but a uniform grid struggles to tile real lens geometries.
- **[Finite elements](wiki:Finite_element_method) (FEM).** 
    Divide space into small elements, and solve for the potential that minimizes the field energy $\tfrac{1}{2}\int \varepsilon\, \nabla\Phi\cdot\nabla\Phi\, dV$. 
    Because the energy contains material properties, the method also handles iron of finite, field-dependent permeability, which makes it the standard tool for magnetic lenses.
- **[Boundary elements](wiki:Boundary_element_method) (BEM)**, also called the charge density method.
    Place unknown charges on the electrode surfaces and choose them so that every electrode is at its voltage. 
    The potential anywhere then follows from Coulomb's law. 
    There is no grid or mesh, and the potential and its derivatives are smooth everywhere.

For round lenses, all three are used in the two dimensions $(r, z)$.
A three-dimensional calculation with the same computer resources is far less accurate, and electron optics needs fields accurate enough to place electrons in the image to within a fraction of a nanometer after centimeters of travel.
For pedagogical purposes, we implement simple FD and BEM solvers, both short enough to read in full in the [solver source](#appendix-lens-solvers).

(finite-differences)=
## Finite Differences

For a potential that does not depend on the azimuth, Laplace's equation in cylindrical coordinates is

$$
\frac{\partial^2\Phi}{\partial r^2} + \frac{1}{r}\frac{\partial\Phi}{\partial r} + \frac{\partial^2\Phi}{\partial z^2} = 0.
$$

On a grid with spacing $h$, node $(i, j)$ sits at $r = ih$ and $z = jh$.
Replacing each derivative by a central difference gives

:::{math}
:label: eq_fd_stencil
\left(1 + \frac{1}{2i}\right)\Phi_{i+1,j} + \left(1 - \frac{1}{2i}\right)\Phi_{i-1,j} + \Phi_{i,j+1} + \Phi_{i,j-1} - 4\Phi_{i,j} = 0,
:::

so each node is a weighted average of its four neighbors, with the outer neighbor weighted more because a ring at larger radius has more area.
On the axis, $i = 0$, the term $(1/r)\,\partial\Phi/\partial r$ becomes $\partial^2\Phi/\partial r^2$ by symmetry, and the stencil becomes

:::{math}
:label: eq_fd_axis
4\,\Phi_{1,j} + \Phi_{0,j+1} + \Phi_{0,j-1} - 6\,\Phi_{0,j} = 0.
:::

Nodes inside an electrode, and on the outer edges of the box, have a fixed potential.
Writing @eq_fd_stencil or @eq_fd_axis for every free node gives one sparse linear system, which `FDGrid.solve` solves with a sparse direct solver.

:::{note} Direct solve or iteration
:class: dropdown
Older programs, and the course reader's appendix, instead sweep the grid repeatedly, replacing each node by the weighted average of its neighbors until nothing changes.
Both give the same answer, but the direct solve is exact to rounding error, while the iteration stops at a tolerance.
:::

On this page we solve the einzel lens of [W03](#fem-fields), shown in @fig_w06_geometry: three plates with a bore of radius 2 mm, 1 mm thick and 3 mm apart, the middle one at −8 kV, inside a grounded box.

:::{figure} #fig-w06-geometry
:label: fig_w06_geometry
The einzel lens of [W03](#fem-fields) in the $(r, z)$ half-plane.
Left: three plates (gray) inside a grounded box (dashed), which is the edge of the finite-difference grid and the can of the boundary-element model.
Right: equipotentials near the plates, every 500 V, from the boundary-element solution.
:::

```{code} python
from lens_solvers import FDGrid

mm = 1e-3
grid = FDGrid(r_max=15 * mm, z_min=-30 * mm, z_max=30 * mm, h=0.05 * mm)
for z0, z1, v in [(-4.5 * mm, -3.5 * mm, 0.0), (-0.5 * mm, 0.5 * mm, -8000.0), (3.5 * mm, 4.5 * mm, 0.0)]:
    grid.electrode((2 * mm, 10 * mm), (z0, z1), v)   # plates: bore radius 2 mm, outer radius 10 mm
grid.boundary(0.0)                                    # a grounded box
phi = grid.solve()                                    # potential at every node
axial = grid.axial_potential()                        # phi(r = 0, z) at grid.z
```

(boundary-elements)=
## Boundary Elements

A round electrode is a surface of revolution, so we describe it by its outline in the $(r, z)$ half-plane and split the outline into short straight panels.
Each panel carries a uniform surface charge density $\sigma_j$, which makes it a band of rings.
A ring of radius $a$ at height $z'$ carrying charge $q$ produces the potential

:::{math}
:label: eq_ring_potential
\begin{aligned}
\Phi(r, z) &= \frac{q}{4\pi\varepsilon_0}\, \frac{2}{\pi}\, \frac{K(m)}{\sqrt{(r + a)^2 + (z - z')^2}}, \\
m &= \frac{4ar}{(r + a)^2 + (z - z')^2},
\end{aligned}
:::

where $K$ is the [complete elliptic integral](wiki:Elliptic_integral) of the first kind.
Requiring the potential at the midpoint of every panel to equal its electrode's voltage gives a dense linear system $G\boldsymbol{\sigma} = \mathbf{V}$, in which $G_{ij}$ is the potential at the midpoint of panel $i$ due to unit charge density on panel $j$.

:::{note} The diagonal entries
:class: dropdown
The diagonal entries need care, because $K(m)$ diverges logarithmically when the point approaches the ring, as it does on the panel itself.
The solver integrates that logarithm analytically and the rest by Gaussian quadrature.
:::

On the axis, $m = 0$ and $K = \pi/2$, so the axial potential is a sum of simple terms over the rings $(a_k, z_k)$ of every panel,

:::{math}
:label: eq_bem_axial
\varphi(z) = \sum_k \frac{c_k}{\sqrt{a_k^2 + (z - z_k)^2}},
:::

with $c_k$ proportional to the charge of ring $k$.
Every derivative of @eq_bem_axial is known in closed form,

:::{math}
:label: eq_bem_derivatives
\frac{d^n}{dz^n}\, \frac{1}{\sqrt{a^2 + u^2}} = \frac{(-1)^n\, n!\, P_n\!\left(u/\sqrt{a^2 + u^2}\right)}{\left(a^2 + u^2\right)^{(n+1)/2}},
\qquad u = z - z_k,
:::

with $P_n$ the Legendre polynomial of degree $n$.
So once the charges are known, the derivatives of the axial potential are as accurate as the potential itself.

```{code} python
from lens_solvers import RingBEM

bem = RingBEM()
for z0, z1, v in [(-4.5 * mm, -3.5 * mm, 0.0), (-0.5 * mm, 0.5 * mm, -8000.0), (3.5 * mm, 4.5 * mm, 0.0)]:
    outline = [(2 * mm, z0), (2 * mm, z1), (10 * mm, z1), (10 * mm, z0), (2 * mm, z0)]
    bem.electrode(outline, v, n=40, grade=0.5)        # 40 panels per side, packed toward the corners
bem.electrode([(0, -30 * mm), (15 * mm, -30 * mm), (15 * mm, 30 * mm), (0, 30 * mm)], 0.0, n=120)  # grounded can
bem.solve()
bem.axial_derivative(z, 4)                            # phi''''(z), exact
bem.potential(r, z)                                   # Phi(r, z) anywhere
```

The potential of a set of charges goes to zero at infinity, so every grounded electrode has to be included explicitly, here the can around the lens.
The finite-difference grid, in contrast, needs a closed box with a boundary condition on every edge.

(solver-tests)=
## Testing the Solvers

The two-tube [immersion lens](#classic-geometries) is one of the few geometries with an exact solution, so it is our test case.
@fig_w06_convergence compares both solvers with it.
The error of the finite-difference potential falls as $h^2$, as a central-difference scheme should, so halving the grid spacing makes the answer four times more accurate and the system four times larger.
The boundary-element potential and its fourth derivative both converge at second order in the number of panels.

:::{figure} #fig-w06-convergence
:label: fig_w06_convergence
Error of the two solvers against the exact potential of two tubes of radius $R$ at 0 V and 1000 V, on the axis from $0.2R$ to $2.5R$ from the junction.
Left: finite differences, against nodes per tube radius.
Right: boundary elements, against panels per tube, for the potential and its fourth derivative.
:::

(derivatives-matter)=
## Accuracy of the Derivatives

The paraxial equation of an electrostatic lens needs $\varphi$, $\varphi'$, and $\varphi''$.
The [aberration integrals](#cs-integrals) need $\varphi''''$, and so does non-paraxial tracing at expansion order 3.
Any error in the axial potential is amplified by every derivative we take of it.

@fig_w06_derivatives shows $\varphi''''$ of the einzel lens of [W03](#fem-fields) computed four ways, of which the boundary-element solution gives it in closed form.
Differencing the finite-difference solution four times gives almost the same curve, because the direct solve leaves an error that varies smoothly along the axis, and the derivatives of a smooth error stay small.
Random errors in the samples behave differently, and rounding the samples to 0.01 V, about the precision of a field exported with six significant digits, adds noise that each derivative amplifies by a factor of order $1/h$, so that four derivatives turn a 0.01 V error into an error in $\varphi''''$ almost half the size of $\varphi''''$ itself.
Iterative solvers stopped at a tolerance, and irregular finite-element meshes, produce the same kind of noise.

:::{figure} #fig-w06-derivatives
:label: fig_w06_derivatives
Fourth derivative of the axial potential of the einzel lens of [W03](#fem-fields) (middle plate at −8 kV).
The finite-difference grid has $h$ = 0.05 mm.
The B-spline is the fit that `em-ray-tracer` makes to any sampled field.
:::

`em-ray-tracer` handles sampled fields by fitting a B-spline to them, which smooths the noise at the cost of some bias where the field changes quickly.
For the rounded samples in @fig_w06_derivatives, the spline brings the error down to 7%.

> Before trusting aberration coefficients computed from a numerical field, it is good practice to plot the fourth derivative of the axial potential, to see how noisy it is.

(ideal-iron)=
## Magnetic Lenses with Ideal Iron

In the space between the pole pieces of a magnetic lens there is no current, so the magnetic field is the gradient of a scalar potential, $\mathbf{H} = -\nabla\psi$, and $\psi$ obeys Laplace's equation.
Ampère's law states that the line integral of $\mathbf{H}$ around the coil equals the current it encloses, $NI$.
If the iron is ideal, with infinite permeability, $\mathbf{H}$ vanishes inside it, so each pole piece is a surface of constant $\psi$, and the two pole pieces differ by $NI$.

The magnetic problem can then be mapped to the electrostatic one with $\pm NI/2$ in place of the electrode voltages, and the same solvers apply.
The axial field is $B(z) = -\mu_0\, \psi'(z)$.

@fig_w06_magnetic_field shows the result for a lens with a bore of diameter $d = 10$ mm and a gap of $S = 10$ mm between the pole pieces.
Three numbers check the solution:

- the integral of $B$ along the axis is $\mu_0 NI$ to four digits, as Ampère's law requires;
- the full width at half maximum of $B(z)$ is 11.4 mm, close to the effective length $\sqrt{S^2 + 0.45\,d^2}$ = 12.0 mm that the course reader quotes for such lenses;
- a Glaser field with the same peak and width has 39% more area under it, because of its long tails, so fitting a Glaser model by its width overestimates the focusing.

:::{figure} #fig-w06-magnetic-field
:label: fig_w06_magnetic_field
Top: surfaces of constant magnetic scalar potential $\psi$ between two ideal iron pole pieces (gray) with $S = d = 10$ mm. The field lines cross them at right angles.
Bottom: the axial field, and a Glaser field with the same peak and full width at half maximum.
:::

The peak field is 104 µT per ampere-turn, so a peak of 1 T takes about 9600 ampere-turns, and real iron saturates near 2 T.
Before the field between the pole pieces reaches that value, the pole tips and the narrowest parts of the yoke saturate, and the field spreads out along the axis.
Describing that needs a finite-element calculation with field-dependent permeability, which is beyond our two solvers.
For excitations well below saturation, the ideal-iron model is a good description of the field near the axis.

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w06-field-solvers.ipynb).
:::
