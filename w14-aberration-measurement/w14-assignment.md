---
title: W14 Assignment
label: w14-assignment
numbering:
  enumerator: W14.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w14-assignment-starter.ipynb).
It provides Ronchigrams in the wave and the ray picture, the measurement of aberrations from shifts of the Ronchigram, diffractograms under tilted illumination, and the 300 kV objective of [W13](#scherzer-focus) with a misalignment.

:::

## Derivations

::::{exercise} Caustics
:label: ex_w14_caustics

1. For defocus and spherical aberration, derive @eq_ring_magnifications and the radii of the two rings of infinite magnification. Show that the azimuthal ring is always $\sqrt3$ times larger than the radial one, and that there are no rings in overfocus.
2. For defocus and two-fold astigmatism, show that $\mathsf{H}$ is the same at every angle and find $\det\mathsf{H}$. Can a caustic cross the aperture? What does the Ronchigram look like when $|C_{12}| > |C_{10}|$?
3. For defocus and axial coma along $x$, $W = C_{10}\alpha^2/2 + C_{21}\alpha^3\cos\phi/3$, compute $\mathsf{H}$ and the curve $\det\mathsf{H} = 0$. What kind of curve is it?
4. Derive @eq_tilt_induced by expanding $W(\omega + \tau)$, with $W = \tfrac12 C_{10}|\omega|^2 + \tfrac12\mathrm{Re}(\bar C_{12}\omega^2) + \tfrac13\mathrm{Re}(\bar C_{21}\omega|\omega|^2) + \tfrac14 C_{30}|\omega|^4$. Show that on the coma-free axis the long axis of the induced astigmatism follows the direction of the tilt.
::::

## Coding

::::{exercise} Reading a Ronchigram
:label: ex_w14_reading

1. Reproduce @fig_w14_shadow with `Ronchigram`. Read the radius of the radial ring from the wave Ronchigrams at underfoci of 60, 100, and 150 nm, and determine $C_{30}$ from them, as Lin and Cowley did. How accurately can you read the ring?
2. For the objective of [W13](#scherzer-focus), with $C_{30}$ = 1.92 mm, a 40 mrad aperture is far too large. Choose an aperture and a grid for which the rays stay inside the field at an underfocus of 2 µm, and make the Ronchigram. Where is the flat center, and how does its size compare with the best aperture of [W13](#diffraction-meets-aberration), 7.6 mrad?
3. For each panel of @fig_w14_signatures, change the angle $\phi_{nm}$ and describe how the caustic follows it. How many times does each pattern repeat when $\phi_{nm}$ goes once around?
::::

::::{exercise} Measuring and correcting
:label: ex_w14_measure

1. Run `measure_aberrations` for the example of the starter, then repeat it with other films (`seed`) and probe steps (`ds`). How much do the coefficients change, and what does that say about the precision of the method?
2. Close the loop: subtract the measured $C_{12}$, $C_{21}$, and $C_{23}$, as an ideal corrector would, measure again, and repeat three times. Plot the remaining coefficients against the round. Where does each stop, and why? Does averaging over several films help?
3. Shift the objective by 5 µm with `fit_objective(shift=(5 * um, 0.0))`, make its Ronchigram at an underfocus of 2 µm with `Ronchigram(amax=15 * mrad, n=2048, film_correlation=0.7 * nm)`, and measure it with `ds=0.5 * nm` and `patch=64`. Compare the measured axial coma with the fit, and explain with [W12](#parasitic-aberrations) where it comes from. Why does the measurement fail at an underfocus of 1 µm?
::::

::::{exercise} Coma-free alignment
:label: ex_w14_coma_free

1. Use `diffractogram` to make a Zemlin tableau for the objective with 10 µm of axial coma, as in @fig_w14_tableau. Then find the beam tilt about which opposite diffractograms are identical, and compare it with $-C_{21}/3C_{30}$.
2. Tilt the objective lens itself by 1 mrad with `fit_objective(tilt=(1 * mrad, 0.0))`. How much axial coma does that give, and which beam tilt makes the lens coma-free again? Compare with the axial coma of the tilted Glaser lens of [W12](#parasitic-aberrations).
3. Why is a fixed beam tilt enough to cancel axial coma, but not two-fold astigmatism or three-fold astigmatism? Use @eq_tilt_induced.
::::
