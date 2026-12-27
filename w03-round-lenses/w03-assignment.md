---
title: W03 Assignment
label: w03-assignment
numbering:
  enumerator: W03.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w03-assignment-starter.ipynb), which sets up the imports and the lens of Exercise [](#ex_w03_breakdown).

:::

## Derivations

::::{exercise} Deflection between parallel plates
:label: ex_w03_deflector

An electron with beam potential $\Phi_0$ enters the gap between two parallel plates of length $L$ along the axis.
The plates have a uniform transverse field $E$ between them and none outside.

1. Show that, for small angles, the electron leaves the plates deflected by $\alpha = E L / (2\Phi_0)$ ([%s](#eq_deflector_angle)).
2. Where does the outgoing ray, extended backward, cross the axis? Why is this point useful when you combine two deflectors?
3. How does the result change if you use the relativistic momentum? Express your answer in terms of $\hat\Phi_0$.
::::

::::{exercise} Higher orders of the near-axis expansion
:label: ex_w03_expansion

1. Starting from the recursion for $a_n(z)$ in [](#analytical-expansion), write out the expansion of $\Phi(r, z)$ up to $r^8$, and check the coefficient $-1/2304$ of the $r^6$ term.
2. Derive the expansions of $B_z(r, z)$ and $B_r(r, z)$ in @eq_near_axis_magnetic from the magnetic scalar potential, up to $r^4$ and $r^3$.
3. For the Glaser field @eq_glaser, compute $B''(0)$, $B^{(4)}(0)$, and $B^{(6)}(0)$. At the lens center and at $r = a/4$, how large are the $r^4$ and $r^6$ terms of $B_z$ relative to the $r^2$ term?
4. Under what physical conditions is truncating after the $r^2$ term justified?
::::

## Coding

::::{exercise} Where does the expansion break down?
:label: ex_w03_breakdown

The starter notebook builds the [einzel lens](#fem-fields) of the lecture notes with `lens_solvers.RingBEM`.

1. Plot the directly computed potential $\Phi(r, z)$ and the expansion truncated after $r^2$, $r^4$, and $r^6$, along $z$, at $r$ = 0.25, 0.5, 0.75, and 0.9 of the bore radius.
2. At what radius does each truncation reach an error of 1% of the middle-electrode voltage?
3. Does the expansion fail first near the center of the lens, or near the electrodes? Does the failure follow large $r$, or large $|\varphi''(z)|$?
4. Halve the bore radius and repeat 2. How does the radius of validity scale?
::::

::::{exercise} Magnetic lens scaling and rotation
:label: ex_w03_magnetic

Use `em-ray-tracer` for this exercise.

1. Show analytically that narrowing the Glaser field at fixed $B_0$ increases its peak curvature $|B''(0)|$, but weakens the lens in the thin-lens limit. Then verify the scaling of $1/f$ with $B_0$ and $a$ numerically with `RoundFieldLens.glaser` and `OpticalSystem.focal_length`, at 30 kV.
2. A "top-hat" lens has a constant field $B$ over a length $L$. Compute its total image rotation from @eq_larmor_angle_preview.
3. Build a smooth approximation of the top-hat field with `RoundFieldLens.from_axial_analytical`, for example $B(z) = \tfrac{B}{2}\left[\tanh\tfrac{z + L/2}{w} - \tanh\tfrac{z - L/2}{w}\right]$ with $w \ll L$. Compare its traced rotation and focal length with your result from 2 and with Busch's formula @eq_busch.
4. The field is constant inside the lens, so $B_r = 0$ there. Explain where the focusing comes from.
::::

:::{tip} Further questions to think about (not graded)
- Draw by hand the equipotentials and field lines of an accelerating einzel lens, a decelerating one, and a magnetic lens, and sketch an electron trajectory through each. Can you see from your drawings why all three converge?
- Why is a miniaturized magnetic lens a poor lens, while a miniaturized electrostatic lens can be a good one?
:::
