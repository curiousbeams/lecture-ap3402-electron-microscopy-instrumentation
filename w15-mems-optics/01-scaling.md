---
title: Scaling Electron Optics Down
short_title: Scaling
numbering:
  enumerator: W15.%s
---

Every lens in this course so far has been machined: electrodes and pole pieces of millimeters to centimeters, turned on a lathe.
Microfabrication offers another route.
Silicon wafers can be patterned by lithography and etched through, and stacked with spacers between them, so that a lens becomes a stack of chips with holes a few hundred micrometers across {cite:p}`10.48550/arXiv.2606.09423`.
Whole columns built this way, **microcolumns**, have been proposed for lithography and inspection, often in arrays {cite:p}`10.1116/1.588666`, and the same technology could bring a monochromator to an ordinary SEM {cite:p}`10.48550/arXiv.2606.09423`.
This week asks what changes when electron optics is made this small.
This page is about scaling: what shrinks with the lens, and what does not.
The [next page](./02-tolerances.md) is about tolerances: how precisely a small lens has to be built.

(scale-invariance)=
## Electrostatic Lenses Scale

Take an electrostatic lens and make every dimension $s$ times smaller, keeping its voltages.
Laplace's equation has no length in it, so the new potential is the old one with its coordinates scaled, $\varphi_s(r, z) = \varphi(r/s, z/s)$.
The paraxial ray equation [](#eq_paraxial_electrostatic) contains the potential only through the ratios $\varphi'/\varphi$ and $\varphi''/\varphi$, which become $s^{-1}$ and $s^{-2}$ times their old values at the scaled position.
So if $r(z)$ is a ray of the old lens, then

:::{math}
:label: eq_scaled_ray
r_s(z) = s\, r(z/s)
:::

is a ray of the new one: every ray is the old ray, scaled.
The same holds for the exact ray equation of W05, and with it for the aberrations of every order.
So the focal length, the working distance, and the coefficients $C_s$ and $C_c$ are all proportional to $s$, while angles and magnifications do not change.
The fields, $E = -\nabla\varphi$, grow as $1/s$.
There is a second symmetry: multiplying every voltage, the beam's included, by the same factor leaves the rays unchanged as well, up to relativistic corrections.
An electrostatic lens knows only the ratios of its voltages.

Let's check this numerically.
@fig_w15_lens shows a three-electrode einzel lens with the proportions of MEMS wafers: a bore of radius $R$ = 200 µm, and electrodes and spacers 300 µm thick, as in the monochromator of {cite:t}`10.48550/arXiv.2606.09423`.
We solve it with the boundary-element solver of W06 and trace it with em-ray-tracer.
In its accelerating mode, with the middle electrode 1.94 kV above the outer ones, it focuses a 1 kV parallel beam 800 µm beyond its exit face.

:::{figure} #fig-w15-lens
:label: fig_w15_lens
A MEMS einzel lens, with a bore radius of 200 µm and 300 µm thick electrodes and spacers, in its accelerating mode for a 1 kV beam.
The outer electrodes (grey) are at the potential of the beam, and the middle one (orange) is 1.94 kV above it.
The thin lines are equipotentials, and the green lines rays of a parallel beam traced with em-ray-tracer.
:::

Solving and tracing the same lens at three sizes, with the same voltages, gives:

| bore radius $R$ | focal length | working distance | $C_s$ | $C_c$ | field between electrodes |
|---|---|---|---|---|---|
| 2 mm | 16.1 mm | 8 mm | 222 mm | 17.0 mm | 0.65 kV/mm |
| 200 µm | 1.61 mm | 800 µm | 22.2 mm | 1.70 mm | 6.5 kV/mm |
| 20 µm | 161 µm | 80 µm | 2.22 mm | 170 µm | 65 kV/mm |

In units of $R$, the three lenses agree to six digits: $f = 8.04R$, $C_s = 111R$, and $C_c = 8.5R$.
In the decelerating mode, the middle electrode at 670 V below the beam gives the same working distance with $C_s = 275R$ and $C_c = 25R$, the difference between the modes that we found in W06.

> Shrinking an electrostatic lens at fixed voltages shrinks all of its aberrations with it, and raises its fields in the same proportion.

(breakdown-limit)=
## Breakdown Sets the Scale

The last column of the table is the catch.
Between electrodes in vacuum, the field must stay below about $10^7$ V/m, our rule of thumb from W06, and {cite:t}`10.48550/arXiv.2606.09423` design for $8 \times 10^6$ V/m.
The 2 mm lens is far from this limit, the 200 µm lens close to it, and the 20 µm lens far beyond it.
For a lens with gap $g$ and a voltage difference $V_m$ across it, the largest voltage is $V_m = E_\mathrm{max}\, g$.
Since $V_m$ is tied to the beam voltage $V$ by the ratio the lens needs, a lens smaller than

:::{math}
:label: eq_breakdown_radius
R_c = \frac{V_m}{1.5\,E_\mathrm{max}}
:::

(for our gap $g = 1.5R$) can only be used with a beam voltage proportional to its size.
For the accelerating lens at 1 kV, $V_m$ = 1.94 kV and $R_c$ = 130 µm.

What does this do to a microcolumn's probe?
Let's put the scaled lens into the probe model of W07: 10 pA from a Schottky source ($B_r = 10^8$ A m$^{-2}$ sr$^{-1}$ V$^{-1}$, $\Delta U$ = 0.5 eV FW50), with $C_s$ and $C_c$ from the table scaled to each bore, and the best half-angle at each size.
@fig_w15_microcolumn shows the result.

:::{figure} #fig-w15-microcolumn
:label: fig_w15_microcolumn
Left: the smallest probe of a microcolumn whose objective is the lens of @fig_w15_lens scaled to bore radius $R$, for 10 pA from a Schottky source at 1 kV (dashed) and with the field between the electrodes kept below $10^7$ V/m (solid).
Right: the four contributions of W07 at the best half-angle, with the field limit.
Left of the dotted line, the beam voltage falls in proportion to $R$.
:::

At 1 kV and above $R_c$, the probe is a balance of diffraction and chromatic aberration, as for any low-voltage column in W07.
The chromatic contribution is proportional to $C_c\alpha$ and diffraction to $1/\alpha$, so the best probe goes as $\sqrt{C_c} \propto \sqrt{R}$: a lens ten times smaller gives a probe about three times smaller, 15.7 nm at $R$ = 2 mm and 5.0 nm at 200 µm.
Below $R_c$ the voltage must fall with $R$.
Then $\Delta U/V$ grows as $1/R$, which cancels the gain in $C_c$, and diffraction grows as the wavelength does, as $1/\sqrt{V}$.
The probe grows again, to 6.4 nm at $R$ = 20 µm, where the beam voltage is only 154 V.
The best microcolumn sits at the breakdown limit, here at $R \approx 130$ µm with a 4.1 nm probe, and its working distance is then only 0.5 mm.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/probe-size.html",
  cells: ["probeSize", "readoutView"],
}
:::

