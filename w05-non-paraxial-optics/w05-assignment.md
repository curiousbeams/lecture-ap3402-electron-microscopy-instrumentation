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

::::{exercise} From the exact to the paraxial ray equation
:label: ex_w05_exact_equations

1. Use the Cartesian expansion @eq_cartesian_expansion at order 1 to write $E_x$, $E_z$, $B_x$, $B_y$ and $B_z$ near the axis of a round lens, and show that keeping only the terms linear in $x$, $y$, $x'$ and $y'$ in @eq_exact_ray gives the lab-frame [paraxial equations](#w04-paraxial-ray-equation).
2. For a purely magnetic lens at expansion order 1, expand $w$ to second order in the slopes and write down all third-order terms of the $x$ equation. These terms produce the order-1 points of @fig_w05_cubic.
3. Argue from symmetry that a round lens has no second-order aberrations. (Hint: what happens to @eq_exact_ray when you replace $(x, y)$ by $(-x, -y)$?)
4. @eq_exact_ray uses $z$ as the independent variable. Which electron trajectories can it not describe? Name an electron-optical element in which such trajectories occur.
::::

::::{exercise} Chromatic aberration
:label: ex_w05_chromatic

1. A magnetic lens is traversed by electrons whose relativistic potential is $\hat\Phi_0(1 + \epsilon)$ instead of $\hat\Phi_0$, with $\epsilon \ll 1$. Show that, to first order in $\epsilon$, the deviation from the reference ray obeys the paraxial equation with a source term $\epsilon\, \eta^2 B^2 r / 4\hat\Phi_0$.
2. Use @eq_aberration_green to derive @eq_cc_magnetic.
3. Repeat for an electrostatic lens (non-relativistic). Show that the source term is $\epsilon\left(\varphi' r' / 2\varphi + \varphi'' r / 4\varphi\right)$, with $\epsilon$ the relative change of the beam potential, and integrate by parts once to arrive at @eq_cc_electrostatic. Why do the boundary terms vanish?
4. An objective lens has $C_s = C_c = 1.2$ mm, and the source has an energy spread of 0.7 eV. At which semi-angle is the spherical aberration blur $C_s \alpha^3$ equal to the chromatic blur $C_c\, \alpha\, \Delta\hat\Phi_0 / \hat\Phi_0$ at 200 kV? And at 1 kV? What does this tell you about which aberration limits a low-voltage SEM?
::::

## Coding

::::{exercise} Ray trajectories and the circle of least confusion
:label: ex_w05_trajectories

Take a Schiske lens with $a$ = 1 mm and $k = 0.9$ at 1 kV, with a point object $20a$ in front of it.

1. Find the Gaussian image plane with the paraxial solver. Then trace cones of rays from the object point with `ODESolver.nonparaxial` at expansion orders 1 and 3, for semi-angles from 0.1 to 5 mrad, and plot the mean distance from the axis at the Gaussian image against the angle. Fit `C30` and compare.
2. For each semi-angle, find the plane where the bundle is narrowest, measured by the largest distance of any ray from the axis. Show that it moves upstream of the Gaussian image in proportion to $\alpha^2$.
3. Show that the smallest bundle lies three quarters of the way from the Gaussian image to the plane where the outermost rays cross the axis, and that its radius is a quarter of the radius at the Gaussian image. Derive both numbers from the third-order picture, in which a ray with image-side angle $\alpha$ crosses the axis $C_{s,i}\alpha^2$ before the Gaussian image.
4. Repeat part 2 with the mean distance from the axis instead of the largest. Is the narrowest plane in the same place? Which measure would you use to describe a probe, and why?
::::

::::{exercise} Aberration integrals
:label: ex_w05_integrals

Use Glaser lenses at 200 kV with the object $20a$ upstream, as in @fig_w05_integral_vs_fit.

1. Implement the magnetic integral @eq_cs_magnetic, using the axial ray $h$ from the paraxial solver and the field derivatives from `lens.axial_derivative`. Compare the image-side $C_s$ with the fitted `C30` for $k^2$ from 0.3 to 2.
2. Double the half-width $a$ at fixed $k^2$, keeping the object at $20a$. How do the image position, the magnification and $C_s$ change? Explain the result by rewriting the paraxial equation in the dimensionless coordinate $z/a$.
3. Keep the lens fixed at $k^2 = 1$ and move the object from $10a$ to $200a$ upstream. Plot $C_{s,o}$ and $C_{s,i}$ against the object distance. Which one approaches a constant, and what does that constant describe?
4. `em-ray-tracer` does not use the energy column $\delta$ of the ray state yet. Measure $C_c$ for the lens of part 3, with the object at $20a$, by tracing the same ray at the beam voltages $V(1 \pm \delta)$, and compare with @eq_cc_magnetic. Do not forget the factor $\kappa$.
::::
