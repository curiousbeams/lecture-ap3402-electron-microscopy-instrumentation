---
title: W07 Assignment
label: w07-assignment
numbering:
  enumerator: W07.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w07-assignment-starter.ipynb), which provides the wavelength, the relativistic potential, an FW50 function for traced rays, and the Glaser objective used below.

:::

## Derivations

::::{exercise} Limits of the probe size
:label: ex_w07_limits

1. Show that the FW50 of a round Gaussian probe equals its FWHM, and that at the Gaussian image a uniformly filled cone has an FW50 of $C_s\alpha^3/\sqrt{2}$.
2. If chromatic aberration dominates spherical aberration, $d_p = \sqrt{d_A^2 + d_C^2}$. Find the best half-angle and the smallest probe, and show that it depends on the source only through $\Delta E$.
3. If spherical aberration dominates, $d_p = (d_A^4 + d_S^4)^{1/4}$. Show that $\alpha_{\mathrm{opt}} \approx 1.23\,(\lambda/C_s)^{1/4}$ and $d_{AS} \approx 0.47\, C_s^{1/4}\lambda^{3/4}$, and evaluate both at 200 kV for $C_s$ = 1.2 mm and 1 µm. Why is the second number misleading?
::::

## Coding

::::{exercise} A probe-size calculator
:label: ex_w07_calculator

Implement @eq_source_image to @eq_barth_kruit as a function of the half-angle, the current, the beam voltage, the brightness, the energy spread, $C_s$, and $C_c$.
Take a Schottky source with $d_v$ = 30 nm, $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, and an FW50 energy spread of 1 eV, at 80 kV, with $C_s$ = 1 mm and $C_c$ = 2 mm.

1. Compute the four contributions and the probe size for $\alpha$ = 10 mrad and a source-to-probe magnification of 1/150. What is the current?
2. At that current, plot the contributions and the probe size against $\alpha$. Which contributions balance at the best angle?
3. Compute the $I$–$d$ curve, optimizing $\alpha$ at every current, and mark $I_\Lambda$. How much larger is the probe when only apertures of 2, 4, 6, 8, 12, and 16 mrad are available?
::::

::::{exercise} Tracing a probe
:label: ex_w07_tracing

The starter notebook sets up a Glaser objective at 30 kV that images a point $30a$ upstream, as in @fig_w07_fw50_trace.

1. Reproduce the left panel of @fig_w07_fw50_trace, and repeat it with a cone whose rings of equal width in angle carry equal current. Why does the filling change the FW50 but not the disk of least confusion?
2. Give the source a Gaussian size whose image alone has an FW50 of $0.18\, C_s\alpha^3$. Find the smallest FW50 of the traced probe, and compare it with the 1.3-power rule of @eq_barth_kruit and with addition in quadrature.
3. Show that addition in quadrature is exact for the RMS diameter. Why can ray tracing not check the diffraction term?
::::

::::{exercise} A low-voltage SEM
:label: ex_w07_sem

A Schottky source with $d_v$ = 30 nm, $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, and an FW50 energy spread of 1 eV is extracted at 5 kV.
The gun lens is a thin electrostatic lens with source-side coefficients $C_{s,g} = C_{c,g}$ = 5 mm.
The objective has target-side coefficients $C_s = C_c$ = 5 mm, the final beam energy is 5 keV, and the probe current is 100 pA.

1. Find the best half-angle and the probe size, without and with the gun lens of @eq_gun_lens. Which contribution dominates?
2. Replace the source by a cold field emitter with $d_v$ = 2 nm, $B_r = 10^9~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, and an FW50 energy spread of 0.3 eV. How much smaller is the probe?
3. With the Schottky source, plot the probe size at 100 pA against the final beam energy, from 1 to 30 keV.
::::
