---
title: W05 Assignment
label: w05-assignment
numbering:
  enumerator: W05.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w05-assignment-starter.ipynb), which provides the paraxial tracing helper used on the [W05 pages](#w05-non-paraxial-ray-equations).

:::

## Derivations

::::{exercise} Third-order effects
:label: ex_w05_exact_equations

1. For a purely magnetic lens at expansion order 1, expand $w$ in @eq_exact_ray to second order in the slopes, and write down the third-order terms of the $x$ equation. These terms bend the order-1 rays of @fig_w05_traces.
2. A ray with image-side angle $\alpha$ crosses the axis $C_{s,i}\alpha^2$ before the Gaussian image. For a bundle with angles up to $\alpha_\mathrm{max}$, show that the bundle is narrowest three quarters of the way from the Gaussian image to the plane where its outermost rays cross the axis, with a quarter of its radius at the Gaussian image.
3. In a plane a distance $\Delta$ beyond the Gaussian image, the same ray lands at $\Delta\,\alpha + C_{s,i}\alpha^3$. For a cone filled uniformly in solid angle, find the $\Delta$ that minimizes the RMS radius, and the RMS radius there. Is it the plane of part 2?
::::

::::{exercise} Chromatic aberration
:label: ex_w05_chromatic

1. Electrons with the relative energy deviation $\delta = \Delta E/E$ cross a magnetic lens, so their relativistic potential is $\hat\Phi_0(1 + \kappa\delta)$. Show that, to first order in $\delta$, their deviation from the reference ray obeys the paraxial equation with the source term $\kappa\delta\, \eta^2 B^2 r / 4\hat\Phi_0$, and use @eq_aberration_green to derive @eq_cc_magnetic.
2. For an electrostatic lens (non-relativistic), an electron with the relative energy deviation $\delta$ moves in the potential $\varphi + \delta\varphi_o$, with $\varphi_o$ the potential at the object. Show that the source term is $\delta\,(\varphi_o/\varphi)\left(\varphi' r' / 2\varphi + \varphi'' r / 4\varphi\right)$, and integrate by parts once to arrive at @eq_cc_electrostatic. Why do the boundary terms vanish?
3. An objective lens has $C_s = C_c = 1.2$ mm, and the source has an energy spread of 0.7 eV. At which semi-angle is the blur $C_s \alpha^3$ equal to $C_c\, \alpha\, \kappa\,\Delta E / E$, at 200 kV and at 1 kV? Which aberration limits a low-voltage SEM?
::::

## Coding

::::{exercise} The disk of least confusion
:label: ex_w05_trajectories

Take a Schiske lens with $a$ = 1 mm and $k = 0.9$ at 1 kV, with a point object $20a$ in front of it.

1. Trace cones of rays at expansion orders 1 and 3, for semi-angles from 0.1 to 5 mrad, and plot their mean distance from the axis at the Gaussian image against the angle. Fit `C30` and compare the two orders.
2. For each semi-angle, find the plane where the bundle is narrowest, by the largest and by the mean distance from the axis. Check the result of @ex_w05_exact_equations for the first, and explain why the second gives a different plane.
::::

::::{exercise} Aberration integrals
:label: ex_w05_integrals

Use Glaser lenses at 200 kV with the object $20a$ upstream, as in @fig_w05_integral_vs_fit.

1. Implement @eq_cs_magnetic with the axial ray $h$ from the paraxial solver, and compare the image-side $C_s$ with the fitted `C30` and with `em_ray_tracer.theory.cs_integral`, for $k^2$ from 0.3 to 2.
2. Double the half-width $a$ at fixed $k^2$. How do the image position, the magnification, and $C_s$ change? Explain why, with the paraxial equation in the coordinate $z/a$.
3. For $k^2 = 1$, measure $C_c$ from two rays with the energy deviations $\delta = \pm 10^{-5}$ in their state, and compare it with @eq_cc_magnetic.
::::
