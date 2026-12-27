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

For imaging, the height of a ray at the image must depend only on its height at the object, not on its slope.
Consider a system with transfer matrix
$M = \begin{pmatrix} A & B \\ C & D \end{pmatrix}$.

1. Show that imaging requires $B = 0$, and that the magnification is then $A$.
2. A classmate argues: "The matrix of a thin lens, $\begin{pmatrix} 1 & 0 \\ -1/f & 1 \end{pmatrix}$, has $A = 1$, so its magnification does not depend on $f$." What is wrong with this argument?
3. Multiply out the matrix from an object a distance $v$ in front of a thin lens to a plane a distance $b$ behind it, and derive the lens equation @eq_lens_equation and the magnification $M = -b/v$.
4. Show that $AD - BC = 1$ for any sequence of drifts and thin lenses. What does this mean for the product of the lateral and angular magnifications?
::::

::::{exercise} Two consequences of the paraxial equation
:label: ex_w04_picht

1. Fill in the algebra of [](#paraxial-always-positive): substitute $r = R\,\varphi^{-1/4}$ into @eq_paraxial_electrostatic and derive the Picht equation @eq_picht.
2. Use the Picht equation to argue that an electrostatic lens between two field-free regions is converging, and explain why the argument fails for a lens that accelerates the beam from one potential to another (an immersion lens).
3. Derive the Helmholtz–Lagrange relation @eq_helmholtz_lagrange from @eq_wronskian.
4. A Schottky source has a virtual source of 20 nm diameter, seen at a semi-angle of 5 mrad at the 5 kV extractor potential. The beam is then accelerated to 200 kV and the source is demagnified onto the specimen to a spot of 2 nm. What is the semi-angle at the specimen?
::::

## Coding

::::{exercise} A unit-magnification doublet
:label: ex_w04_doublet

Use `em-ray-tracer` with two Glaser lenses of $a$ = 2 mm and $k^2 = 0.2$ at 30 kV, with the paraxial solver.
Overlapping fields are added together.

1. Compute the asymptotic focal length $f$ of a single lens.
2. Place the second lens a distance $d$ (center to center) behind the first. Find the $d$ for which the doublet is afocal: a ray that enters parallel to the axis leaves parallel to it ($C = 0$). Compare it with the thin-lens answer $d = 2f$ and explain the difference.
3. Show numerically that, at this separation, the magnification between any object plane and its (asymptotic) image is $-1$, for objects 10, 20, and 40 mm in front of the center of the first lens. Where are the images?
4. What is the total image rotation? Reverse the field of the second lens ($B_0 \to -B_0$) and repeat. Which result changes, and which would you expect not to? If the focusing changes too, explain why.
5. In this arrangement, the plane halfway between the lenses is the back focal plane of the first lens. For a crystalline specimen in the object plane, what forms there, and how does [](wiki:Friedel's_law) show up in it?
::::

::::{exercise} S/TEM ray diagrams
:label: ex_w04_stem_diagrams

The [EPFL TEM ray diagrams](https://www.epfl.ch/labs/lsme/tem-ray-diagrams/) (© 2025 Duncan T.L. Alexander, CC BY 4.0) show a column with three condenser lenses, a twin objective lens, and intermediate and projector lenses.

1. Build the column from `ThinLens`, `Aperture`, and `Plane` elements, reading positions and focal lengths off the diagrams, and trace ray diagrams for:
   - TEM bright-field imaging;
   - TEM selected-area diffraction;
   - STEM with a bright-field detector.
2. For each mode, list which lenses you changed, and use `system.transfer_map` to confirm that the planes you expect to be conjugate are conjugate ($B = 0$).
3. Explain how [](wiki:Helmholtz_reciprocity) relates TEM bright-field imaging to STEM bright-field imaging. What does an off-axis bright-field STEM detector correspond to in TEM?
::::
