---
title: W01 Assignment
label: w01-assignment
numbering:
  enumerator: W01.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all three exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w01-assignment-starter.ipynb), and run its first cell to check that everything is installed.

:::

::::{exercise} The electron wavelength
:label: ex_w01_wavelength

1. Starting from $E^2 = p^2c^2 + m^2c^4$ with $E = mc^2 + e\Phi_0$, derive @eq_wavelength.
2. Show that $\lambda \approx 1.226\ \text{nm} / \sqrt{\hat\Phi_0 / \text{V}}$.
3. Compute the relative error of the non-relativistic wavelength at 30, 200, and 300 kV.
4. How long does an electron at 300 kV take to travel down a 2 m column? Compare this with the time between successive electrons in a beam of 1 nA.
::::

::::{exercise} Imaging time in an SEM
:label: ex_w01_dwell

An SEM images a feature that changes the secondary-electron signal by 10%.
For a secondary electron yield of 0.25, i.e. on average 0.25 secondary electrons are detected per incident electron, answer the following:

1. A feature is visible when its contrast exceeds five times the noise, and the noise in a pixel that detects $N$ electrons is $\sqrt{N}$. How many electrons must be detected per pixel, and how many must arrive?
2. What is the dwell time at a probe current of 100 pA, and how long does a 1024 × 1024 image take?
3. What probe current would you need to image an area of (100 µm)$^2$ at 1 nm per pixel in one hour?
4. Give two reasons why increasing the probe current of a single beam makes it harder to keep the probe small. How does a multi-beam SEM get around this?
::::

::::{exercise} Microscopes and their limits
:label: ex_w01_limits

1. Describe how a TEM, an SEM, and a STEM form an image: how the specimen is illuminated, which electrons are detected, and whether the pixels are recorded all at once or one probe position at a time. Which of the three can image a bulk specimen, and why?
2. Use @eq_abbe with $n = 1$ to estimate the semi-angle at which a 200 kV electron microscope would resolve 0.2 nm. Explain why electron lenses are used at such small angles, while the objective of a light microscope accepts light at up to about 1 rad.
3. In @fig_w01_probe_size, identify the contribution that limits the probe at small semi-angles and those that limit it at large semi-angles. Explain, from how each contribution scales with $\alpha$, why there is an optimum angle.
4. At the optimum of @fig_w01_probe_size, chromatic aberration is larger than spherical aberration. Would you expect the same at 30 kV, with the same lenses and source? Answer from how the contributions scale with the beam energy and with $\alpha$, without computing the curves.
::::
