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

1. Show that $r^n\cos n\varphi$ and $r^n\sin n\varphi$ solve Laplace's equation in the plane, and derive the complex forms @eq_multipole_complex and @eq_multipole_field.
2. Sketch the equipotentials, the electrodes, and the force on an electron for an electrostatic quadrupole that focuses in the $x$–$z$ plane. Do the same for a magnetic quadrupole that focuses in the same plane, with its pole pieces and the field lines of $\mathbf B$. How are the two turned with respect to each other?
3. Show that $2m$ equally spaced electrodes with voltages $U_k = \cos n\varphi_k$ produce only the harmonics $n$ and $2mj \pm n$, with $j = 1, 2, \ldots$, whatever the width of the electrodes and as long as all are alike. Which multipoles can eight electrodes make, and which twelve? Why can four electrodes not make a quadrupole turned by 45°?
4. Derive @eq_quad_beta for the electrostatic quadrupole from @eq_thin_multipole. Evaluate $\beta L$ and the focal lengths in both planes for a quadrupole with $\phi_2$ = 50 V, $a$ = 2 mm, and $L$ = 10 mm, in a 20 kV beam. Is the weak-lens formula good enough here?
::::

## Coding

::::{exercise} Electrodes and harmonics
:label: ex_w09_electrodes

Use eight electrodes of equal width, centered at $\varphi_k = (k - \tfrac12)\,45°$, with thin gaps between them.

1. Choose the voltages for a quadrupole that focuses electrons in the horizontal plane. Compute its harmonics up to $n = 15$. Which is the first unwanted multipole, and how strong is it at the wall and at half the bore radius?
2. Drive the same electrodes as a dipole that deflects along $x$, with $\pm U_1$ on the four electrodes next to the $y$ axis and $\pm U_2$ on the four next to the $x$ axis. Plot the strengths of $n = 3$ and $n = 5$ against $U_2/U_1$, and show that both vanish at $U_2/U_1 = 1 + \sqrt 2$.
3. Turn the harmonics of part 1 into a thin quadrupole and a thin dodecapole ($n = 6$) of length 10 mm with @eq_thin_multipole, for a bore of radius 2 mm, ±10 V on the electrodes, and a 5 kV beam. Trace parallel beams of radius 0.2, 0.5, and 0.8 mm through them with `em-ray-tracer` to the line focus in $x$. Compare the width of the line focus with and without the dodecapole. Up to which beam radius can you ignore it?
::::

::::{exercise} Quadrupole optics
:label: ex_w09_quadrupole

1. Reproduce the right panel of @fig_w09_quadrupole with the block quadrupole of the starter notebook.
2. Replace the block by a Gaussian profile with the same integral $\int b_2\,dz$. At which $\beta L$ (defined with the effective length) does the sharp-cut-off model with the effective length miss the focal length in $x$ by more than 5%?
3. Build a doublet from two block quadrupoles of opposite sign, each 20 mm long, with a gap of 30 mm between them. Find the focal lengths and the positions of the foci in both planes from the traced transfer matrix, and compare them with the thin-lens estimate $1/f = d/f_1^2$.
4. Find the pole-tip field $B_p = |b_2|\,a$ of a magnetic quadrupole with $a$ = 5 mm and $L$ = 20 mm that has $f_x$ = 0.2 m at 200 kV. Find the peak field of a Glaser lens with $a$ = 10 mm and the same focal length. Which needs the larger field, and why?
::::

::::{exercise} Stray multipoles and misalignment
:label: ex_w09_misalignment

1. A 1 keV beam passes through an aperture of 30 µm diameter on its way to a focus 5 mm below it. The walls of the aperture are 50 µm high, and an insulating deposit on them charges up, which adds a dipole, a quadrupole, and higher multipoles to the field inside. How large may the quadrupole strength $\phi_2$ at the wall be, in volts, before the astigmatism blurs the 5 nm focus?
2. A stigmator is a quadrupole, and the beam does not pass exactly through its center but at an offset $w_0$. Write the kick of @eq_thin_multipole for a ray at $w_0 + \delta$, and separate it into a part that does not depend on $\delta$ (zeroth order) and a part linear in $\delta$ (first order). What does the misaligned stigmator do to the beam?
3. Repeat part 2 for a hexapole. Which multipole does a misaligned hexapole add, and how does its strength depend on $w_0$?
4. Check parts 2 and 3 with `em-ray-tracer`: trace a parallel beam through a thin quadrupole and a thin hexapole, once centered and once displaced by 0.1 mm, and measure the deflection of the beam and the astigmatism of its focus after an ideal thin lens.
::::
