---
title: W01 Assignment
label: w01-assignment
numbering:
  enumerator: W01.%s
---

:::{attention}
Work in groups of two or three and complete all four exercises.
Hand in one report per group on Brightspace, as a PDF, with your answers, derivations, and figures, and attach the notebook that makes the figures.
For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w01-assignment-starter.ipynb), and run its first cell to check that everything is installed.
See [](#running-code) for the two ways to run it.
:::

## Derivations

::::{exercise} The electron wavelength
:label: ex_w01_wavelength

1. Starting from $E^2 = p^2c^2 + m^2c^4$ with $E = mc^2 + e\Phi_0$, derive @eq_wavelength.
2. Show that $\lambda \approx 1.226\ \text{nm} / \sqrt{\hat\Phi_0 / \text{V}}$.
3. Compute the relative error of the non-relativistic wavelength at 30, 200, and 300 kV.
4. How long does an electron at 300 kV take to travel down a 2 m column? Compare this with the time between successive electrons in a beam of 1 nA.
::::

::::{exercise} Resolution and aberrations
:label: ex_w01_resolution

Take the diffraction and spherical aberration contributions to the probe diameter as $d_A = 0.54\lambda/\alpha$ and $d_S = 0.18\, C_s \alpha^3$, combined as $d = (d_A^4 + d_S^4)^{1/4}$.

1. Find the semi-angle $\alpha$ that minimizes $d$, and the corresponding $d$, as functions of $\lambda$ and $C_s$.
2. Evaluate both for a 200 kV probe-forming lens with $C_s$ = 1.2 mm, and for a corrected one with $C_s$ = 1 µm.
3. By how much does correction increase the probe current, if the source contribution is negligible and the current is proportional to $\alpha^2$?
4. Compare your probe sizes with the Abbe limit @eq_abbe for the same angles. Why is a light microscope not limited in the same way?
::::

::::{exercise} Imaging time in an SEM
:label: ex_w01_dwell

An SEM images a feature that changes the secondary-electron signal by 10%.
On average, 0.25 secondary electrons are detected per incident electron.

1. A feature is visible when its contrast exceeds five times the noise, and the noise in a pixel that detects $N$ electrons is $\sqrt{N}$. How many electrons must be detected per pixel, and how many must arrive?
2. What is the dwell time at a probe current of 100 pA, and how long does a 1024 × 1024 image take?
3. What probe current would you need to image an area of (100 µm)$^2$ at 1 nm per pixel in one hour?
4. Give two reasons why increasing the probe current of a single beam makes it harder to keep the probe small. How does a multi-beam SEM get around this?
::::

## Coding

::::{exercise} A first electron column
:label: ex_w01_column

The starter notebook builds a column of two thin lenses with em-ray-tracer: a condenser of focal length 50 mm at $z$ = 0.2 m and an objective of focal length 20 mm at $z$ = 0.4 m, with the source at $z = 0$.

1. Find the planes where the condenser and the objective form images of the source, first with the thin-lens equation and then with `system.transfer_map`, using the condition $B = 0$. Compare the magnifications.
2. Trace a fan of rays from the source with a semi-angle of 10 mrad, and plot the ray diagram.
3. Place an aperture of radius $r$ in the plane of the objective, and plot the fraction of the rays that reach the specimen against $r$. Explain the shape of the curve.
4. Move the condenser to $z$ = 0.25 m and refocus the objective on the image of the source. How do the probe magnification and the fraction of rays that pass the aperture change? Which would you choose for a high-resolution image, and which for a fast one?
::::
