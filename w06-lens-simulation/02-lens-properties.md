---
title: From Field to Focal Properties
short_title: Lens Properties
label: w06-lens-properties
numbering:
  enumerator: W06.%s
  equation:
    start: 7
  figure:
    start: 4
---

With a computed field in hand, steps 3 and 4 of the [simulation workflow](#simulation-workflow) are what we did in [W04](#w04-paraxial-ray-equation) and [W05](#w05-spherical-aberration).
On this page we take the fields of the course solvers into `em-ray-tracer`, define the coefficients that describe a lens on its own, compare two ways of running an einzel lens, and test two rules of thumb for magnetic lenses.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Compute the asymptotic focal length and aberration coefficients of a lens from its computed field with `em-ray-tracer`.
2. Convert asymptotic aberration coefficients to image-side coefficients at a finite magnification.
3. Compare the accelerating and decelerating modes of an einzel lens in terms of their aberrations and voltages.
4. Assess the course reader's rules of thumb for weak magnetic lenses against traced coefficients.
:::

(computed-fields-in-ert)=
## A Computed Field in `em-ray-tracer`

`em-ray-tracer` accepts an axial profile in two forms.
`RoundFieldLens.from_axial_samples` takes values on a grid, such as the axial potential from `FDGrid` or a column exported from another program, and fits a [B-spline](wiki:B-spline) to them.
`RoundFieldLens.from_axial_analytical` takes a function of $z$ written with `torch` operations and differentiates it by [automatic differentiation](wiki:Automatic_differentiation).
The boundary-element solution is such a function, @eq_bem_axial, so its derivatives in `em-ray-tracer` are exact.

The potential depends linearly on the electrode voltages, so one solution with 1 V on the middle electrode serves every excitation, and `axial_torch(scale=V_m)` multiplies it by $V_m$.
For a magnetic lens solved for the scalar potential, `axial_torch(scale=-MU0 * NI, derivative=1)` returns the axial field $B(z) = -\mu_0 NI\, \psi_1'(z)$, with $\psi_1$ the solution for one ampere-turn.

```{code} python
from em_ray_tracer import RoundFieldLens
from lens_solvers import MU0

einzel = RoundFieldLens.from_axial_analytical(
    bem.axial_torch(scale=-8000.0, points=2), "electrostatic", z=0.0, half_extent=28 * mm)
magnetic = RoundFieldLens.from_axial_analytical(
    poles.axial_torch(scale=-MU0 * 5000, points=2, derivative=1), "magnetic", z=0.0, half_extent=60 * mm)
```

`em-ray-tracer` adds the beam potential, `Rays.voltage`, to the electrostatic profile, so the profile should vanish where the beam enters and leaves, as a potential measured from the grounded outer electrodes does.
The `points=2` option sums the axial potential over two rings per panel instead of eight.
For panels much shorter than their distance from the axis this changes nothing, and it makes tracing more than ten times faster.

(asymptotic-properties)=
## Asymptotic Properties

The [image-side coefficients](#object-image-side) depend on where the object is.
To describe a lens on its own, we use a parallel beam instead, as if the object were infinitely far upstream.
A ray entering parallel to the axis at height $h$ leaves the lens and crosses the axis.
For rays close to the axis, the crossing point is the **focal plane** $z_F$, and the exit slope is $-h/f$, which defines the image-side **focal length** $f$.
Rays at larger heights cross the axis before $z_F$ and miss it at $z_F$ by

:::{math}
:label: eq_cs_asymptotic
\Delta r = C_{s,\infty}\,\alpha^3 + C_5\,\alpha^5 + \dots,
\qquad \alpha = \frac{h}{f},
:::

which defines the **asymptotic spherical aberration coefficient** $C_{s,\infty}$.
Changing the beam potential by a small relative amount moves the focal plane by

:::{math}
:label: eq_cc_asymptotic
\Delta z_F = C_{c,\infty}\,\frac{\Delta\hat\Phi_0}{\hat\Phi_0},
:::

which defines the **asymptotic chromatic aberration coefficient** $C_{c,\infty}$.
A ray at angle $\alpha$ then misses the focal plane by $C_{c,\infty}\,\alpha\,\Delta\hat\Phi_0/\hat\Phi_0$, the same form as @eq_cc_magnetic.

We measure $C_{s,\infty}$ the way the course reader's appendix describes, by tracing rays at increasing heights and fitting @eq_cs_asymptotic.
@fig_w06_cs_fit shows this for the einzel lens of [W03](#fem-fields) with the middle plate at −8 kV and a 10 kV beam.
The miss distance grows as $\alpha^3$, and plotting $\Delta r/\alpha^3$ against $\alpha^2$ gives a straight line whose intercept is $C_{s,\infty}$ = 640 mm and whose slope is the fifth-order coefficient.
The lens has $f$ = 13.2 mm and $C_{c,\infty}$ = 42.7 mm.
A spherical aberration coefficient fifty times the focal length is typical of a weak electrostatic lens.

:::{figure} #fig-w06-cs-fit
:label: fig_w06_cs_fit
Left: distance from the axis, at the paraxial focal plane, of rays that entered the einzel lens of [W03](#fem-fields) parallel to the axis, against $\alpha = h/f$.
Right: the same data as $\Delta r/\alpha^3$ against $\alpha^2$. The intercept is $C_{s,\infty}$ and the slope is $C_5$.
:::

For a thin lens imaging an object at a finite distance with magnification $M$, the image-side coefficients follow from the asymptotic ones,

:::{math}
:label: eq_cs_magnification
C_{s,i} = (1 + |M|)^4\, C_{s,\infty},
\qquad
C_{c,i} = (1 + |M|)^2\, C_{c,\infty}.
:::

The second relation follows from the thin-lens equation, and the first we can check with `em-ray-tracer`, since for a weak Glaser lens ($f = 36a$), the fitted image-side `C30` agrees with $(1 + |M|)^4 C_{s,\infty}$ to 0.1% from $|M|$ = 0.04 all the way to $|M|$ = 1, where the coefficient is sixteen times the asymptotic one.
A lens used at unit magnification is much worse than the same lens focusing a parallel beam.

(how-accurate)=
## Accuracy of Computed Coefficients

The boundary-element field gives the reference values above.
Solving the same lens with `FDGrid` and passing the axial samples to `em-ray-tracer` gives the errors in @table_fd_errors.

:::{table}
:label: table_fd_errors
:align: center

| grid spacing $h$ | $f$ | $C_{s,\infty}$ | $C_{c,\infty}$ |
|---|---|---|---|
| 0.100 mm | −0.90% | −2.1% | −0.74% |
| 0.050 mm | −0.39% | −0.96% | −0.32% |
| 0.025 mm | −0.19% | −0.48% | −0.16% |

Errors of the einzel lens's focal properties computed from finite-difference fields, relative to the boundary-element values.
:::

The errors halve when $h$ halves, so they fall as $h$, not as $h^2$ as in @fig_w06_convergence, because of the geometry.
The two-tube lens has no corners, but the einzel plates have sharp ones, where the potential varies too rapidly for a regular grid to follow, and the error made there spreads to the axis.
Grading the mesh near corners, as finite-element programs do, or rounding the corners, as real electrodes have, restores the faster convergence.

The course reader puts the agreement between simulations and measurements at a few percent for the excitation at which a lens focuses, and within ten percent for $C_s$.
Numerical error of the size in @table_fd_errors is well below that, and imperfect machining and alignment, which we have ignored, are usually the larger effects.

(einzel-modes)=
## Decelerating and Accelerating Modes

An einzel lens can be run with its middle electrode below the beam potential (decelerating) or above it (accelerating).
Both focus, as we showed in [W04](#paraxial-always-positive), but they are not equally good.
@fig_w06_einzel_modes shows the asymptotic coefficients of the einzel lens of [W03](#fem-fields) in both modes, for a 10 kV beam.

:::{figure} #fig-w06-einzel-modes
:label: fig_w06_einzel_modes
Asymptotic spherical aberration (left) and chromatic aberration relative to the focal length (right) of the einzel lens of [W03](#fem-fields), against focal length, with the middle plate below the beam potential (decelerating) or above it (accelerating).
:::

At the same focal length, the accelerating lens has several times less spherical aberration and between a third and a fifth of the chromatic aberration.
For $f \approx 7.4$ mm, for example, the accelerating lens has $C_{s,\infty}$ = 21 mm and $C_{c,\infty}$ = 5.1 mm, and the decelerating one 138 mm and 28 mm.
In the decelerating lens, the electrons pass the region where the field acts on them at low energy, where a given relative energy change matters most, while in the accelerating lens they pass it fast.
The accelerating lens needs a higher voltage, +60 kV on its middle plate for $f \approx 7.4$ mm with a 10 kV beam, against −9.5 kV for the decelerating lens.

That voltage has to be held off across the gaps, and since on the surface of a conductor the field is normal to it and equal to $\sigma/\varepsilon_0$, the boundary-element charges give the surface field directly.
On the flat faces of the middle plate it is 0.34 V/mm per volt, the voltage divided by the 3 mm gap.
At the sharp corners of the bore the computed field is ten times larger, and it grows further as the panels are refined, because the field at a perfectly sharp edge is infinite.
Real electrodes are rounded, and as a rule of thumb the field between electrodes in vacuum should stay below about 10 kV/mm.

(magnetic-properties)=
## A Magnetic Lens

@fig_w06_magnetic_properties shows the asymptotic properties of the ideal-iron lens of the [previous page](#ideal-iron) at 200 kV, against the excitation parameter $NI/\sqrt{\hat\Phi_0}$.
Two lenses with the same excitation parameter focus the same way, whatever the beam energy, because the paraxial equation contains $B$ only in the combination $B^2/\hat\Phi_0$.

:::{figure} #fig-w06-magnetic-properties
:label: fig_w06_magnetic_properties
Focal length, asymptotic spherical aberration, and asymptotic chromatic aberration of a magnetic lens with ideal iron pole pieces ($S = d = 10$ mm) at 200 kV, in units of the bore diameter.
The dotted line is the course reader's rule of thumb for weak lenses.
:::

As the excitation grows, the focal length falls to a minimum of about $0.6\,d$, here at $NI/\sqrt{\hat\Phi_0} \approx 13.5~\mathrm{A\,V^{-1/2}}$.
Beyond that the rays cross the axis inside the field and are bent back, and the lens becomes weaker again, as the course reader describes for strongly excited objective lenses.
Near the minimum, $C_{s,\infty}$ and $C_{c,\infty}$ are both close to the focal length.

The course reader gives two rules for weak magnetic lenses: $C_c$ approaches $f$, and $C_s$ approaches $2.4 f^3/(S^2 + 0.45\,d^2)$.
The first holds well, with $C_{c,\infty}/f$ = 0.996 at the weakest excitations we traced.
The second gets the scaling right, since the traced $C_{s,\infty}$ grows as $f^3$, but for these pole pieces the prefactor is 1.70 instead of 2.4.
Prefactors like this depend on the shape of the pole pieces, which is one reason to compute rather than estimate.

At the minimum focal length, the peak field is 0.7 T, well below saturation.
Now scale every dimension of the lens by a factor $s$ and keep the excitation.
The field becomes $1/s$ times stronger and $s$ times shorter, so $B_0^2 a^2$, which sets the focusing, is unchanged, so the lens focuses the same way in units of its own size, with $f$, $C_s$, and $C_c$ all multiplied by $s$, while the peak field is divided by $s$.
Saturation at about 2 T therefore stops us at $s \approx 0.35$, a bore of 3.5 mm and a minimum focal length of about 2 mm at 200 kV, with $C_s$ and $C_c$ of the same size, which are the coefficients of real objective lenses.

> Smaller lenses have smaller aberrations, until the field they need saturates the iron or breaks down the vacuum.

:::{tip} Notebook
The figures and numbers on this page are made in [](../notebooks/w06-lens-properties.ipynb).
:::
