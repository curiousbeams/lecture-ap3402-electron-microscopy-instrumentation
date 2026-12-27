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

1. Derive @eq_source_image from @eq_probe_current.
2. At small currents the source image is negligible. Suppose chromatic aberration dominates spherical aberration, so that $d_p = \sqrt{d_A^2 + d_C^2}$. Find the best half-angle and the smallest probe $d_{AC}$, and show that it depends on the source only through $\Delta U$.
3. Now suppose spherical aberration dominates, so that $d_p = (d_A^4 + d_S^4)^{1/4}$. Show that the best half-angle is $\alpha_{\mathrm{opt}} \approx 1.23\,(\lambda/C_s)^{1/4}$ and the smallest probe $d_{AS} \approx 0.47\, C_s^{1/4}\lambda^{3/4}$. Evaluate both for a 200 kV STEM with $C_s$ = 1.2 mm, and for one with a corrector that brings $C_s$ down to 1 µm. Why is the second number misleading?
4. Derive $K_\Lambda$ in @eq_i_lambda, and its ratio to the coherent current of @eq_coherent_current. Which one would you quote to someone planning a ptychography experiment, and why?
::::

## Coding

::::{exercise} A probe-size calculator
:label: ex_w07_calculator

Implement @eq_source_image to @eq_barth_kruit as a function of the half-angle, the current, the beam voltage, the brightness, the energy spread, $C_s$, and $C_c$.
Take a Schottky source with $d_v$ = 30 nm, $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, and an FW50 energy spread of 1 eV, at 80 kV, with $C_s$ = 1 mm and $C_c$ = 2 mm.

1. Compute all four contributions and the probe size for $\alpha$ = 10 mrad and a source-to-probe magnification of 1/150. What is the current?
2. At that current, plot the contributions and the probe size against $\alpha$, and find the best angle. Which contributions balance there?
3. Compute the $I$–$d$ curve, optimizing $\alpha$ for every current. Mark the current at which the dominant aberration changes from chromatic to spherical, if it does for these parameters, and mark $I_\Lambda$.
4. The column has only six apertures, giving $\alpha$ = 2, 4, 6, 8, 12 and 16 mrad. Plot the $I$–$d$ curve you get when, for every current, you pick the best of these six, on top of the curve from part 3. Where do the two differ most?
::::

::::{exercise} Tracing a probe
:label: ex_w07_tracing

The starter notebook sets up a Glaser objective at 30 kV that images a point $30a$ upstream, as in @fig_w07_fw50_trace.

1. Reproduce the left panel of @fig_w07_fw50_trace. Repeat with a cone in which every ring of rays of the same width in angle carries the same current, so that the current density is highest near the axis. Does the 0.18 change? Why does the way you fill the cone matter for the FW50 but not for the disc of least confusion?
2. Give the source a size: replace the point object by object points spread as a two-dimensional Gaussian, so that their image alone has an FW50 equal to the spherical aberration's 0.18 $C_s\alpha^3$. Trace the probe and find its smallest FW50 through focus. Compare with the 1.3-power rule of @eq_barth_kruit (without diffraction) and with addition in quadrature. Repeat for a source image twice and half as large.
3. Do the same with the RMS diameter instead of the FW50. Show that for the RMS diameter, addition in quadrature is exact. (Hint: what is the variance of the sum of two independent random variables?)
4. Why can ray tracing not check the 0.54 of the diffraction term, or the fourth-power rule between diffraction and spherical aberration? What would you need instead?
::::

::::{exercise} A low-voltage SEM
:label: ex_w07_sem

A Schottky source with $d_v$ = 30 nm, $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, and an FW50 energy spread of 1 eV is extracted at 5 kV.
The gun lens is a thin electrostatic lens with source-side coefficients $C_{s,g} = C_{c,g}$ = 5 mm.
The objective has target-side coefficients $C_s = C_c$ = 5 mm, the final beam energy is 5 keV, and the probe current is 100 pA.

1. Find the best half-angle and the probe size, first without and then with the gun lens, using @eq_gun_lens. Which contribution dominates, and what is the source-to-probe magnification?
2. Derive @eq_gun_lens from the Helmholtz–Lagrange relation, @eq_helmholtz_lagrange.
3. Replace the source by a cold field emitter with $d_v$ = 2 nm, $B_r = 10^9~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, and an FW50 energy spread of 0.3 eV, behind the same gun lens. How much smaller is the probe at 100 pA? Above which current does the gun lens add more than 10% to the probe size?
4. Keep the Schottky source and change the final beam energy to 1 keV and to 30 keV, with the same lenses. Plot the probe size at 100 pA against the beam energy. In [W08](#probe-ee) we will add the Coulomb interactions in the column to this calculation.
::::
