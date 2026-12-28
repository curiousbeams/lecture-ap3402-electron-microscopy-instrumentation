---
title: Deflectors and Stigmators
short_title: Deflectors and Stigmators
label: w10-deflectors-stigmators
numbering:
  enumerator: W10.%s
---

This page covers the two kinds of multipoles that every electron microscope has, dipoles that tilt, shift, and scan the beam, and quadrupoles that correct the astigmatism of lenses that are not quite round.
The [next page](#w10-aberration-correctors) covers the multipoles that correct spherical aberration.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the deflection angle and the energy dispersion of electrostatic and magnetic deflectors.
2. Determine the double deflector kicks that tilt the beam about a given pivot point.
3. Correct the two-fold astigmatism of a lens with a stigmator, using `em-ray-tracer`.
:::

(deflection-angle)=
## Deflecting a Beam

A dipole kicks every electron by the same angle, and from @eq_thin_multipole with $n = 1$, an electrostatic deflector with a field $E$ over a length $L$, and a magnetic one with a field $B$, deflect the beam by

:::{math}
:label: eq_deflection_angle
\alpha_E = \frac{\gamma E L}{2\hat\Phi}, \qquad \alpha_B = \frac{\eta B L}{\sqrt{\hat\Phi}}.
:::

The first is @eq_deflector_angle with the relativistic correction, and the second follows from the Lorentz force and the momentum $p = \sqrt{2me\hat\Phi}$.
Electrostatic deflection weakens in proportion to the beam energy, magnetic deflection only with its square root.
Fast scanning at low energies is therefore usually done electrostatically, and deflection at high energies magnetically.

Both kinds deflect slower electrons more, and for a relative energy deviation $\delta = \Delta E/E$, the deflection changes by $-\delta\,\alpha$ for an electrostatic deflector and by $-\delta\,\alpha/2$ for a magnetic one, at low energies.
A deflected beam with an energy spread is therefore smeared out along the deflection.

A [Wien filter](wiki:Wien_filter) puts both fields in the same place, set so that their deflections cancel at the nominal energy.
Their dispersions do not cancel, so the filter disperses the beam by energy while letting the nominal energy through undeflected.

The widget below deflects electrons of three energies with an electric field, a magnetic field, or both crossed as a Wien filter, and plots the deflection against the energy for each of the three.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/wien-dispersion.html",
  cells: ["wienDispersion", "readoutView"],
}
:::

:::{tip} Things to try
1. Compare the electric and the magnetic field at the same deflection. Which one fans the beam out more, and by how much?
2. Cross the two fields as a Wien filter. What happens to the electron at the nominal energy, and to the slower and faster ones?
3. Move $B$ away from the Wien condition. Which electrons now pass straight through?
4. Raise the beam energy at a fixed $\Delta E$. How does the dispersion per eV change, and where in a column would a Wien filter separate energies best?
:::

(double-deflection)=
## Tilting about a Pivot Point

