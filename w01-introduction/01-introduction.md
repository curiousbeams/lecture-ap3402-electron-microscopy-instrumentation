---
title: Introduction to Electron Microscopy
short_title: Introduction
label: w01-introduction
numbering:
  enumerator: W01.%s
---

An electron microscope can image individual atoms, map the elements in a semiconductor device, and resolve the structure of vitrified proteins.
Electron microscopes form, focus, and steer a beam of electrons with electric and magnetic fields, and in this course we will explore the effects of these fields on the beam.
This page introduces why we use electrons, the main types of electron microscopes, and the effects that limit their resolution.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the relativistic wavelength of an electron accelerated through a given potential.
2. Explain why the resolution of an electron microscope is limited by the aberrations of its lenses rather than by the electron wavelength.
3. Describe how a TEM, an SEM, and a STEM form an image.
4. Estimate the time needed to record a scanned image from the probe current and the number of electrons needed per pixel.
5. Identify the contributions that limit the size of a probe at small and at large semi-angles.
:::

(why-electrons)=
## Resolution and Wavelength

In 1873, Ernst Abbe showed that the resolution of an optical microscope is [limited by diffraction](wiki:Diffraction-limited_system), so that it cannot resolve details much smaller than

:::{math}
:label: eq_abbe
d = \frac{\lambda}{2 n \sin\alpha},
:::

where $\lambda$ is the wavelength of the light, $n$ is the refractive index around the specimen, and $\alpha$ is the largest angle at which the objective lens accepts light.
With visible light and large numerical-aperture objectives, $n\sin\alpha \approx 1.4$, so $d$ is about 200 nm.
Imaging finer details requires a shorter wavelength.

In 1924, Louis de Broglie proposed that every particle with momentum $p$ has a [wavelength](wiki:Matter_wave) $\lambda = h/p$, where $h$ is Planck's constant.
An electron accelerated from rest through a potential $\Phi_0$ has kinetic energy $e\Phi_0$.
At the voltages used in electron microscopes, tens to hundreds of kilovolts, electrons travel at a large fraction of the speed of light, and we require the relativistic relation between energy and momentum,

:::{math}
:label: eq_wavelength
\lambda = \frac{h}{p} = \frac{h}{\sqrt{2 m e \hat\Phi_0}}, \qquad \hat\Phi_0 = \Phi_0 \left(1 + \frac{e\Phi_0}{2mc^2}\right),
:::

where $m$ is the rest mass of the electron and $\hat\Phi_0$ is the relativistically corrected potential, which we use throughout the course.

:::{table}
:label: table_relativistic
:align: center

| Voltage | $\lambda$ (pm) | non-relativistic $\lambda$ (pm) | $v/c$ |
|---|---|---|---|
| 1 kV | 38.8 | 38.8 | 0.06 |
| 30 kV | 6.98 | 7.08 | 0.33 |
| 200 kV | 2.51 | 2.74 | 0.70 |
| 300 kV | 1.97 | 2.24 | 0.78 |

Relativistic and non-relativistic wavelengths for electrons at common electron microscope accelerating voltages.
:::

