---
title: Computing Off-Axial Aberrations
short_title: Fitting Field Aberrations
label: w11-fitting-field-aberrations
numbering:
  enumerator: W11.%s
  equation:
    start: 3
  figure:
    start: 2
---

The [previous page](#w11-off-axial-aberrations) gave each of the five third-order aberrations a pattern, but no numbers.
There are two ways to get those numbers for a real lens, both of which we met in [W05](#w05-spherical-aberration) for spherical aberration alone, either evaluating an integral over the paraxial rays for each coefficient, or tracing many rays through the lens and fitting the aberration polynomial to where they land.
This page sketches the first and does the second with `em-ray-tracer`, for a magnetic lens.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Fit the third-order aberrations of a round lens to rays traced with `em-ray-tracer`.
2. Determine which aberration limits the image at a given distance from the axis.
3. Explain how the position of the aperture changes the off-axial aberrations.
4. Choose a way to correct or avoid each off-axial aberration in a scanning instrument.
:::

(off-axial-perturbation)=
## The Off-Axial Aberration Integrals

In [W05](#aberration-perturbation) we found the spherical aberration of a round lens by perturbation, with @eq_aberration_green.
The same calculation gives the off-axial aberrations, once we let the paraxial ray start away from the axis.

Let's work in the Larmor frame and combine $x$ and $y$ into $u = x + iy$.
A paraxial ray that leaves the object point $w$ with slope $\omega$ is a combination of the two [fundamental rays](#fundamental-rays),

:::{math}
:label: eq_paraxial_off_axis
u_1(z) = \omega\, h(z) + w\, g(z),
:::

where the axial ray $h$ leaves the object on the axis with unit slope, and the field ray $g$ leaves it at unit height, parallel to the axis.
The course reader and slides call them $r_a$ (or $r_\alpha$) and $r_b$ (or $r_\gamma$).

The third-order source $F_3$ of @eq_third_order_ray becomes a sum of cubic terms in $u$, $u'$, and their complex conjugates, such as $|u|^2u$ and $|u'|^2u$.
We evaluate it on the paraxial ray and insert it into @eq_aberration_green, which gives the deviation at the Gaussian image,

:::{math}
:label: eq_off_axial_integral
\Delta u_i = -M \int_{z_o}^{z_i} \sqrt{\frac{\hat\varphi}{\hat\varphi_o}}\; h\, F_3\big(\omega h + w g,\ \omega h' + w g',\ z\big)\, dz .
:::

Since $F_3$ is cubic, $\Delta u_i$ is a cubic polynomial in $\omega$, $w$, and their conjugates.
Its terms are those of @eq_seidel_deviation, and each coefficient is an integral of the field and the two fundamental rays.
Every power of $w$ brings a factor $g$ or $g'$ into the integrand, and every power of $\omega$ a factor $h$ or $h'$.
With the $h$ in front of $F_3$, the integrand of spherical aberration is a product of four axial rays, as in @eq_cs_definition.
Coma has three axial rays and one field ray, astigmatism and field curvature two of each, and distortion one axial ray and three field rays.
The full integrals are long, especially for magnetic lenses, and Hawkes and Kasper's *Principles of Electron Optics* lists them all.
We do not need them, because, as [W05](#cs-check) showed for spherical aberration, tracing and fitting gives the same numbers.

The slides write the polynomial with the position $u_a = \omega\, h(z_a)$ of the ray in the aperture plane $z_a$, in place of its slope, and the object position $u_0 = w$.
Comparing the terms, $C_1 = C_{30}/h_a^3$, $C_2 = \bar c_\mathrm{coma}/h_a^2$, $C_3 = 2c_\mathrm{coma}/h_a^2$, $C_4 = c_\mathrm{curv}/h_a$, $C_5 = c_\mathrm{ast}/h_a$, and $C_6 = c_\mathrm{dist}$, with $h_a = h(z_a)$.

Our coefficients describe bundles of rays centered on the direction of the axis.
An aperture away from the lens selects bundles centered on a different chief ray from each object point.
Expanding around that ray mixes the coefficients, as @eq_shifted_spherical did for spherical aberration, so the off-axial aberrations depend on where the aperture is, as @ex_w11_stop_shift works out.

(fitting-field-aberrations)=
## Tracing and Fitting

Let's take the Glaser lens of the notebook, with $B_0$ = 0.05 T and $a$ = 4 mm, 50 mm from the object.
With 10 kV electrons it images the object 132.2 mm from the object plane, magnified 1.64 times and rotated by 48.9°.

To fit off-axial aberrations, the rays must vary in both slope and object position.
`Rays.from_object_points` sends a cone of rays from each point in a list.
We use the axis and eight points on two rings of 25 and 50 µm radius, each with three cones of 16 rays out to 1 mrad:

```python
rays = Rays.from_object_points(points, semiangle=1e-3, n_azimuthal=16,
                               n_shells=3, voltage=10e3)
solver = ODESolver.nonparaxial(3, IntegratorParams.RK4(dz=1e-5))
tracer = RayTracer.from_models(system, rays, solver=solver)
basis = AberrationBasis.round_lens(3)
coefficients = tracer.fit_aberrations(basis, plane="image",
                                      trace=tracer.trace(), rotation="larmor")
```

The `round_lens` basis holds the shift, the magnification, the defocus $C_{10}$, and the five terms of @eq_seidel_deviation.
`rotation="larmor"` undoes the image rotation before the fit, so that the coefficients refer to the Larmor frame of the lens.
Each coefficient times its powers of $\omega$ (in radians) and $w$ (in meters) gives a deviation at the image, in meters.
Like $C_{30} = |M|\,C_{s,o}$ in @eq_c30_convention, they combine object-side rays with image-side deviations.

:::{table}
:label: table_glaser_aberrations
:align: center

| Aberration | Coefficient | Isotropic (real part) | Anisotropic (imaginary part) |
|---|---|---|---|
| spherical | $C_{30}$ | 5.685 m | – |
| coma | $c_\mathrm{coma}$ | 112.8 | 5.4 |
| astigmatism | $c_\mathrm{ast}$ | 2222 $\mathrm{m^{-1}}$ | 213 $\mathrm{m^{-1}}$ |
| field curvature | $c_\mathrm{curv}$ | 4556 $\mathrm{m^{-1}}$ | – |
| distortion | $c_\mathrm{dist}$ | 45 690 $\mathrm{m^{-2}}$ | 2240 $\mathrm{m^{-2}}$ |

The third-order aberrations of the Glaser lens, fitted with `em-ray-tracer`.
:::

The anisotropic parts are a few percent of the isotropic ones, so in @fig_w11_field_spots the spots are tilted only slightly.

:::{figure} #fig-w11-field-spots
:label: fig_w11_field_spots
Spots of object points 0, 50, 100, 150, and 200 µm from the axis, traced through the Glaser lens with `em-ray-tracer` (green) and predicted by the fitted coefficients of @table_glaser_aberrations (orange), each centered on its centroid.
Every cone of rays has four shells out to 1 mrad.
:::

The fitted polynomial follows every traced ray to within 0.04 nm out to 100 µm from the axis, and to within 0.8 nm at 200 µm, where the spot is 550 nm wide.
What it misses grows with about the fourth power of the distance from the axis, as the fifth-order aberration that the third-order polynomial leaves out should.

The spot at 200 µm is an ellipse, 550 nm wide radially and 220 nm tangentially.
By @eq_seidel_deviation, field curvature and astigmatism together spread the cone of rays over $2(c_\mathrm{curv} \pm c_\mathrm{ast})\alpha u_0^2$ in the two directions.
That gives 540 and 190 nm, and coma adds the rest.

> To fit off-axial aberrations, trace cones from several object points and fit the `round_lens` basis. The coefficients come out complex for a magnetic lens, and the fit is only as good as the third-order polynomial is over the field and aperture we trace.

(field-budget)=
## Aberrations Across the Field

For a cone of half-angle $\alpha$ from an object point a distance $u_0$ from the axis, the patterns of the previous page have the full widths

:::{math}
:label: eq_pattern_sizes
\begin{aligned}
d_\mathrm{sph} &= 2|C_{30}|\alpha^3, & d_\mathrm{coma} &= 3|c_\mathrm{coma}|\alpha^2 u_0, \\
d_\mathrm{ast} &= 2|c_\mathrm{ast}|\alpha u_0^2, & d_\mathrm{curv} &= 2|c_\mathrm{curv}|\alpha u_0^2,
\end{aligned}
:::

at the Gaussian image, and distortion moves the spot by $|c_\mathrm{dist}|u_0^3$.
@fig_w11_field_growth plots them for the Glaser lens at $\alpha$ = 1 mrad.

:::{figure} #fig-w11-field-growth
:label: fig_w11_field_growth
The full width of each aberration pattern, from @eq_pattern_sizes, at the image of the Glaser lens, against the distance of the object point from the axis, for a cone of 1 mrad.
For distortion, the line shows the displacement of the spot.
:::

Within about 30 µm of the axis, spherical aberration dominates, and the image is as sharp as it is on the axis, while coma and field curvature become as large as spherical aberration at 33 and 35 µm.
Further out, field curvature dominates the blur, followed by astigmatism, while distortion moves the spots more than they blur beyond about 200 µm.

These numbers hold for bundles centered on the direction of the axis, as `Rays.from_object_points` makes them.
Such a bundle crosses the lens off-center, about as far from the axis as its object point, and much of its off-axial aberration is the spherical aberration of the lens, seen from off the axis as in @eq_shifted_spherical.
An aperture that centers the bundles on rays through the middle of the lens makes the off-axial aberrations far smaller, as @ex_w11_stop_shift shows.
With a larger aperture angle, spherical aberration grows faster than all the others, so the field over which the image is as good as on the axis grows in proportion to $\alpha$, although that image is itself less sharp.

Each aberration can be dealt with in its own way.

- **Field curvature** is a defocus that depends on position, so a scanning instrument can refocus the objective as it scans (dynamic focus). @ex_w11_fit shows how much this gains.
- **Astigmatism** can likewise be corrected by changing the stigmator with the scan position (dynamic stigmation).
- **Distortion** does not blur, so a scanning instrument can calibrate it out of its scan. In a TEM, it limits how accurately distances can be measured across the image.
- **Coma** cannot be focused away, and it depends on the direction in which each bundle crosses the lens, which is one reason why the pivot point of a scanning [double deflector](#double-deflection) is chosen with care.

In a multi-beam SEM, the beams pass the objective side by side, at fixed distances from its axis, so the outer beams set how many beams the objective can take and how far apart they can be.

> Spherical aberration limits the image near the axis, and the off-axial aberrations dominate beyond a distance set by the aperture. Field curvature and astigmatism can be refocused and stigmated with the scan, distortion can be calibrated, but coma has to be kept small by design.

(off-axial-chromatic)=
## Chromatic Aberrations off the Axis

Chromatic aberration also has off-axial parts, because the magnification and, in a magnetic lens, the image rotation both depend on the energy of the electron.
An electron with a slightly higher energy lands a little closer to or further from the axis, and is turned by a slightly smaller angle.
The image of an off-axis point is then smeared radially and tangentially, by an amount that grows linearly with $u_0$ and with the energy spread.
For the rotation, $\theta \propto 1/\sqrt{\hat\Phi_0}$ in @eq_larmor_angle_preview gives $d\theta/d\delta \approx -\theta/2$, so a lens that rotates the image by a large angle also smears it tangentially.
@ex_w11_anisotropic measures both by tracing at two energies.

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w11-off-axial.ipynb).
:::
