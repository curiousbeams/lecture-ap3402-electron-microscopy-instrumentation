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

1. Show that the path from a point at a distance $r$ from the axis of a thin lens to its focus is longer than the axial path by about $r^2/2f$. What phase must an ideal lens add to a plane wave?
2. For spherical aberration alone, write the wavefront error $W(\alpha)$ from @eq_chi_abtem and @eq_chi_from_w, and show that @eq_ray_from_wavefront gives the ray deviation $C_{30}\alpha^3$ of [W05](#aberration-perturbation). Check that $W$ is the four-index term $c_{2200}|\omega|^4$ of [W12](#four-index-notation) with the conversion of @table_aberration_names.
3. Derive @eq_chi_reduced. Why are $\alpha_0$ and $d_0$ the only angle and length that can be formed from $C_{30}$ and $\lambda$?
4. Rayleigh's rule asks that $\chi$ vary by no more than $\pi/2$ across the aperture. For an aperture $x$ in the units of @eq_chi_reduced, find the defocus $D$ that makes the peak-to-valley variation of $\chi$ smallest, and the largest aperture that meets the rule. Compare both with the best probe of @fig_w13_probe.
::::

## Coding

::::{exercise} The best probe
:label: ex_w13_probe

1. By reciprocity, the objective of the starter, used to form a STEM probe at 300 kV, has the same $C_{30}$ at the probe as on the specimen side. Use `best_focus` to find its best aperture, defocus, and FW50 in mrad, nm, and pm, and compare them with @fig_w13_probe and with the rule of @eq_barth_kruit.
2. After correction ([W10](#w10-aberration-correctors)), $C_{30}$ = 0 and the probe is limited by $C_{50}$. Find the angle and length that can be formed from $C_{50}$ and $\lambda$, and estimate the best probe for $C_{50}$ = 5 mm at 300 kV with the Rayleigh rule of @ex_w13_wavefront. Check your estimate with `best_focus`.
3. Use `probe_2d` and `fw50_2d` to add two-fold astigmatism to the best probe of part 1. Plot its FW50 and its peak intensity against $C_{12}$ up to 20 nm. How much astigmatism makes the FW50 10 % larger, and how much lowers the peak by 20 %? Compare with the astigmatism for which $\chi_{C_{12}}$ alone varies by $\pi/2$ across the aperture.
::::

::::{exercise} Phase contrast
:label: ex_w13_ctf

1. Derive @eq_linear_image from @eq_image_wave, keeping the terms of $\chi$ that are odd in $\mathbf{k}$. What do they do to the image?
2. Show that at the Scherzer focus of @eq_scherzer, $\chi$ dips to $-3\pi/4$, and find the first zero of $\sin\chi$. This gives the 0.64 of @eq_scherzer.
3. Use `image_of` to image three Gaussian "atoms", each a phase bump of 0.05 rad and 0.05 nm wide, through the objective of the starter at its Scherzer focus and at an overfocus of the same size. Show that the atoms are dark in one image and bright in the other, and explain the difference with $\sin\chi$.
4. Repeat part 3 at an underfocus of 500 nm. Why are the atoms now surrounded by rings, and why are they hard to locate?
::::

::::{exercise} What limits the transfer
:label: ex_w13_envelopes

1. Derive @eq_temporal_envelope by averaging $e^{-i\pi\lambda C_{10}k^2}$ over a Gaussian distribution of $C_{10}$ with standard deviation $\sigma_f$.
2. Use the `C10_d1` that `fit_objective` returns to compute the focal spread and the information limit of the objective for a Schottky source (0.7 eV FWHM), a cold field emitter (0.3 eV), and a monochromated source (0.1 eV). What $C_c$ would a Schottky source need to match the cold field emitter?
3. At Scherzer focus, find the illumination spread $\sigma_\theta$ at which the spatial envelope cuts off (at $e^{-2}$) at the information limit of the Schottky source. What is the coherence length, and how far do the aberrations move the scattered beam at that spatial frequency?
4. Repeat part 3 at an underfocus of 300 nm. Explain with @eq_spatial_envelope why the spatial envelope depends on the defocus and the temporal envelope does not.
::::
