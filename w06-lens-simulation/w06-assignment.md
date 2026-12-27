---
title: W06 Assignment
label: w06-assignment
numbering:
  enumerator: W06.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w06-assignment-starter.ipynb), which builds the electrodes and pole pieces used below and provides the parallel-beam tracing helpers of the [W06 pages](#w06-lens-properties).

:::

## Derivations

::::{exercise} Stencils, rings, and magnification
:label: ex_w06_stencils

1. Derive @eq_fd_stencil by replacing each derivative in the axisymmetric Laplace equation with a central difference. Use Taylor expansions to show that the error you make at each node is of order $h^2$.
2. Derive the axis stencil @eq_fd_axis. Use that $\Phi$ is even in $r$, so that $(1/r)\,\partial\Phi/\partial r \to \partial^2\Phi/\partial r^2$ as $r \to 0$, and approximate $\partial^2\Phi/\partial r^2$ at $r = 0$ using the node at $r = h$ and its mirror image at $r = -h$.
3. Use Coulomb's law to write down the potential on the axis of a ring of radius $a$ and charge $q$, and check that @eq_ring_potential reduces to it at $r = 0$. Then verify @eq_bem_derivatives for $n = 1$ and $n = 2$.
4. A weak magnetic lens has a focal length proportional to $\hat\Phi_0$. It images an object at a fixed distance with magnification $M$. Use the thin-lens equation to show that a relative change $\epsilon$ in $\hat\Phi_0$ moves the image by $(1 + |M|)^2 f\epsilon$, and hence that $C_{c,i} = (1 + |M|)^2 C_{c,\infty}$ with $C_{c,\infty} = f$.
::::

## Coding

::::{exercise} An einzel lens, two solvers, two modes
:label: ex_w06_einzel

Take the einzel lens of [W03](#fem-fields) (bore radius 2 mm, plates 1 mm thick and 3 mm apart, middle plate at −8 kV, 10 kV beam).

1. Solve it with `FDGrid` at $h$ = 0.1, 0.05 and 0.025 mm and with `RingBEM` at 20, 40 and 80 panels per side. Compare $\varphi''(0)$ and $\varphi''''(0)$ from each, differencing the grid values for the finite-difference solutions. Which solver converges faster, and why is the finite-difference convergence slower here than in @fig_w06_convergence?
2. Round the finite-difference axial potential at $h$ = 0.05 mm to 0.01 V and to 1 V, and pass each to `em-ray-tracer` with `RoundFieldLens.from_axial_samples`. Fit $C_{s,\infty}$ as in @fig_w06_cs_fit and compare with the boundary-element value. Plot $\varphi''''$ of the spline `em-ray-tracer` fitted in each case.
3. Now use a 1 keV beam and the same electrodes. For each mode, find the middle-plate voltage that gives $f$ = 20 mm, and compute $C_{s,\infty}$ and $C_{c,\infty}$ for both. Which mode would you choose, and what limits it?
4. Compute the surface field on the middle plate from the solved charge densities. Plot it along the outline of the plate, and show what happens to its maximum when you double and quadruple the number of panels. What is a sensible number to compare with a breakdown limit?
::::

::::{exercise} Magnetic pole pieces
:label: ex_w06_magnetic

The starter notebook builds ideal iron pole pieces with gap $S$ and bore diameter $d$ for one ampere-turn.

1. For $d$ = 10 mm and $S$ = 5, 10 and 20 mm, plot $B(z)$ at one ampere-turn, check that $\int B\,dz = \mu_0 NI$, and compare the full width at half maximum with $\sqrt{S^2 + 0.45\,d^2}$.
2. For each gap, sweep the excitation at 200 kV and plot $f/d$, $C_{s,\infty}/d$ and $C_{c,\infty}/d$ against $NI/\sqrt{\hat\Phi_0}$. Find the minimum focal length, the coefficients there, and the peak field on the axis there. Which gap would you choose for an objective lens?
3. Measure the image rotation with `system.larmor_angle` and compare it with $\eta\mu_0 NI/2\sqrt{\hat\Phi_0}$. Why does the rotation not depend on the gap?
4. Scale the $S = d$ lens down until the peak field at its minimum focal length is 2 T, at 200 kV and at 300 kV. What are the bore, the focal length, and $C_s$ then? What happens to the scaled lens if you keep increasing the excitation, and what would you need to describe it?
::::

::::{exercise} Design an einzel lens
:label: ex_w06_design

Design a three-plate einzel lens for a 1 keV beam with an asymptotic $C_{s,\infty}$ below 5 mm and $C_{c,\infty}$ below 2 mm.
The potential difference between neighboring electrodes, divided by their separation, may not exceed 10 kV/mm.
You may change the bore radius, the plate thickness, the gap, and the middle-plate voltage.

1. Show that at fixed voltages, scaling every dimension by a factor $s$ multiplies $f$, $C_{s,\infty}$ and $C_{c,\infty}$ by $s$ and divides the field between the plates by $s$. Use this to reduce the design to a search over the shape and the voltage ratio only, and explain which combination of $C_{s,\infty}$, the voltage, and the gap you need to minimize.
2. Find a design that meets the specification. Report its dimensions, voltages, $f$, $C_{s,\infty}$, $C_{c,\infty}$, and the field between the plates, and plot its equipotentials.
3. Send a uniformly filled parallel beam with an angle $\alpha = h_{\max}/f$ of 20 mrad through your lens. Plot the current density in the beam against radius at the focal plane and at planes before and after it, and find the plane where the RMS radius is smallest. Compare with the picture of the circle of least confusion in [W05](#through-focus).
4. *Optional.* How low can you push $C_{s,\infty}$ within the specification? What limits you?
::::
