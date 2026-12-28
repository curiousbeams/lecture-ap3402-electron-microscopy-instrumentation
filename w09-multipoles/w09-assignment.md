---
title: W09 Assignment
label: w09-assignment
numbering:
  enumerator: W09.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w09-assignment-starter.ipynb).
It provides a Fourier analysis of a wall potential, the power of a thin multipole, a helper that traces a parallel beam, and the block quadrupole of @fig_w09_quadrupole.

:::

## Derivations

::::{exercise} Multipole fields
:label: ex_w09_fields

1. A round, parallel beam of radius $r_b$ passes a thin quadrupole, $\Delta w' = -K\bar w$ with real $K$. Show that a distance $\ell$ behind it the beam is an ellipse with semi-axes $r_b|1 \pm K\ell|$. What does a thin hexapole, $\Delta w' = -K\bar w^2$, make of the edge of the beam?
2. Four electrodes without gaps, each covering a quarter of the wall, are driven as a quadrupole at $\pm U$. Use @eq_electrode_harmonics to find their harmonics, and show that the first unwanted one has a third of the quadrupole's strength at the bore wall. How strong is it, relative to the quadrupole, at half the bore?
3. Derive @eq_quad_beta from @eq_thin_multipole, and evaluate $\beta L$ and the focal lengths in both planes for $\phi_2$ = 50 V, $a$ = 2 mm, and $L$ = 10 mm, in a 20 kV beam. Is the weak-lens formula good enough here?
::::

## Coding

::::{exercise} Electrodes and harmonics
:label: ex_w09_electrodes

Use eight electrodes of equal width, centered at $\varphi_k = (k - \tfrac12)\,45°$, with thin gaps between them.

1. Choose the voltages for a quadrupole that focuses in the horizontal plane, and compute its harmonics up to $n = 15$. Which is the first unwanted multipole, and how strong is it at half the bore radius?
2. Drive the electrodes as a dipole along $x$, with $\pm U_1$ on the four electrodes next to the $y$ axis and $\pm U_2$ on the four next to the $x$ axis, and show that $n = 3$ and $n = 5$ vanish at $U_2/U_1 = 1 + \sqrt 2$.
3. Make the harmonics of part 1 a thin quadrupole and dodecapole, 10 mm long, for a bore radius of 2 mm, ±10 V, and a 5 kV beam. Trace parallel beams of radius 0.2, 0.5, and 0.8 mm to the line focus. Up to which radius can you ignore the dodecapole?
::::

::::{exercise} Quadrupole optics
:label: ex_w09_quadrupole

1. Reproduce the right panel of @fig_w09_quadrupole with the block quadrupole of the starter notebook, and find the $\beta L$ at which a Gaussian profile with the same $\int b_2\,dz$ and a full width at half maximum equal to $L$ changes the focal length in $x$ by more than 5%.
2. Add a third quadrupole to the doublet of @fig_w09_doublet to make a symmetric triplet that focuses, defocuses, and focuses in $x$. Find the strength of the middle quadrupole at which a parallel beam comes to a single focus in both planes. Are the focal lengths in $x$ and $y$ then equal?
3. Find the pole-tip field $B_p = 2|b_2|\,a$ (the field of the scalar potential $b_2 r^2 \sin 2\theta$ at the bore radius) of a magnetic quadrupole with $a$ = 5 mm and $L$ = 20 mm that has $f_x$ = 0.2 m at 200 kV, and the peak field of a Glaser lens with $a$ = 10 mm and the same focal length. Which needs the larger field, and why?
::::

::::{exercise} Stray multipoles and misalignment
:label: ex_w09_misalignment

1. A 1 keV beam passes through an aperture of 30 µm diameter with 50 µm high walls, 5 mm above a focus. A charged deposit on the walls adds a quadrupole $\phi_2$. How large may $\phi_2$ be before the astigmatism blurs the 5 nm focus?
2. Write the kick of a thin quadrupole and of a thin hexapole, @eq_thin_multipole, for a ray at $w_0 + \delta$, and separate it into parts of zeroth and first order in $\delta$. What does each misaligned multipole add to the beam?
3. Check part 2 with `em-ray-tracer`, with a parallel beam through each multipole, centered and displaced by 0.1 mm, followed by an ideal thin lens.
::::
