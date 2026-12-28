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

1. In a corrected probe, $C_{30} = 0$ and the fifth-order $C_{50}$ remains. Repeat @eq_ring_magnifications for defocus and $C_{50}$, and find the ratio of the radii of the azimuthal and radial rings.
2. For defocus and two-fold astigmatism, show that $\mathsf{H}$ is the same at every angle and find $\det\mathsf{H}$. What does the Ronchigram look like when $|C_{12}| > |C_{10}|$?
3. Expand $W(\omega + \tau)$ as for @eq_tilt_induced, now with three-fold astigmatism, $W = \tfrac13\mathrm{Re}(\bar C_{23}\omega^3)$, and show that a tilt $\tau$ adds $2C_{23}\bar\tau$ to the two-fold astigmatism. Which way does this astigmatism turn as the tilt goes once around?
::::

## Coding

::::{exercise} Reading a Ronchigram
:label: ex_w14_reading

1. Reproduce @fig_w14_shadow with `Ronchigram`. At underfoci of 60, 100, and 150 nm, read the radius of the radial ring by eye from the wave Ronchigram, without the caustics drawn, and determine $C_{30}$ from it, as Lin and Cowley did. Compare your readings with the caustics of the ray picture. To within how many mrad can you read the ring, and how large is the resulting error in $C_{30}$?
2. For the objective of [W13](#scherzer-focus), with $C_{30}$ = 1.92 mm, choose an aperture and a grid for which the rays stay inside the field at an underfocus of 2 µm. Then move toward focus, and compare the flat center of the Ronchigram at the best focus of [W13](#diffraction-meets-aberration), $C_{10}$ = −54 nm, with the best aperture there, 7.6 mrad.
3. For each panel of @fig_w14_signatures, change $\phi_{nm}$ and describe how the caustic follows it.
::::

::::{exercise} Measuring and correcting
:label: ex_w14_measure

1. Run `measure_aberrations` for the example of the starter with other films (`seed`) and probe steps (`ds`). How precise is the method?
2. Close the loop: subtract the measured $C_{12}$, $C_{21}$, and $C_{23}$, as an ideal corrector would, and measure again, three times. Where does each coefficient stop, and why?
3. Shift the objective by 5 µm with `fit_objective(shift=(5 * um, 0.0))`, make its Ronchigram at an underfocus of 2 µm with `Ronchigram(amax=15 * mrad, n=2048, film_correlation=0.7 * nm)`, and measure it with `ds=0.5 * nm` and `patch=64`. Compare the measured axial coma with the fit, and explain where it comes from ([W12](#parasitic-aberrations)).
::::

::::{exercise} Coma-free alignment
:label: ex_w14_coma_free

1. Use `diffractogram` to make a Zemlin tableau for the objective with 10 µm of axial coma, as in @fig_w14_tableau, and find the beam tilt about which opposite diffractograms are identical. To measure how far they differ, scan the tilt along the coma and take the mean squared difference of opposite diffractograms, relative to their mean. Compare the tilt with $-C_{21}/3C_{30}$.
2. Tilt the objective lens by 1 mrad with `fit_objective(tilt=(1 * mrad, 0.0))`. Which beam tilt makes it coma-free again?
3. Why does a fixed beam tilt cancel axial coma, but not two-fold or three-fold astigmatism? Use @eq_tilt_induced.
::::
