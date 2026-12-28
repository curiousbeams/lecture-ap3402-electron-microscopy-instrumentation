---
title: W04 Assignment
label: w04-assignment
numbering:
  enumerator: W04.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w04-assignment-starter.ipynb).

:::

## Derivations

::::{exercise} Transfer matrices and the lens equation
:label: ex_w04_transfer_matrix

Consider a system with transfer matrix $M = \begin{pmatrix} A & B \\ C & D \end{pmatrix}$.

1. Multiply out the matrix from an object a distance $v$ in front of a thin lens to a plane a distance $b$ behind it, and use $B = 0$ to derive the lens equation @eq_lens_equation and $M = -b/v$.
2. Show that any system with $AD - BC = 1$ and $C \neq 0$ acts as a thin lens of focal length $-1/C$ between two drifts, and find their lengths from $A$, $C$, and $D$. Where are the principal planes?
3. Derive the transfer matrix of a region of length $L$ with a uniform accelerating field, from $\varphi_1$ to $\varphi_2$ (non-relativistic, and without the fields at its ends), and check that its determinant agrees with @eq_wronskian.
::::

::::{exercise} Weak lenses and immersion lenses
:label: ex_w04_picht

1. In a weak einzel lens, $R$ barely changes inside the field. Integrate @eq_picht once across the field to show that $1/f \approx \tfrac{3}{16}\int (\varphi'/\varphi)^2\, dz$.
2. Apply the first form of @eq_wronskian to a ray that enters parallel to the axis and one that leaves parallel to it, and show that an immersion lens has $f_i/f_o = \sqrt{\hat\varphi_i/\hat\varphi_o}$.
3. A Schottky source has a virtual source of 20 nm diameter at a semi-angle of 5 mrad and 5 kV. The beam is accelerated to 200 kV, and the source is imaged onto the specimen as a 2 nm spot. What is the semi-angle at the specimen?
::::

## Coding

::::{exercise} A unit-magnification doublet
:label: ex_w04_doublet

Use `em-ray-tracer` with two Glaser lenses of $a$ = 2 mm and $k^2 = 0.2$ at 30 kV, with the paraxial solver.
Overlapping fields are added together.

1. Find the center-to-center distance $d$ at which the doublet is afocal ($C = 0$), and compare it with the thin-lens answer $2f$, where $f$ is the asymptotic focal length of one lens.
2. Show that at this $d$, objects 10, 20, and 40 mm in front of the first lens are imaged with the magnification $-1$. Where are the images? Find them from the transfer matrix, because `gaussian_image` returns the last real crossing of the axial ray, which for a virtual image is the intermediate image between the lenses.
3. What is the total image rotation? Reverse the field of the second lens, and explain what changes.
::::

::::{exercise} S/TEM ray diagrams
:label: ex_w04_stem_diagrams

The [EPFL TEM ray diagrams](https://www.epfl.ch/labs/lsme/tem-ray-diagrams/) (© 2025 Duncan T.L. Alexander, CC BY 4.0) show a column with three condenser lenses, a twin objective lens, and intermediate and projector lenses.
The S/TEM column of the [electron-column widget](#column-widget) draws the same diagrams, and this exercise reproduces them with `em-ray-tracer`.

1. Build the column from `ThinLens`, `Aperture`, and `Plane` elements, reading positions and focal lengths off the diagrams, and trace ray diagrams for:
   - TEM bright-field imaging;
   - TEM selected-area diffraction;
   - STEM with a bright-field detector.
2. For each mode, list which lenses you changed, and use `system.transfer_map` to confirm that the planes you expect to be conjugate are conjugate ($B = 0$).
::::
