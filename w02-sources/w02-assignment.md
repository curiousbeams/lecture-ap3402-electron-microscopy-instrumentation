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

The double-slit exercise is adapted from a problem we wrote for PION 2026, based on the experiment of Frabboni, Gazzadi, and Pozzi {cite:p}`10.1063/1.2962987`.

## Derivations

::::{exercise} Brightness
:label: ex_w02_brightness

1. A thermionic cathode at temperature $T$ emits a current density $j$, with the transverse velocities of a two-dimensional Maxwell distribution. Show that after acceleration to $\Phi$ the brightness on the axis is $B = je\Phi/\pi kT$, and compare $B_r$ for tungsten at 2700 K and 3 A/cm² with @table_sources.
2. A Schottky emitter has an angular current density $dI/d\Omega$ = 0.2 mA/sr and a uniformly bright virtual source of 20 nm diameter, seen from an extractor at 5 kV. Compute $B$ at the extractor and $B_r$.
3. Use @eq_probe_current to find the largest current this source can put into a 1 nm probe at 10 mrad, at 200 kV and at 1 kV. Why can a lens that collects a larger solid angle at the source not raise it?
::::

::::{exercise} Coherence
:label: ex_w02_coherence

1. Average the fringe term of @eq_two_slits over illumination directions spread uniformly between $-\theta$ and $\theta$ in the plane of the slits. At which slit distance do the fringes first vanish, and how does it compare with $\ell_c$ for the same rms angle?
2. Repeat the estimate of @eq_coherent_current with the coherent area a disk whose radius is the slit distance at which $V = 1/2$, and the solid angle the cone that holds half of the current of the Gaussian distribution of directions. By what factor does $I_c$ change, and does it still not depend on the beam voltage?
3. Express $\Delta\lambda/\lambda$ in terms of $\Delta E/E$, relativistically, and compute the longitudinal coherence length at 300 kV for $\Delta E$ = 0.5 eV. Compare it with the path difference at the tenth fringe.
::::

## Coding

::::{exercise} A double slit in a TEM
:label: ex_w02_double_slit

The file `notebooks/data/w02-double-slit.npz` holds a simulated double-slit pattern recorded in a TEM, in detected electrons per pixel, with the angles of the pixel centers, the beam voltage, the exposure time, the slit length, the number of detected electrons, and the length of the column.

1. From a line scan through the center, averaged over five rows, determine the slit distance $d$ and width $a$, first by reading them off the pattern and then by fitting @eq_two_slits.
2. Determine the visibility, the rms illumination angle $\sigma$, and the coherence length $\ell_c$, and compare $\ell_c$ with $d$.
3. For an opaque film and a perfect detector, compute the brightness and the reduced brightness of the illumination. Which type of source was used, and how many electrons are in the column at once?
::::

::::{exercise} A biprism
:label: ex_w02_biprism

A point source sits a distance $a$ above a biprism wire of radius $r_w$, which deflects electrons toward it by an angle $\alpha$, and a detector sits a distance $b$ below the wire.

1. Trace a fan of rays through `Biprism` for $a$ = 0.15 m, $b$ = 0.25 m, $r_w$ = 0.25 µm, and deflections from 5 to 30 µrad, and compare the width of the overlap region at the detector with a geometric estimate that includes the shadow of the wire.
2. Show that the two rays that meet at a detector point passed the plane of the wire $d_\text{eff} = 2\alpha a b/(a + b)$ apart, and write down the fringe spacing and the visibility for an rms illumination angle $\sigma$.
3. At 200 kV and $\sigma$ = 0.1 µrad, plot the number of fringes and their visibility against $\alpha$. Which deflection gives the most fringes with a visibility of at least 0.5?
::::
