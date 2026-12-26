---
title: W02 Assignment
label: w02-assignment
numbering:
  enumerator: W02.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w02-assignment-starter.ipynb), which loads the data for Exercise [](#ex_w02_double_slit).

:::

The double-slit exercise is adapted from a problem we wrote for PION, based on the experiment of Frabboni, Gazzadi, and Pozzi {cite:p}`10.1063/1.2962987`.

## Derivations

::::{exercise} Brightness
:label: ex_w02_brightness

1. Show that an aperture and a thin lens leave the brightness @eq_brightness unchanged. Then show that a field along the axis, which accelerates the beam, changes the angles of the rays as $1/p$, and conclude that $B / \hat\Phi$ is conserved.
2. A Schottky emitter has an angular current density $dI/d\Omega$ = 0.2 mA/sr and a virtual source of 20 nm diameter, seen from an extractor at 5 kV. Take the virtual source to be a uniformly bright disk, and compute $B$ at the extractor and $B_r$.
3. Use @eq_probe_current to compute the largest current this source can put into a 1 nm probe at a semi-angle of 10 mrad, at 200 kV and at 1 kV.
4. A colleague proposes to increase the probe current by placing a lens right after the source that collects electrons over a larger solid angle. Explain why this cannot work.
::::

::::{exercise} Coherence
:label: ex_w02_coherence

1. Two mutually incoherent point sources illuminate a double slit with plane waves whose directions differ by a small angle $\delta$. Show that the visibility of the total pattern is $|\cos(\pi d \delta/\lambda)|$, and that the fringes first disappear at $\delta = \lambda/2d$.
2. Derive @eq_visibility by averaging the fringe term of @eq_two_slits over a Gaussian distribution of illumination directions.
3. Derive @eq_coherent_current and show that the coherent current does not depend on the accelerating voltage. Compute it for each source type in the table of [](#source-types).
4. Derive the relativistic expression for $\Delta\lambda/\lambda$ in terms of $\Delta E/E$, and compute the longitudinal coherence length at 300 kV for $\Delta E$ = 0.5 eV. Compare it with the path difference between the two slits at the tenth fringe.
::::

## Coding

::::{exercise} A double slit in a TEM
:label: ex_w02_double_slit

The file `notebooks/data/w02-double-slit.npz` holds a simulated diffraction pattern of two slits recorded in a TEM, in detected electrons per pixel, with the angles of the pixel centers.
It also lists the accelerating voltage, the exposure time, the slit length, the number of electrons detected in the whole pattern, and the length of the column.

1. Calculate the Lorentz factor, the speed, and the wavelength of the electrons.
2. Take a line scan through the center of the pattern, averaged over five rows. Determine the slit distance $d$ and the slit width $a$, by reading off the fringe spacing and the zeros of the envelope, and then by fitting @eq_two_slits.
3. Determine the visibility of the central fringes, the rms illumination angle $\sigma$, and the coherence length $\ell_c$. Compare $\ell_c$ with $d$.
4. Assume that the gold film is opaque and that every electron is detected. Calculate the current density at the slits, the brightness, and the reduced brightness of the illumination. Which type of source was used?
5. Estimate how many electrons are inside the column at any moment. What does this tell you about the origin of the interference pattern?
::::

::::{exercise} A biprism
:label: ex_w02_biprism

A point source sits a distance $a$ above a biprism wire of radius $r_w$, which deflects electrons toward it by an angle $\alpha$, and a detector a distance $b$ below the wire.

1. Trace a fan of rays through `Biprism` in em-ray-tracer for $a$ = 0.15 m, $b$ = 0.25 m, $r_w$ = 0.25 µm, and deflections from 5 to 30 µrad. Measure the width of the overlap region at the detector and the separation of the two virtual sources, and compare them with geometrical expressions that include the shadow of the wire.
2. Show that the two rays that reach the same detector point passed the plane of the wire a distance $d_\text{eff} = 2\alpha a b/(a + b)$ apart. Use the double-slit results to write down the fringe spacing at the detector and the visibility for an rms illumination angle $\sigma$ at the wire.
3. At 200 kV and with $\sigma$ = 0.1 µrad, plot the number of fringes in the overlap region and their visibility against $\alpha$. Which deflection gives the most fringes with a visibility of at least 0.5?
4. Off-axis electron holography needs many fringes of high visibility. What would you change in the illumination to get more of them, and what does it cost?
::::
