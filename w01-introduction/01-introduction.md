---
title: Introduction to Electron Microscopy
short_title: Introduction
numbering:
  enumerator: W01.%s
---

An electron microscope can image individual atoms, map the elements in a semiconductor device, and resolve the structure of a protein.
It does so with a beam of electrons that is formed, focused, and steered by electric and magnetic fields, and this course is about those fields and what they do to the beam.
This first page sets the scene: why we use electrons at all, what the main types of microscopes look like, and what limits them.
We will spend the rest of the course making each of these limits quantitative.

(why-electrons)=
## Why Electrons?

In 1873, Ernst Abbe showed that a microscope cannot resolve details much smaller than

:::{math}
:label: eq_abbe
d = \frac{\lambda}{2 n \sin\alpha},
:::

where $\lambda$ is the wavelength of the light, $n$ the refractive index around the specimen, and $\alpha$ the largest angle at which the objective lens accepts light.
With visible light and the best objectives, $n\sin\alpha \approx 1.4$, so $d$ is about 200 nm, and finer details call for a shorter wavelength.

In 1924, Louis de Broglie proposed that every particle with momentum $p$ has a wavelength $\lambda = h/p$, where $h$ is Planck's constant.
An electron accelerated from rest through a potential $\Phi_0$ has kinetic energy $e\Phi_0$.
At the voltages used in microscopes, tens to hundreds of kilovolts, it moves at a large fraction of the speed of light, and we need the relativistic relation between energy and momentum,

:::{math}
:label: eq_wavelength
\lambda = \frac{h}{p} = \frac{h}{\sqrt{2 m e \hat\Phi_0}}, \qquad \hat\Phi_0 = \Phi_0 \left(1 + \frac{e\Phi_0}{2mc^2}\right),
:::

where $m$ is the rest mass of the electron and $\hat\Phi_0$ is the relativistically corrected potential, which we will meet throughout the course.

| Voltage | $\lambda$ (pm) | non-relativistic $\lambda$ (pm) | $v/c$ |
|---|---|---|---|
| 1 kV | 38.8 | 38.8 | 0.06 |
| 30 kV | 6.98 | 7.08 | 0.33 |
| 200 kV | 2.51 | 2.74 | 0.70 |
| 300 kV | 1.97 | 2.24 | 0.78 |

At 200 kV, the wavelength is 2.5 pm, five orders of magnitude shorter than that of visible light and a hundred times smaller than the distance between atoms.
Yet the best uncorrected electron microscopes resolve about 0.2 nm, and the best corrected ones about 0.05 nm.
The reason is in @eq_abbe, because electron lenses are so imperfect that the angle $\alpha$ has to be kept to about 10 mrad, compared with about 1 rad in a light microscope.
Why electron lenses are imperfect, and what can be done about it, is a large part of this course.

(history)=
## A Short History

The ingredients came together within a few years.
In 1926, Hans Busch showed that the field of a short coil focuses electrons like a glass lens focuses light.
In 1931, Max Knoll and Ernst Ruska built the first electron microscope from two magnetic lenses, and by 1933 Ruska's instruments resolved details beyond the reach of light microscopes.
Ruska shared the 1986 Nobel Prize in Physics for this work.

In 1936, Otto Scherzer proved that every round electron lens has positive spherical and chromatic aberration, which no lens design can remove {cite:p}`10.1007/BF01349606`.
In 1947 he also pointed out ways around his theorem, for example by giving up rotational symmetry.
It took another fifty years of progress in electronics, mechanics, and computing before aberration correctors worked in practice, and in 1998 Haider and coworkers demonstrated a corrected TEM, based on a design by Rose {cite:p}`10.1038/33823`.
Today, corrected microscopes routinely resolve the atoms in a crystal, and their design is one of the destinations of this course (W09–W14).

(microscope-types)=
## Three Kinds of Microscopes

