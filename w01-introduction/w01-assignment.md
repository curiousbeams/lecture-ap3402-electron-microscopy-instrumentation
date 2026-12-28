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

1. Starting from $E^2 = p^2c^2 + m^2c^4$ with $E = mc^2 + e\Phi_0$, derive @eq_wavelength, and show that $\lambda \approx 1.226\ \text{nm} / \sqrt{\hat\Phi_0 / \text{V}}$.
2. Compute the relative error of the non-relativistic wavelength at 30, 200, and 300 kV.
3. How long does a 300 kV electron take to travel down a 2 m column? Compare this with the time between electrons in a 1 nA beam.
::::

::::{exercise} Imaging time in an SEM
:label: ex_w01_dwell

An SEM images a feature that changes the secondary-electron signal by 10%, and 0.25 secondary electrons are detected per incident electron.

1. The feature is visible when its contrast exceeds five times the noise $\sqrt{N}$ of a pixel that detects $N$ electrons. How many electrons must arrive per pixel?
2. What is the dwell time at 100 pA, and how long does a 1024 × 1024 image take? Which current would image (100 µm)² at 1 nm per pixel in one hour?
3. Why is a small probe harder to keep at a larger current, and how does a multi-beam SEM get around this?
::::

::::{exercise} Microscopes and their limits
:label: ex_w01_limits

1. How do a TEM, an SEM, and a STEM illuminate the specimen and record an image? Which of them can image a bulk specimen, and why?
2. Use @eq_abbe with $n = 1$ to estimate the semi-angle at which a 200 kV microscope resolves 0.2 nm, and explain why electron lenses work at such small angles.
3. In @fig_w01_probe_size, which contributions limit the probe at small and at large semi-angles, and why is there an optimum? Would chromatic aberration still dominate at 30 kV?
::::
