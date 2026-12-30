---
title: From Field to Focal Properties
short_title: Lens Properties
label: w06-lens-properties
numbering:
  enumerator: W06.%s
  equation:
    start: 7
  figure:
    start: 5
---

With a computed field in hand, steps 3 and 4 of the [simulation workflow](#simulation-workflow) are what we did in [W04](#w04-paraxial-ray-equation) and [W05](#w05-spherical-aberration).
On this page we recap those steps by taking the fields of the course solvers into `em-ray-tracer`, defining the coefficients that describe a lens on its own, and comparing two ways of running an einzel lens.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Compute the asymptotic focal length and aberration coefficients of a lens from its computed field with `em-ray-tracer`.
2. Design an einzel lens that meets given limits on its aberrations and on the field between its electrodes.
3. Compare the accelerating and decelerating modes of an einzel lens in terms of their aberrations and voltages.
4. Explain how the focal length and aberrations of an ideal-iron magnetic lens scale with its excitation and size.
:::

(computed-fields-in-ert)=
## A Computed Field in `em-ray-tracer`

`em-ray-tracer` accepts an axial profile in three forms.
`RoundFieldLens.from_axial_samples` takes values on a grid, such as the axial potential from `FDGrid` or a column exported from another program, and fits a [B-spline](wiki:B-spline) to them.
`RoundFieldLens.from_axial_analytical` takes a function of $z$ written with `torch` operations and differentiates it by [automatic differentiation](wiki:Automatic_differentiation).
`RingAxialField` takes the rings of a boundary-element solution, @eq_bem_axial, and computes every derivative of their sum in closed form, so they are exact.

The potential depends linearly on the electrode voltages, so one solution with 1 V on the middle electrode serves every excitation.
`bem.axial_rings()` returns its rings, and `scale=V_m` multiplies their sum by $V_m$.
For a magnetic lens solved for the scalar potential, `axial_rings(derivative=1)` with `scale=-MU0 * NI` gives the axial field $B(z) = -\mu_0 NI\, \psi_1'(z)$, with $\psi_1$ the solution for one ampere-turn.

```{code} python
from em_ray_tracer import RoundFieldLens
from em_ray_tracer.fields import RingAxialField
from lens_solvers import MU0

einzel = RoundFieldLens(
  RingAxialField(bem.axial_rings(), "electrostatic", half_extent=28 * mm, scale=-8000.0),
  z=0.0,
)
magnetic = RoundFieldLens(
  RingAxialField(poles.axial_rings(derivative=1), "magnetic", half_extent=60 * mm, scale=-MU0 * 5000),
  z=0.0,
)
```

`em-ray-tracer` adds the beam potential, `Rays.voltage`, to the electrostatic profile, so the profile should vanish where the beam enters and leaves, as a potential measured from the grounded outer electrodes does.

:::{note} The `points` option
:class: dropdown
`axial_rings` puts two rings on each panel (`points=2`) instead of the eight of the solve.
For panels much shorter than their distance from the axis this changes nothing, and it makes tracing almost twice as fast.
:::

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
The miss distance grows as $\alpha^3$, and plotting $\Delta r/\alpha^3$ against $\alpha^2$ gives a curve whose intercept is $C_{s,\infty}$ = 645 mm and whose slope at $\alpha = 0$ is the fifth-order coefficient $C_5$.
The seventh-order term bends the curve at larger angles, so the fit includes an $\alpha^7$ term.
Just as the terms in $r^3$ complete the [third-order aberration](#semi-angle-scaling), the terms in $r^5$ complete the fifth, so we trace these rays at expansion order 5.
The lens has $f$ = 13.2 mm and $C_{c,\infty}$ = 42.7 mm.
A spherical aberration coefficient fifty times the focal length is typical of a weak electrostatic lens.

:::{figure} #fig-w06-cs-fit
:label: fig_w06_cs_fit
Left: distance from the axis, at the paraxial focal plane, of rays that entered the einzel lens of [W03](#fem-fields) parallel to the axis, against $\alpha = h/f$.
Right: the same data as $\Delta r/\alpha^3$ against $\alpha^2$, with the fit in $\alpha^3$, $\alpha^5$, and $\alpha^7$ dashed. The intercept is $C_{s,\infty}$ and the slope at the origin is $C_5$.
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

The errors halve when $h$ halves, so they fall as $h$, more slowly than the $h^2$ of the [two-tube test](#solver-tests).
The $h^2$ of @eq_fd_stencil holds where the potential is smooth enough for its Taylor expansion over a few grid spacings.
At the edges of the bore, where two faces of a plate meet at a right angle, it is not, because the field grows without bound toward the edge, and the stencil makes its largest errors there.
These errors do not stay at the edges, since the potential at every node depends on all the others, and they slow the convergence everywhere, on the axis too.
The two tubes have no such edges, and neither do three tubes with the bore and voltages of the einzel lens: in the notebook, the axial potential of the three tubes converges as $h^2$, and that of the plates as $h^{1.3}$.
Finite-element programs grade their mesh toward edges for this reason, and real electrodes have rounded edges.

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
For $f \approx 7.4$ mm, the accelerating lens has $C_{s,\infty}$ = 21 mm and $C_{c,\infty}$ = 5.1 mm, and the decelerating one 138 mm and 28 mm, because in the decelerating lens the electrons cross the field slowly, where a given relative energy change matters most.
The price is the voltage: +60 kV on the middle plate for a 10 kV beam, against −9.5 kV, while the field between electrodes in vacuum should stay below about 10 kV/mm.

(magnetic-properties)=
## A Magnetic Lens

@fig_w06_magnetic_properties shows the asymptotic properties of the ideal-iron lens of the [previous page](#ideal-iron) at 200 kV, against the excitation parameter $NI/\sqrt{\hat\Phi_0}$, which sets the focusing at every beam energy, because the paraxial equation contains $B$ only in the combination $B^2/\hat\Phi_0$.

:::{figure} #fig-w06-magnetic-properties
:label: fig_w06_magnetic_properties
Focal length, asymptotic spherical aberration, and asymptotic chromatic aberration of a magnetic lens with ideal iron pole pieces ($S = d = 10$ mm) at 200 kV, in units of the bore diameter.
The dotted line is the course reader's rule of thumb for weak lenses.
:::

As the excitation grows, the focal length falls to a minimum of about $0.6\,d$, at $NI/\sqrt{\hat\Phi_0} \approx 13.5~\mathrm{A\,V^{-1/2}}$, where $C_{s,\infty}$ and $C_{c,\infty}$ are both close to $f$ and the peak field is 0.7 T, well below saturation.
Beyond the minimum, the rays cross the axis inside the field, and the lens becomes weaker again ([](#cardinal-elements)).

The course reader gives two rules for weak magnetic lenses.
The first, $C_c \to f$, holds to 0.4% at the weakest excitations we traced.
The second, $C_s \to 2.4 f^3/(S^2 + 0.45\,d^2)$, gets the scaling right, but for these pole pieces the prefactor is 1.70 instead of 2.4, because it depends on their shape.

Scaling every dimension of the lens down at a fixed excitation shrinks $f$, $C_s$, and $C_c$ in proportion and raises the peak field, until the iron saturates (@ex_w06_scaling).

> Smaller lenses have smaller aberrations, until the field they need saturates the iron or breaks down the vacuum.

:::{tip} Notebook
The figures and numbers on this page are made in [](../notebooks/w06-lens-properties.ipynb).
:::