All electron microscopes share the same building blocks:
- an **electron source** that emits the electrons, and an accelerator that brings them to their final energy (W02);
- **lenses**, which focus the beam with rotationally symmetric fields (W03–W06);
- **apertures**, which select part of the beam;
- **deflectors** and **stigmators**, which shift, tilt, and correct the beam with fields of lower symmetry (W09–W10);
- **detectors** for the transmitted or emitted electrons, X-rays, or light.

How they are combined depends on how the image is formed.

- In a **transmission electron microscope** (TEM), a parallel beam illuminates a thin specimen, and the objective, intermediate, and projector lenses form a magnified image of it on a camera.
  All pixels are recorded at once, as in a light microscope.
- In a **scanning electron microscope** (SEM), the lenses demagnify the source into a small probe, which is scanned across the surface of a bulk specimen.
  Detectors record the secondary and backscattered electrons that leave the surface, one pixel at a time.
- A **scanning transmission electron microscope** (STEM) also scans a focused probe, but across a thin specimen, and records the electrons transmitted through it.
  Most modern TEMs can be operated in both modes, and we will see in W04 that the two are related by reciprocity.

The widget below shows the ray paths through an SEM and an S/TEM column, which we will use again in W04, once we know how to compute those paths.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/electron-column.html",
  cells: ["electronColumn", "readoutView"],
}
:::

:::{tip} Things to try
1. Switch between the SEM and the S/TEM column, and name each component from the source to the detector. Which ones do both columns have?
2. In the S/TEM column, compare the *TEM imaging* and *BF STEM* presets. In which one does a parallel beam reach the sample, and in which one a focused probe?
3. In the SEM, make the spray aperture smaller. Which rays does it stop, and what does that do to the current that reaches the specimen?
:::

(scanning)=
## The Time to Scan an Image

A scanning microscope records one pixel at a time, so the time to record an image is

$$
t_\text{image} = N_\text{pixels}\, \tau,
$$

where $\tau$ is the dwell time per pixel.
With a dwell time of 20 µs, a 1024 × 1024 image takes 21 s.
At 1 nm per pixel, that image covers about 1 µm$^2$, and an area of (100 µm)$^2$, a typical region of a chip or a tissue section, takes more than two days.

The dwell time cannot simply be reduced, because each pixel needs enough electrons to rise above the shot noise.
The number of electrons that land on a pixel is $N = I\tau/e$, so a shorter dwell time requires a proportionally larger probe current $I$.
In W02 we will see that the current that fits into a probe of a given size is limited by the brightness of the source, and in W07 that the probe size itself is limited by the lenses.

(probe-limits)=
## What Limits the Probe?

Four effects set the smallest probe a column can form.

- **Diffraction.** A probe formed with semi-angle $\alpha$ cannot be smaller than about $\lambda/\alpha$.
- **Spherical aberration.** Rays at larger angles are focused more strongly, which blurs the probe by an amount that grows as $\alpha^3$ (W05).
- **Chromatic aberration.** Electrons with slightly different energies are focused differently, which blurs the probe by an amount that grows as $\alpha$ (W05).
- **Source size.** The probe is a demagnified image of the source, and demagnifying it more reduces the current (W02, W07).

:::{figure} #fig-w01-probe-size
:label: fig_w01_probe_size
Contributions to the probe diameter of an SEM at 5 kV against the probe semi-angle, for lenses with spherical and chromatic aberration coefficients of 2 mm and an energy spread of 0.7 eV.
Diffraction dominates at small angles and the aberrations at large ones, and the smallest probe, 1.8 nm, forms at about 7.5 mrad.
The formulas are derived in W05–W07.
:::

@fig_w01_probe_size shows this competition for an SEM, in which diffraction favors large angles and the aberrations favor small ones, so there is an optimum.
At 5 kV, chromatic aberration is the stronger of the two aberrations at the optimum, because the energy spread of the source is a larger fraction of the beam energy.
Shifting the optimum means changing the lenses, since smaller aberrations allow larger angles, and so smaller probes and more current.
By W07 we will be able to compute each of these curves for a real column, and from W09 on we will see how correctors change them.

:::{tip} Notebook
The table and figure on this page are made in [](../notebooks/w01-introduction.ipynb).
:::
