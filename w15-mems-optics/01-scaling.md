---
title: Scaling Electron Optics Down
short_title: Scaling
label: w15-scaling
numbering:
  enumerator: W15.%s
---

The lenses in this course so far have electrodes and pole pieces millimeters to centimeters in size, machined on a lathe.
Microfabrication offers another route, in which silicon wafers are patterned by lithography, etched through, and stacked with spacers between them, so that a lens becomes a stack of chips with holes a few hundred micrometers across {cite:p}`10.48550/arXiv.2606.09423`.
Whole columns built this way, **microcolumns**, have been proposed for lithography and inspection, often in arrays {cite:p}`10.1116/1.588666`, and the same technology could bring a monochromator to an ordinary SEM {cite:p}`10.48550/arXiv.2606.09423`.
This page looks at which properties shrink with the lens and which do not, and the [next page](#w15-tolerances) at how precisely a small lens has to be built.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Show that scaling an electrostatic lens at fixed voltages scales its focal length and aberrations by the same factor.
2. Determine the bore radius that gives the smallest probe of a microcolumn when breakdown limits the field between the electrodes.
3. Explain why magnetic lenses cannot be miniaturized in the same way as electrostatic lenses.
:::

(scale-invariance)=
## Scaling an Electrostatic Lens

Take an electrostatic lens and make every dimension $s$ times smaller, keeping its voltages.
Laplace's equation has no length in it, so the new potential is the old one with its coordinates scaled, $\varphi_s(r, z) = \varphi(r/s, z/s)$.
The paraxial ray equation [](#eq_paraxial_electrostatic) contains the potential only through the ratios $\varphi'/\varphi$ and $\varphi''/\varphi$, which become $s^{-1}$ and $s^{-2}$ times their old values at the scaled position.
So if $r(z)$ is a ray of the old lens, then

:::{math}
:label: eq_scaled_ray
r_s(z) = s\, r(z/s)
:::

is a ray of the new one, the old ray scaled by $s$ in both directions.
The same holds for the [exact ray equation](#exact-ray-equations), and with it for the aberrations of every order.
So the focal length, the working distance, and the coefficients $C_s$ and $C_c$ are all proportional to $s$, angles and magnifications do not change, and the fields, $E = -\nabla\varphi$, grow as $1/s$.
Because the ray equations contain the potential only through such ratios, multiplying every voltage, the beam's included, by the same factor also leaves the rays unchanged, up to relativistic corrections, so the optics of an electrostatic lens depends only on the ratios of its voltages.

Let's check this numerically with the three-electrode einzel lens of @fig_w15_lens, which has the proportions of MEMS wafers, with a bore of radius $R$ = 200 µm and electrodes and spacers 300 µm thick, as in the monochromator of {cite:t}`10.48550/arXiv.2606.09423`.
We solve it with the [boundary-element solver](#boundary-elements) and trace it with `em-ray-tracer`.
In its accelerating mode, with the middle electrode 1.94 kV above the outer ones, it focuses a 1 kV parallel beam 800 µm beyond its exit face.

:::{figure} #fig-w15-lens
:label: fig_w15_lens
A MEMS einzel lens with a 200 µm bore radius and 300 µm thick electrodes and spacers, in its accelerating mode for a 1 kV beam.
The outer electrodes (gray) are at the beam potential and the middle one (orange) 1.94 kV above it.
Thin lines are equipotentials, and green lines rays of a parallel beam traced with `em-ray-tracer`.
:::

Solving and tracing the same lens at three sizes, with the same voltages, gives the values in @table_einzel_scaling.

:::{table}
:label: table_einzel_scaling
:align: center

| bore radius $R$ | focal length | working distance | $C_s$ | $C_c$ | field between electrodes |
|---|---|---|---|---|---|
| 2 mm | 16.1 mm | 8 mm | 222 mm | 17.0 mm | 0.65 kV/mm |
| 200 µm | 1.61 mm | 800 µm | 22.2 mm | 1.70 mm | 6.5 kV/mm |
| 20 µm | 161 µm | 80 µm | 2.22 mm | 170 µm | 65 kV/mm |

Focal properties and electrode fields of the einzel lens at three sizes, with the same voltages.
:::

In units of $R$, the three lenses agree to six digits: $f = 8.04R$, $C_s = 111R$, and $C_c = 8.5R$.
In the decelerating mode, the middle electrode at 670 V below the beam gives the same working distance with $C_s = 275R$ and $C_c = 25R$, the difference between the modes that we found in [W06](#einzel-modes).

> Shrinking an electrostatic lens at fixed voltages shrinks all of its aberrations with it, and raises its fields in the same proportion.

(breakdown-limit)=
## The Breakdown Limit

The last column of @table_einzel_scaling limits how small a lens can be at a given voltage, because the field between electrodes in vacuum must stay below about $10^7$ V/m, our rule of thumb from [W06](#einzel-modes), and {cite:t}`10.48550/arXiv.2606.09423` design for $8 \times 10^6$ V/m.
The 2 mm lens is far from this limit, the 200 µm lens close to it, and the 20 µm lens far beyond it.
For a lens with gap $g$ and a voltage difference $V_m$ across it, the largest voltage is $V_m = E_\mathrm{max}\, g$.
Since $V_m$ is tied to the beam voltage $V$ by the ratio the lens needs, a lens smaller than

:::{math}
:label: eq_breakdown_radius
R_c = \frac{V_m}{1.5\,E_\mathrm{max}}
:::

(for our gap $g = 1.5R$) can only be used with a beam voltage proportional to its size.
For the accelerating lens at 1 kV, $V_m$ = 1.94 kV and $R_c$ = 130 µm.

To see what this does to the probe of a microcolumn, let's put the scaled lens into the [probe model](#barth-kruit), with 10 pA from a Schottky source ($B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, $\Delta U$ = 0.5 eV FW50), $C_s$ and $C_c$ from @table_einzel_scaling scaled to each bore, and the best half-angle at each size, as in @fig_w15_microcolumn.

:::{figure} #fig-w15-microcolumn
:label: fig_w15_microcolumn
Left: smallest probe of a microcolumn with the lens of @fig_w15_lens, scaled to bore radius $R$, as its objective, at 1 kV (dashed) and with the voltage lowered left of the dotted line to keep the field between electrodes below $10^7$ V/m (solid).
Right: the four [contributions](#probe-contributions) with the field limit.
:::

At 1 kV and above $R_c$, the probe is a balance of diffraction and chromatic aberration, as for any low-voltage column in [W07](#id-curves).
The chromatic contribution is proportional to $C_c\alpha$ and diffraction to $1/\alpha$, so the best probe goes as $\sqrt{C_c} \propto \sqrt{R}$, and a lens ten times smaller gives a probe about three times smaller, 15.7 nm at $R$ = 2 mm and 5.0 nm at 200 µm.
Below $R_c$ the voltage must fall with $R$, so $\Delta U/V$ grows as $1/R$, which cancels the gain in $C_c$, and diffraction grows as the wavelength does, as $1/\sqrt{V}$.
The probe grows again, to 6.4 nm at $R$ = 20 µm, where the beam voltage is only 154 V.
The best microcolumn sits at the [breakdown](wiki:Electrical_breakdown) limit, here at $R \approx 130$ µm with a 4.1 nm probe, and its working distance is then only 0.5 mm.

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

> A small electrostatic lens has small aberrations, but breakdown limits its voltage, and the best size is the one at which the field between the electrodes reaches that limit.

(magnetic-scaling)=
## Scaling a Magnetic Lens

A magnetic lens scales differently, because its paraxial equation [](#eq_paraxial_magnetic) contains the field through $\eta^2 B^2/4\Phi_0$, so at a fixed beam voltage the rays scale with the lens only if $B \propto 1/s$.
The excitation needed for that field is

:::{math}
:label: eq_magnetic_excitation
NI = \frac{1}{\mu_0}\int B\,dz \propto \frac{1}{s} \cdot s = \text{constant},
:::

the same at every size, while the cross-section of the coil that carries it shrinks as $s^2$.
For a Glaser field with half-width $a$, $\int B\,dz = \pi a B_0$.
Setting it to the same focal length as our einzel lens, $f \approx 8a$, at 1 kV, `em-ray-tracer` gives the values in @table_magnetic_scaling.

:::{table}
:label: table_magnetic_scaling
:align: center

| half-width $a$ | $B_0$ | $NI$ | current density, coil $10a \times 10a$ |
|---|---|---|---|
| 2 mm | 0.031 T | 155 A-turns | 0.4 A/mm² |
| 200 µm | 0.31 T | 155 A-turns | 39 A/mm² |
| 20 µm | 3.1 T | 155 A-turns | 3900 A/mm² |

Field, excitation, and coil current density of a Glaser lens with $f \approx 8a$ at 1 kV, at three sizes.
:::

A coil can carry a few A/mm² continuously, somewhat more with water cooling, and iron pole pieces saturate near 2 T.
The 2 mm lens is easy, the 200 µm lens already needs ten times the current density a coil can sustain, and the 20 µm lens needs a field beyond saturation as well.
At higher beam voltages, $NI$ grows as $\sqrt{\Phi_0}$, and the current densities with it.

> An electrostatic lens can be shrunk at fixed voltages, but a magnetic lens needs the same excitation at every size while the space for its coil shrinks as the square of its size, which is why micro- and MEMS optics is electrostatic.

:::{tip} Notebook
The figures and numbers on this page and the next are made in [](../notebooks/w15-mems-optics.ipynb).
:::
