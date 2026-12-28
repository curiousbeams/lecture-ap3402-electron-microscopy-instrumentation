---
title: W13 Assignment
label: w13-assignment
numbering:
  enumerator: W13.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w13-assignment-starter.ipynb).
It provides the aberration function in abTEM's notation, round probes by a Hankel transform, probes of any symmetry and images of weak phase objects by Fourier transforms, and the 300 kV Glaser objective of the [CTF page](#w13-contrast-transfer).

:::

## Derivations

::::{exercise} The wavefront and its rays
:label: ex_w13_wavefront

1. Show that the path from a point on a converging spherical wave to a point a distance $\Delta z$ beyond its focus depends on the angle $\alpha$ of the ray as $-\Delta z\,\alpha^2/2$, to second order. Which term of @eq_chi_abtem is this?
2. For spherical aberration alone, write the wavefront error $W(\alpha)$ from @eq_chi_abtem and @eq_chi_from_w, and show that @eq_ray_from_wavefront gives the ray deviation $C_{30}\alpha^3$ of [W05](#aberration-perturbation).
3. Rayleigh's rule requires that $\chi$ vary by no more than $\pi/2$ across the aperture. For an aperture $x$ in the units of @eq_chi_reduced, find the defocus $D$ that makes the peak-to-valley variation of $\chi$ smallest, and the largest aperture that meets the rule.
::::

## Coding

::::{exercise} The best probe
:label: ex_w13_probe

1. By reciprocity, the objective of the starter, forming a STEM probe at 300 kV, has the same $C_{30}$ at the probe as on the specimen side. Use `best_focus` to find its best aperture, defocus, and FW50, and compare them with @fig_w13_probe and with @eq_barth_kruit.
2. After correction, $C_{30} = 0$ and $C_{50}$ limits the probe. Estimate the best probe for $C_{50}$ = 5 mm at 300 kV with the Rayleigh rule of @ex_w13_wavefront, and check it with `best_focus`.
3. Add two-fold astigmatism up to $C_{12}$ = 20 nm to the best probe of part 1 with `probe_2d` and `fw50_2d`. How much makes the FW50 10% larger?
::::

::::{exercise} Phase contrast
:label: ex_w13_ctf

1. Show that at the Scherzer focus of @eq_scherzer, $\chi$ dips to $-3\pi/4$, and find the first zero of $\sin\chi$, which gives the 0.64 of @eq_scherzer.
2. Use `image_of` to image three Gaussian "atoms", phase bumps of 0.05 rad with a standard deviation of 0.1 nm, 0.8 nm apart in a row, through the objective of the starter at its Scherzer focus and at an overfocus of the same size. Explain with $\sin\chi$ why the atoms are dark in one image and bright in the other.
3. Repeat part 2 at an underfocus of 500 nm. Why are the atoms now surrounded by rings?
::::

::::{exercise} What limits the transfer
:label: ex_w13_envelopes

1. Derive @eq_temporal_envelope by averaging $e^{-i\pi\lambda C_{10}k^2}$ over a Gaussian distribution of $C_{10}$ with standard deviation $\sigma_f$.
2. Use the `C10_d1` that `fit_objective` returns to compute the focal spread and the information limit of the objective for a Schottky source (0.7 eV FWHM), a cold field emitter (0.3 eV), and a monochromated source (0.1 eV).
3. At Scherzer focus, find the illumination spread $\sigma_\theta$ at which the spatial envelope cuts off (at $e^{-2}$) at the information limit of the Schottky source. Explain with @eq_spatial_envelope why the result depends on the defocus.
::::