@table_relativistic compares the two wavelengths.
At 200 kV, the electron wavelength is 2.5 pm, five orders of magnitude shorter than that of visible light and a hundred times smaller than the distance between atoms.
Yet the best uncorrected electron microscopes resolve about 0.2 nm, and the best corrected ones about 0.05 nm.
The reason is that electron lenses are so imperfect that the angle $\alpha$ in @eq_abbe has to be kept to about 10 mrad, compared with about 1 rad in a light microscope.
Later pages show [why round electron lenses are this imperfect](#w05-spherical-aberration) and how their aberrations are [corrected](#w10-aberration-correctors) and [measured](#w14-measuring-correcting).

(history)=
## A Short History of Electron Microscopy

In 1926, Hans Busch showed that the magnetic field of a short coil focuses electrons like a glass lens focuses light.
In 1931, Max Knoll and Ernst Ruska built the first [electron microscope](wiki:Electron_microscope) from two magnetic lenses, and by 1933 Ruska's instruments resolved details beyond the reach of light microscopes.
Ruska shared the 1986 Nobel Prize in Physics for this work.

In 1936, Otto Scherzer proved that every round electron lens has positive spherical and chromatic aberration, which no round lens design can remove {cite:p}`10.1007/BF01349606`.
In 1947 he also pointed out ways around his theorem, for example by giving up rotational symmetry.
Aberration correctors, however, needed advances in electronics, mechanics, and computation, with the first corrected TEM demonstrated in 1998 by Haider and coworkers, based on a design by Rose {cite:p}`10.1038/33823`.
Corrected microscopes now routinely resolve the atoms in a crystal.

(microscope-types)=
## Electron Microscopy Modalities

All electron microscopes share the same building blocks:
- an **electron source** that emits the electrons, and an accelerator that brings them to their final energy ([W02](#w02-electron-sources));
- **lenses**, which focus the beam with rotationally symmetric fields ([W03–W06](#w03-round-lenses));
- **apertures**, which limit current and select part of the beam;
- **deflectors** and **stigmators**, which shift, tilt, and correct the beam with fields of lower symmetry ([W09–W10](#w09-multipole-fields));
- **detectors** for the transmitted or emitted electrons, X-rays, or light.

How they are combined depends on how the image is formed:
- In a **[transmission electron microscope](wiki:Transmission_electron_microscopy)** (TEM), a parallel beam illuminates a thin specimen, and the objective, intermediate, and projector lenses form a magnified image of the specimen on a detector.
  All pixels are recorded at once, as in a wide-field light microscope.
- In a **[scanning electron microscope](wiki:Scanning_electron_microscope)** (SEM), the lenses demagnify the source into a small probe, which is scanned across the surface of a bulk specimen.
  Detectors record the secondary and backscattered electrons that leave the surface, one probe position at a time.
- A **[scanning transmission electron microscope](wiki:Scanning_transmission_electron_microscopy)** (STEM) also scans a focused probe, but across a thin specimen, and records the electrons transmitted through it.
  Most modern TEMs can be operated in both TEM and STEM modes, which are related by [reciprocity](#reciprocity).

The widget below shows the ray paths through an SEM and an S/TEM column.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/electron-column.html",
  cells: ["electronColumn", "readoutView"],
}
:::

The S/TEM ray diagrams of the widget are adapted from the [TEM Ray Diagrams](https://www.epfl.ch/labs/lsme/tem-ray-diagrams/) of EPFL, © 2025 Duncan T.L. Alexander, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

:::{tip} Things to try
1. Switch between the SEM and the S/TEM column, and name each component from the source to the detector. Which ones do both columns have?
2. In the S/TEM column, compare the *TEM imaging* and *BF STEM* presets. In which one does a parallel beam reach the sample, and in which one a focused probe?
3. In the SEM, make the spray aperture smaller. Which rays does it stop, and what does that do to the current that reaches the specimen?
:::

(scanning)=
## Scan Dwell Time

A scanning microscope records one pixel at a time, so the time to record an image is

$$
t_\text{image} = N_\text{pixels}\, \tau,
$$

where $\tau$ is the dwell time per pixel.
With a dwell time of 20 µs, a 1024 × 1024 image takes 21 s.
At 1 nm per pixel, that image covers about 1 µm², and an area of (100 µm)², a typical region of a chip or a tissue section, would take more than two days.

The dwell time cannot simply be reduced, because each pixel needs enough electrons to rise above the [shot noise](wiki:Shot_noise) of the beam.
The number of electrons that land on a pixel is $N = I\tau/e$, so a shorter dwell time requires a proportionally larger probe current $I$.
The current that fits into a probe of a given size is limited by the [brightness](#brightness) of the source, and the [probe size](#w07-probe-size) itself is limited by the lenses.

(probe-limits)=
## Limits on the Probe Size

Four effects set the smallest probe a column can form.

- **Diffraction.** A probe formed with semi-angle $\alpha$ cannot be smaller than about $\lambda/\alpha$.
- **Spherical aberration.** Rays at larger angles are focused more strongly, which blurs the probe by an amount that grows as $\alpha^3$ ([W05](#w05-spherical-aberration)).
- **Chromatic aberration.** Electrons with slightly different energies are focused differently, which blurs the probe by an amount that grows as $\alpha$ ([W05](#chromatic-aberration)).
- **Source size.** The probe is a demagnified image of the source, and demagnifying it more reduces the current ([W02](#virtual-source), [W07](#id-curves)).

:::{figure} #fig-w01-probe-size
:label: fig_w01_probe_size
Contributions to the probe diameter of an SEM at 5 kV against the semi-angle, for spherical and chromatic aberration coefficients of 2 mm and an energy spread of 0.7 eV.
Diffraction dominates at small angles and the aberrations at large ones, and the smallest probe, 1.8 nm, forms at about 7.5 mrad.
:::

@fig_w01_probe_size shows this competition for an SEM, in which diffraction favors large angles and the aberrations favor small ones, so there is an optimum.
At 5 kV, chromatic aberration is the stronger of the two aberrations at the optimum, because the energy spread of the source is a larger fraction of the beam energy.
Shifting the optimum means changing the lenses, since smaller aberrations allow larger angles, and so smaller probes and more current.
[W07](#w07-probe-size) gives the formula for each curve, and [W10](#w10-aberration-correctors) shows how correctors change them.

:::{tip} Notebook
The table and figure on this page are made in [](../notebooks/w01-introduction.ipynb).
:::
