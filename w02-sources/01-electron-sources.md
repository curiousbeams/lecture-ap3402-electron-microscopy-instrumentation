---
title: Electron Sources and Brightness
short_title: Sources and Brightness
label: w02-electron-sources
numbering:
  enumerator: W02.%s
---

Every electron microscope starts with a source of electrons.
A scanning microscope needs [current in a small probe](#scanning) to image quickly, and a TEM needs a well-collimated beam to show phase contrast, and both requirements depend on one property of the source, its brightness.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Compare thermionic, Schottky, and cold field emission sources in terms of their brightness, energy spread, and virtual source size.
2. Explain why lenses and apertures conserve the reduced brightness of a beam, using the phase space of its rays.
3. Calculate the largest current that a source can deliver into a probe of a given diameter and semi-angle.
:::

(emission)=
## Mechanisms of Electron Emission

The conduction electrons in a metal are bound by the [work function](wiki:Work_function) $\phi_w$, usually a few electronvolts.
To get them into the vacuum, electrons need sufficient energy to clear or [tunnel](wiki:Quantum_tunnelling) through the barrier.
Electron sources use three mechanisms to achieve this:

- **[Thermionic emission](wiki:Thermionic_emission).** Heat the cathode until the high-energy tail of the electron distribution clears the barrier.
  A tungsten hairpin runs at about 2700 K, and a LaB{sub}`6` crystal, with its lower work function, at about 1800 K.
- **[Field emission](wiki:Field_electron_emission).** Apply a field of several volts per nanometer to a sharp tip, so that the barrier becomes thin enough for electrons to tunnel through it at room temperature, as in a cold field emitter.
- **Schottky emission.** Combine both, with a heated tip in a strong field, which lowers the barrier (the [Schottky effect](wiki:Schottky_effect)) without making it thin enough to tunnel through.

A fourth mechanism, photoemission, where a laser pulse supplies the energy, is used in time-resolved microscopy but is not discussed in this course.

The emitter sits in an electron gun, where an extractor (or anode) at a few positive kilovolts pulls the electrons into a beam.
Between the emitter and the extractor, a [Wehnelt](wiki:Wehnelt_cylinder) (for thermionic sources) or suppressor (for Schottky sources) electrode at a negative potential suppresses the emission from the sides of the emitter, so that only electrons from its tip enter the beam.
A gun lens and an accelerator then bring the beam to its final energy, and alignment coils point it down the column.

(virtual-source)=
## The Virtual Source

Seen from the extractor, the electrons appear to come from a small region near the center of the tip, called the virtual source.
For a spherical tip, electrons that leave the surface along its normal all appear to come from the center of the sphere.
Electrons that leave with a small sideways velocity appear to come from a small disk around it, and the size of that disk, $d_v$, is the virtual source size.
The fields in the gun magnify and shift it, so $d_v$ is quoted as seen from the extractor.
A Schottky tip about 1 µm across has a virtual source of a few tens of nanometers, and a cold field emitter one of a few nanometers.
A thermionic gun instead forms a real crossover in front of the cathode, tens of micrometers across, which serves as its source.

The lenses downstream of the gun image the virtual source onto the specimen, not the emitting surface.
In a probe-forming instrument they demagnify it, and the angles of the rays grow by the same factor.

(brightness)=
## Brightness

A beam of electrons can be described by how much current it carries, how small an area that current passes through, and over how large a range of angles it uses.
The **brightness** is defined as:

:::{math}
:label: eq_brightness
B = \frac{d^2 I}{dA\, d\Omega},
:::

where $d^2 I$ is the current that passes through a small area $dA$ within a small solid angle $d\Omega$, in $\mathrm{A\,m^{-2}\,sr^{-1}}$.

An aperture changes neither the current density nor the angular density of the rays that pass through it, but reduces the area or the angle, and the current with it, so it leaves $B$ unchanged.
A lens does not change $B$ either, because if it demagnifies a source image, the area shrinks and the solid angle grows by the same factor, by the Helmholtz–Lagrange relation ([%s](#eq_helmholtz_lagrange)).

Acceleration does change $B$, because the transverse momentum of an electron is unchanged by a field along the axis, while its longitudinal momentum grows, so its angle shrinks as $1/p$ and the solid angle as $1/p^2$.
With $p^2 = 2me\hat\Phi$, the quantity that is conserved through the whole column is instead the **reduced brightness**

:::{math}
:label: eq_reduced_brightness
B_r = \frac{B}{\hat\Phi},
:::

in $\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$.
The course reader defines $B_r = B/\Phi$, which is the same at low voltage and 20% larger at 200 kV.

:::{figure} #fig-w02-phase-space
:label: fig_w02_phase_space
Rays traced with `em-ray-tracer` from a source of 10 µm rms size and 2 mrad half-angle, in the $(x, x')$ plane at the source and at its image, demagnified three times by a thin lens.
The lens shrinks the cloud in $x$ and stretches it in $x'$, and an aperture removes 38% of the rays (gray), but the density of points is unchanged.
:::

@fig_w02_phase_space shows what brightness measures.
Each ray is a point in the space of positions and slopes, its [phase space](wiki:Phase_space), and the brightness is the density of points per unit current.
[Liouville's theorem](wiki:Liouville's_theorem_(Hamiltonian)) states that this density cannot change along the beam, as long as the only forces on the electrons come from the fields of the optics and not from each other.
Apertures can cut away parts of the cloud, and lenses can reshape it, but nothing in the optics can compress it.

> Reduced brightness is set by the source and conserved through the column.

Only two effects change it: Coulomb interactions between electrons ([W08](#two-effects)) and energy filtering, which removes electrons from within the cloud.

(probe-current)=
### Current in a Probe

Conservation of brightness tells us how much current a source can put into a probe of diameter $d$ formed with a semi-angle $\alpha$.
With $A = \pi d^2/4$ and $\Omega = \pi\alpha^2$,

:::{math}
:label: eq_probe_current
I = \frac{\pi^2}{4}\, B_r\, \hat\Phi_0\, d^2 \alpha^2.
:::

For a Schottky source with $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$ at 200 kV ($\hat\Phi_0 = 239$ kV), a 0.1 nm probe at a semi-angle of 20 mrad can carry at most about 0.2 nA.
Halving the probe diameter costs a factor of four in current, and so does halving the angle.
Aberrations limit [how large $\alpha$ can be](#optimum-angle), which makes @eq_probe_current the starting point of every probe-forming calculation.

In practice, a probe does not have sharp edges, and the course reader defines a practical brightness with the diameter that contains 50% of the current, the FW50, which we use from [W07](#fw50) on.

(energy-spread)=
## Energy Spread

The electrons leave the emitter with slightly different energies, and the acceleration leaves the spread $\Delta E$ unchanged.
It is broadened further by Coulomb interactions in the gun (the [Boersch effect](#two-effects)) and by instabilities in the high voltage.
$\Delta E$ blurs the probe through the [chromatic aberration](#chromatic-aberration) of the lenses, by an amount proportional to $\alpha\, \Delta E/E$.
A monochromator can reduce $\Delta E$ by filtering out electrons, which also reduces the current, so the quantity it conserves is $B_r / \Delta E$.

(source-types)=
## Electron Sources

:::{table}
:label: table_sources
:align: center

| Source | Emission | $B_r$ ($\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$) | $\Delta E$ (eV) | Virtual source |
|---|---|---|---|---|
| Tungsten hairpin | thermionic, ~2700 K | $\sim 10^4$ | 1.5–3 | 20–50 µm (crossover) |
| LaB{sub}`6` | thermionic, ~1800 K | $10^5$–$10^6$ | 1–1.5 | 5–20 µm (crossover) |
| Schottky | Schottky, ~1800 K | $10^7$–$10^8$ | 0.5–1 | 20–50 nm |
| Cold field emitter | field emission, room temperature | $10^8$–$10^9$ | 0.3–0.5 | 3–5 nm |

Typical reduced brightness, energy spread, and virtual source size of the four common electron sources.
:::

The values in @table_sources are typical orders of magnitude.
A cold field emitter is the brightest and has the smallest energy spread, but it needs an extremely good vacuum and its emission fluctuates.
A Schottky source is somewhat less bright and more stable, and it is used in most modern SEMs and TEMs.
Thermionic sources are cheap and robust, and they deliver large total currents, but at a brightness several orders of magnitude lower.

:::{tip} Notebook
The figure on this page is made in [](../notebooks/w02-sources-coherence.ipynb).
:::
