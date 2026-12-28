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
Start from the [starter notebook](../notebooks/w06-assignment-starter.ipynb), which builds the electrodes used below and provides the parallel-beam tracing helpers of the [W06 pages](#w06-lens-properties).

:::

## Derivations

::::{exercise} Stencils and rings
:label: ex_w06_stencils

1. Show with Taylor expansions that @eq_fd_stencil approximates the axisymmetric Laplace equation with an error of order $h^2$ at each node.
2. Derive both stencils again by finite volumes: apply Gauss's theorem to a ring cell with walls at $r_{i\pm1/2}$ and $z_{j\pm1/2}$, and to a disk of radius $h/2$ on the axis. Do you get @eq_fd_stencil and @eq_fd_axis?
3. Show that @eq_ring_potential reduces on the axis to the Coulomb potential of a ring of radius $a$ and charge $q$, and verify @eq_bem_derivatives for $n = 1$ and $n = 2$.
::::

::::{exercise} Scaling a magnetic lens
:label: ex_w06_scaling

1. For pole pieces of a given shape, show from the paraxial equation that $f/d$ depends on $NI$ and $\hat\Phi_0$ only through the excitation parameter $NI/\sqrt{\hat\Phi_0}$.
2. Scale every dimension of an ideal-iron lens by $s$ at a fixed excitation. Show that $B(z)$ becomes $B(z/s)/s$, so that $f$, $C_{s,\infty}$, and $C_{c,\infty}$ are multiplied by $s$ and the peak field by $1/s$.
3. The lens of @fig_w06_magnetic_properties reaches its minimum focal length, about $0.6\,d$, with a peak field of 0.7 T at 200 kV. If the iron saturates at 2 T, how far can it be scaled down, and what are its bore and focal length then?
::::

## Coding

::::{exercise} An einzel lens, two solvers, two modes
:label: ex_w06_einzel

Take the einzel lens of [W03](#fem-fields) (bore radius 2 mm, plates 1 mm thick and 3 mm apart, middle plate at −8 kV, 10 kV beam).

1. Solve it with `FDGrid` at $h$ = 0.1, 0.05, and 0.025 mm and with `RingBEM` at 20, 40, and 80 panels per side, and compare $\varphi''(0)$ and $\varphi''''(0)$. Which solver converges faster, and why?
2. Round the finite-difference axial potential at $h$ = 0.05 mm to 0.01 V and to 1 V. For each, compute $\varphi''''(0)$ from the samples by finite differences, and the $C_{s,\infty}$ fitted as in @fig_w06_cs_fit after passing them to `RoundFieldLens.from_axial_samples`, and compare both with the boundary-element values. Why is one of them far more sensitive to the rounding than the other?
3. For a 1 keV beam, find the middle-plate voltage of each mode that gives $f$ = 20 mm, and compare their $C_{s,\infty}$ and $C_{c,\infty}$. Which mode would you choose?
::::


::::{exercise} Design an einzel lens
:label: ex_w06_design

Design a three-plate einzel lens for a 1 keV beam with $C_{s,\infty}$ below 5 mm and $C_{c,\infty}$ below 2 mm, with at most 10 kV/mm between neighboring electrodes.
Keep the shape of the plates fixed, $R/2$ thick with gaps of $1.5R$ for a bore radius $R$, and keep the starter's outer radius of the plates and its grounded can, which lie far outside the bore.
You may change $R$ and the middle-plate voltage.

1. Show that scaling every dimension by $s$ at fixed voltages multiplies $f$, $C_{s,\infty}$, and $C_{c,\infty}$ by $s$ and divides the field between the plates by $s$. Why does this hold only approximately here?
2. At $R$ = 1 mm, compute $C_{s,\infty}$, $C_{c,\infty}$, and the field for a range of middle-plate voltages in both modes, and use part 1 to choose $R$ and the voltage. Trace your design at its real size to check that it meets the specification, report its dimensions, voltages, $f$, $C_{s,\infty}$, $C_{c,\infty}$, and field, and plot its equipotentials.
3. Trace a uniformly filled parallel beam at $\alpha$ = 20 mrad through your lens, and find the plane where its RMS radius is smallest. Compare it with [W05](#through-focus).
::::
