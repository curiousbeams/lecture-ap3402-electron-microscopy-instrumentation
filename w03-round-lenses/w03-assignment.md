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

1. A slit lens has a potential $\Phi(x, z)$ that does not depend on $y$. Write it as a series in $x$, find the recursion for its coefficients, and explain why its $x^2$ term is twice the $r^2$ term of a round lens with the same $\varphi(z)$.
2. Without the scalar potential, apply $\nabla\cdot\mathbf{B} = 0$ to a thin disk of radius $r$ and thickness $dz$ on the axis, and show that $B_r \approx -\tfrac{r}{2}B'(z)$ near the axis.
3. For the Glaser field @eq_glaser at its center, how large are the $r^4$ and $r^6$ terms of $B_z$ at $r = a/4$, relative to the $r^2$ term? When is truncating after $r^2$ justified?
::::

## Coding

::::{exercise} Where does the expansion break down?
:label: ex_w03_breakdown

The starter notebook builds the [einzel lens](#fem-fields) of the lecture notes with `lens_solvers.RingBEM`.

1. Plot the computed potential $\Phi(r, z)$ and its expansion truncated after $r^2$, $r^4$, and $r^6$, along $z$, at $r$ = 0.25, 0.5, 0.75, and 0.9 of the bore radius.
2. At what radius does each truncation reach an error of 1% of the middle-electrode voltage? Does it fail first where $r$ is large, or where $|\varphi''|$ is?
3. Halve the bore radius and repeat part 2. How does the radius of validity scale?
::::

::::{exercise} Magnetic lens scaling and rotation
:label: ex_w03_magnetic

Use `em-ray-tracer` for this exercise.

1. Show that narrowing the Glaser field at fixed $B_0$ raises $|B''(0)|$ but weakens the lens in the thin-lens limit, and check the scaling of $1/f$ with $B_0$ and $a$ with `OpticalSystem.focal_length` at 30 kV.
2. Compute the image rotation of a top-hat field, a constant $B$ over a length $L$, from @eq_larmor_angle_preview.
3. Trace the smooth top-hat of the starter notebook, and compare its rotation and focal length with part 2 and with Busch's formula @eq_busch. Since $B_r = 0$ inside, where does the focusing come from?
::::

:::{tip} Further questions to think about (not graded)
- Draw by hand the equipotentials and field lines of an accelerating einzel lens, a decelerating one, and a magnetic lens, and sketch an electron trajectory through each. Can you see from your drawings why all three converge?
- Why is a miniaturized magnetic lens a poor lens, while a miniaturized electrostatic lens can be a good one?
:::