:::{tip} Things to try
1. Enter the 200 µm lens: 1 kV, 10 pA, $C_s$ = 22 mm, and $C_c$ = 1.7 mm. Check that the probe is about 5 nm, and note which contributions balance at the best angle.
2. Scale the lens down by ten, to $C_s$ = 2.2 mm and $C_c$ = 0.17 mm, but keep the beam at 1 kV, as if breakdown did not exist. How much smaller is the probe?
3. Now respect the field limit: the 20 µm lens can take only about 150 V. Lower the voltage to the widget's lowest, 200 V, and watch the chromatic and diffraction terms grow.
4. Switch to a cold field emitter. Does it change where the best size lies, or only how small the probe gets?
:::

> A small electrostatic lens has small aberrations, but breakdown caps its voltage. The best size is where the field between the electrodes reaches its limit.

(magnetic-scaling)=
## Magnetic Lenses Do Not

A magnetic lens scales differently.
Its paraxial equation [](#eq_paraxial_magnetic) contains the field through $\eta^2 B^2/4\Phi_0$, so at a fixed beam voltage, the rays scale with the lens only if $B \propto 1/s$.
The excitation needed for that field is

:::{math}
:label: eq_magnetic_excitation
NI = \frac{1}{\mu_0}\int B\,dz \propto \frac{1}{s} \cdot s = \text{constant},
:::

the same at every size, while the cross-section of the coil that carries it shrinks as $s^2$.
For a Glaser field with half-width $a$, $\int B\,dz = \pi a B_0$.
Setting it to the same focal length as our einzel lens, $f \approx 8a$, at 1 kV, em-ray-tracer gives:

| half-width $a$ | $B_0$ | $NI$ | current density, coil $10a \times 10a$ |
|---|---|---|---|
| 2 mm | 0.031 T | 155 A-turns | 0.4 A/mm² |
| 200 µm | 0.31 T | 155 A-turns | 39 A/mm² |
| 20 µm | 3.1 T | 155 A-turns | 3900 A/mm² |

A coil can carry a few A/mm² continuously, somewhat more with water cooling, and iron pole pieces saturate near 2 T.
The 2 mm lens is easy, the 200 µm lens already needs ten times the current density a coil can sustain, and the 20 µm lens needs a field beyond saturation as well.
At higher beam voltages, $NI$ grows as $\sqrt{\Phi_0}$ and the situation is worse.

> Electrostatic lenses shrink at fixed voltages, and magnetic lenses do not: their excitation stays the same while the space for the coil vanishes. Micro- and MEMS optics is electrostatic optics.

:::{tip} Notebook
The figures and numbers on this page and the next are made in [](../notebooks/w15-mems-optics.ipynb).
:::