A single deflector tilts the beam about its own center.
To scan an SEM probe, the beam is tilted in front of the objective, which turns the tilt into a displacement of the probe, and for a sample in the back focal plane, the probe moves by $f\tau$ for a tilt $\tau$.
On the left of @fig_w10_deflectors, a single deflector 100 mm above the objective does this, but the beam passes the objective up to 0.2 mm off its axis, where it picks up the [off-axial aberrations](#w11-off-axial-aberrations).

Two deflectors give control over where the beam tilts.
For deflectors at $z_1$ and $z_2$ that should tilt the beam by $\tau$ about a pivot plane $z_p$ without moving it there, the two kicks are

:::{math}
:label: eq_double_deflection
\alpha_1 = -\tau\,\frac{z_p - z_2}{z_2 - z_1}, \qquad \alpha_2 = \tau\,\frac{z_p - z_1}{z_2 - z_1},
:::

which add up to $\tau$ and cancel each other's displacement at $z_p$.
`em-ray-tracer`'s `DoubleDeflector` takes the tilt, the shift, and the pivot plane, and works out the kicks.
On the right of @fig_w10_deflectors, the pivot sits in the objective, and the beam passes through its center at every scan position while the probe moves just as far.
A TEM uses the same pair with the pivot in the specimen plane, to tilt the illumination without moving it off the area being imaged.

:::{figure} #fig-w10-deflectors
:label: fig_w10_deflectors
Scanning a parallel beam across a sample in the back focal plane of a thin objective, traced with `em-ray-tracer`, for five tilts.
Left: one deflector (dashed line).
Right: two deflectors with the pivot in the objective.
:::

(astigmatism-stigmators)=
## Astigmatism and Stigmators

A lens whose bore is slightly elliptical, or whose pole pieces are slightly magnetized in one direction, is a round lens plus a weak quadrupole.
That quadrupole focuses one plane a little more strongly than the other, so a point is imaged into two short lines at right angles, one at each of two foci, with a round disk of least confusion between them.
This is two-fold astigmatism, $A_1$, or $C_{12}$ in the notation of the [notation appendix](#notation).
For a good objective, the astigmatism from machining is of order a micrometer, which is far too much for atomic resolution.

A stigmator cancels it with a quadrupole of the same strength and the opposite orientation.
Since a quadrupole's orientation should be adjustable, a stigmator is two quadrupoles turned 45° with respect to each other, usually wound on eight poles.
Their two strengths set the real and imaginary parts of the correction.

(stigmating-with-ert)=
## Stigmating with `em-ray-tracer`

`em-ray-tracer` can do the stigmation for us, as in @fig_w10_stigmator, where a Glaser objective images a point, and a weak thin quadrupole above it represents the out-of-round bore.
At the image, this adds $|C_{12}|$ = 192 µm, referred to the object side, and 57 µm on the image side.
The top row shows the line foci and the round disk between them.
A second thin quadrupole, the stigmator, starts almost switched off.
We mark its power and orientation as learnable with `.learn("power", "orientation")` and let `RayTracer.optimize` minimize `AberrationTarget("C12")`, the fitted $|C_{12}|^2$ at the image, with `B0`, `a`, and `z_image` those of the Glaser lens:

```{code} python
stigmator = Quadrupole(0.1, z=-20 * a, orientation=0.0, name="stigmator").learn("power", "orientation")
column = OpticalSystem.from_components(
    Quadrupole(2.0, z=-12 * a, orientation=math.radians(30), name="defect"),
    stigmator,
    RoundFieldLens.glaser(B0=B0, a=a, z=0.0, extent=6.0, name="OL"),
    Plane(z=z_image, name="image"),
)
rays = Rays.from_cone(semiangle=0.2 * mrad, n_azimuthal=16, n_shells=3, z=-30 * a, voltage=30e3)
tracer = RayTracer.from_models(column, rays, solver=ODESolver.nonparaxial(3, IntegratorParams.RK4(dz=a / 100)))
tracer.optimize(
    AberrationTarget("C12", basis=AberrationBasis.axial(order=3), plane="image"),
    num_iters=3,
    optimizer_params=OptimizerParams.LBFGS(),
)
```

One step of the LBFGS optimizer brings $|C_{12}|$ below $10^{-11}$ m, and the bottom row shows the stigmated beam focusing to a point.

:::{figure} #fig-w10-stigmator
:label: fig_w10_stigmator
Spots of a Glaser objective with an out-of-round defect, at the image and at the two line foci, before (top) and after (bottom) `em-ray-tracer` optimized the stigmator.
:::

The stigmator sits at a different height than the defect, so it needs a different strength, here $-6.48~\mathrm{m^{-1}}$ against the defect's $2.0~\mathrm{m^{-1}}$.
The two crossed quadrupoles also form a weak [doublet](#quadrupole-doublet), which focuses in both planes, so the image moves by 1.6 µm and the focus has to be readjusted.
On a microscope, the operator does the same by eye, adjusting the two stigmator controls and the focus until the image is sharp.
Astigmatism can also be measured from the image, and then corrected automatically ([](#ronchigram-measurement)).

> A deflector tilts the beam, and a pair of them sets the point about which it tilts, while a stigmator is a quadrupole of adjustable strength and orientation that cancels the astigmatism of an imperfect lens.

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w10-deflectors-stigmators.ipynb).
:::
