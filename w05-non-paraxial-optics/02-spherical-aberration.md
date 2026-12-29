---
title: Spherical and Chromatic Aberration
short_title: Spherical Aberration
label: w05-spherical-aberration
numbering:
  enumerator: W05.%s
  equation:
    start: 7
  figure:
    start: 3
---

On the previous page we saw that a round lens images a point to a disk whose radius grows as the cube of the angle, and tracing rays gives the size of that disk for one lens at one setting.
A formula for the coefficient, computed from the paraxial rays, shows which parts of the field contribute and how the coefficient scales.
This page derives that formula, checks it against traced rays, and does the same for the [chromatic aberration](wiki:Chromatic_aberration) caused by the energy spread of the beam.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the chromatic aberration integrals of a round lens by perturbation of the paraxial ray.
2. Calculate the spherical and chromatic aberration coefficients of a round lens from its axial field and its axial ray.
3. Convert aberration coefficients between the object side and the image side of a lens.
:::

(aberration-perturbation)=
## Aberrations as a Perturbation

Let's expand @eq_exact_ray one order beyond paraxial.
For a round lens, in the Larmor frame, all terms of second order vanish by symmetry, and the radial equation takes the form

:::{math}
:label: eq_third_order_ray
r'' + \frac{\gamma\varphi'}{2\hat\varphi}\, r' + \frac{\gamma\varphi'' + \eta^2 B^2}{4\hat\varphi}\, r = F_3(r, r', z),
:::

where the left side is the paraxial equation ([%s](#eq_paraxial_general)) and $F_3$ collects all terms of third order in $r$ and $r'$.
The aberrations are small compared with the paraxial ray, so we can find them by perturbation.
Let's write the ray as the paraxial ray plus a small deviation, $r = r_1 + \Delta r$, and evaluate $F_3$ on the paraxial ray alone.
The deviation then obeys the paraxial equation with $F_3(r_1, r_1', z)$ as a source.

The paraxial equation has the fundamental rays $g$ and $h$ as solutions, so we can solve for $\Delta r$ by variation of constants.
The Wronskian of $g$ and $h$ is known from @eq_wronskian, which gives

:::{math}
:label: eq_aberration_green
\Delta r(z) = \int_{z_o}^{z} \sqrt{\frac{\hat\varphi(\zeta)}{\hat\varphi_o}}\, \Big[g(\zeta)\, h(z) - g(z)\, h(\zeta)\Big]\, F_3(\zeta)\, d\zeta,
:::

with $\hat\varphi_o = \hat\varphi(z_o)$.
At the Gaussian image, $h(z_i) = 0$ and $g(z_i) = M$, so

$$
\Delta r_i = -M \int_{z_o}^{z_i} \sqrt{\frac{\hat\varphi}{\hat\varphi_o}}\; h\, F_3\, dz.
$$

For a ray that leaves an on-axis object point at slope $\alpha$, the paraxial ray is $r_1 = \alpha\, h$.
Since $F_3$ is cubic, $F_3(\alpha h, \alpha h') = \alpha^3 F_3(h, h')$, and the deviation at the image is

:::{math}
:label: eq_cs_definition
\Delta r_i = M\, C_s\, \alpha^3,
\qquad
C_s = -\int_{z_o}^{z_i} \sqrt{\frac{\hat\varphi}{\hat\varphi_o}}\; h\, F_3(h, h', z)\, dz.
:::

This is the **spherical aberration coefficient**, and with it we have recovered the scaling of @fig_w05_cubic, since the error grows as $\alpha^3$ and its coefficient is an integral over the paraxial axial ray.

(cs-integrals)=
## The Aberration Integrals

$F_3$ contains derivatives of the field and of the ray up to high order.
Several integrations by parts remove the higher derivatives, and the results take a compact form.
For a magnetic lens, with $q = \eta^2 / \hat\Phi_0$,

:::{math}
:label: eq_cs_magnetic
C_{s,o} = \int_{z_o}^{z_i} \left[\frac{h'^4}{2} + \frac{q B^2}{4}\, h^2 h'^2 - \frac{q B B''}{8}\, h^4 + \frac{q^2 B^4}{32}\, h^4\right] dz,
:::

and for an electrostatic lens, in the non-relativistic limit,

:::{math}
:label: eq_cs_electrostatic
\begin{aligned}
C_{s,o} = \frac{1}{16\sqrt{\varphi_o}} \int_{z_o}^{z_i} \sqrt{\varphi}
&\left[
  \left(\frac{5}{4}\frac{\varphi''^2}{\varphi^2} + \frac{5}{24}\frac{\varphi'^4}{\varphi^4}\right) h^4 \right. \\
  &\quad \left. + \frac{14}{3}\frac{\varphi'^3}{\varphi^3}\, h^3 h' - \frac{3}{2}\frac{\varphi'^2}{\varphi^2}\, h^2 h'^2\right] dz.
\end{aligned}
:::

Here $h$ is the axial ray with $h(z_o) = 0$ and $h'(z_o) = 1$, and the integrals run over the whole path from the object to the image, drift spaces included.
The subscript $o$ is a reminder that $C_{s,o}$ multiplies the object-side angle $\alpha_o$ in @eq_cs_definition.

> To compute $C_s$ of an optical system, we only need the axial field and one paraxial ray, without any non-paraxial tracing.

The integrands are not unique, since integrating by parts moves contributions from one term to another, and only the total has a physical meaning.
In the form of @eq_cs_magnetic, the term $h'^4/2$ does not involve the field, so the drift spaces contribute too, and the integral must include them.
The field terms weigh $h^4$ and $h^2 h'^2$, so they are largest where the axial ray is far from the axis, and the aberration of a lens is dominated by the region where the beam is widest.

(object-image-side)=
### Object and Image Side

A demagnifying lens, such as a probe-forming lens, takes small angles at the object and makes large angles at the image.
It is usually more natural to refer the aberration to the image-side angle $\alpha_i$.
At equal potentials on both sides, the Helmholtz–Lagrange relation ([%s](#eq_helmholtz_lagrange)) gives $\alpha_o = M \alpha_i$, so @eq_cs_definition becomes

:::{math}
:label: eq_cs_image_side
\Delta r_i = M^4 C_{s,o}\, \alpha_i^3 = C_{s,i}\, \alpha_i^3,
\qquad C_{s,i} = M^4\, C_{s,o}.
:::

For a lens that demagnifies ten times, the image-side coefficient is $10^4$ times smaller than the object-side one, even though they describe the same disk.
When we quote the $C_s$ of an objective lens, we refer it to the specimen side, where the angles are large, which is the image side when the lens forms a probe, and the object side when it forms an image.

(through-focus)=
### Through Focus

A ray with image-side angle $\alpha_i$ crosses the axis a distance $C_{s,i}\,\alpha_i^2$ before the Gaussian image, so the outer rays focus first.
Together, the rays form an envelope, called the [caustic](wiki:Caustic_(optics)), and the beam is narrowest not at the Gaussian image but upstream of it.

:::{figure} #fig-w05-caustic
:label: fig_w05_caustic
A parallel beam of radius $0.1a$ through a Schiske lens ($k = 0.9$, 1 kV), traced with `em-ray-tracer` at expansion order 5 up to the paraxial focus, and extended on either side as straight lines.
The outer rays cross the axis before the paraxial focus.
The orange bar marks the narrowest cross-section of the beam.
:::

When an operator forms a probe on the microscope, they move the specimen to this narrowest plane by adjusting the defocus.

(cs-check)=
## Comparison with Ray Tracing

`em-ray-tracer` can measure the coefficient directly with `fit_aberrations`, which fits the positions of non-paraxial rays at a plane to a polynomial in their launch slopes.
Its coefficient `C30` is the term in $\alpha^3$, in the $C_{nm}$ notation of the [notation appendix](#notation).
Before the fit, it removes the image rotation and inversion, so an uncorrected round lens has a positive `C30`.
The coefficient is referred to the object-side slope, and the deviation is measured at the image, so

:::{math}
:label: eq_c30_convention
C_{30} = |M|\, C_{s,o}, \qquad C_{s,i} = |M|^3\, C_{30}.
:::

`AberrationCoefficients.rescaled(slope_scale=1/abs(M))` does this conversion for every coefficient at once.

Wave-optical codes, such as [abTEM](https://abtem.readthedocs.io), describe a probe by its aberrations at the specimen, so a coefficient from `em-ray-tracer` must first be referred to the specimen side.
For a probe-forming lens, that is the image side, and $C_{s,i} = |M|^3 C_{30}$ is what abTEM takes as its `C30`, in ångström.
[Appendix B](#notation-wave-aberrations) relates the two pictures and lists the other conventions, such as abTEM's defocus $\Delta f = -C_{10}$.

:::{figure} #fig-w05-integral-vs-fit
:label: fig_w05_integral_vs_fit
Image-side spherical aberration of Glaser (left) and Schiske (right) lenses with the object $20a$ upstream, from the aberration integrals (lines) and from fits to rays traced with `em-ray-tracer` (dots).
:::

For the Glaser lens, @eq_cs_magnetic and the fit agree to within $10^{-5}$ over the whole range.
For the Schiske lens, @eq_cs_electrostatic agrees to $5 \times 10^{-4}$ at 1 kV.
The difference is not numerical, since it is $5 \times 10^{-5}$ at 100 V and $5 \times 10^{-3}$ at 10 kV, proportional to the voltage, because `em-ray-tracer` is relativistic, while the Scherzer integral is not.
The relativistic integral, `em_ray_tracer.theory.round_lens_integrals`, agrees with the fit to $5 \times 10^{-6}$ at all three voltages.

Both coefficients fall as the lenses get stronger, in part because a stronger lens forms its image closer to its center, where the field acts on a narrower beam.
For the Glaser lens near $k^2 = 2$, the image-side $C_s$ is about $0.4a$, which is the right order of magnitude for an uncorrected objective lens, with a half-width of a few millimeters and a $C_s$ of about a millimeter.

(scherzer-theorem)=
## Scherzer's Theorem

In @eq_cs_magnetic, the term in $BB''$ can be negative, which suggests looking for a field profile that makes $C_s$ vanish, but Scherzer showed that no such profile exists {cite:p}`10.1007/BF01349606`.
For the magnetic integral, let's write $\beta = qB^2/4$, the coefficient of the paraxial equation $h'' + \beta h = 0$.
Since $\beta'' = q(B'^2 + BB'')/2$, the term in $BB''$ is $-(\beta''/4)\, h^4 + (q/8)\, B'^2 h^4$.
Integrating $-(\beta''/4)\, h^4$ by parts turns it into $\beta' h^3 h'$, with no boundary terms, because $\beta' = 0$ outside the field and $h = 0$ at the object and at the image.
The integrand of @eq_cs_magnetic is then

$$
\frac{h'^4}{2} + \beta h^2 h'^2 + \beta' h^3 h' + \frac{q}{8} B'^2 h^4 + \frac{\beta^2 h^4}{2},
$$

and since $\beta' = qBB'/2$, its terms group into two squares:

:::{math}
:label: eq_cs_squares
C_{s,o} = \int_{z_o}^{z_i} \left[\frac{1}{2}\left(h'^2 - \frac{qB^2}{4}\, h^2\right)^2 + \frac{q}{8}\left(\frac{d}{dz}\big(B h^2\big)\right)^2\right] dz.
:::

Both squares are positive, and the first cannot vanish everywhere, because $h'^2 = 1$ and $h = 0$ at the object, so $C_s > 0$ for every magnetic field.
The integrand of @eq_cs_electrostatic can be written as a sum of squares in the same way, and those of the chromatic aberration coefficients below are positive as they stand.

> **Scherzer's theorem:** A lens that is rotationally symmetric, static, free of space charge, and forms a real image always has positive spherical and chromatic aberration.

Every way of correcting aberrations breaks one of these assumptions.
The correctors in modern microscopes give up rotational symmetry, combining multipole lenses ([W09](#w09-multipole-fields) and [W10](#w10-aberration-correctors)).
Time-dependent fields, and charged foils or space charge in the beam, break the second and third assumptions.
Electron mirrors get around the theorem differently, because the electrons turn around, which our derivation, written for electrons moving forward along $z$, does not allow.

(chromatic-aberration)=
## Chromatic Aberration

No electron source is perfectly monochromatic, with a Schottky emitter having an intrinsic energy spread $\Delta E$ of about 0.7 eV and a cold field emitter about 0.3 eV.
An electron with a slightly higher energy is focused slightly less, so it crosses the axis after the Gaussian image.

We can find the size of the effect with the same perturbation approach.
Changing the beam energy changes the coefficients of the paraxial equation.
The deviation from the reference ray then obeys the paraxial equation with a source term that is linear in the energy change, and @eq_aberration_green applies as before.
For a magnetic lens, the only coefficient that changes is $\eta^2 B^2 / 4\hat\Phi_0$, and the result is

:::{math}
:label: eq_cc_magnetic
\Delta r_i = -M\, C_{c,o}\, \alpha\, \frac{\Delta\hat\Phi_0}{\hat\Phi_0},
\qquad
C_{c,o} = \frac{\eta^2}{4\hat\Phi_0} \int_{z_o}^{z_i} B^2\, h^2\, dz.
:::

The relative change of the relativistic potential is related to the relative change of the kinetic energy by $\Delta\hat\Phi_0/\hat\Phi_0 = \kappa\, \Delta E / E$, with $\kappa = \gamma / (1 + e\Phi_0/2mc^2)$, which is 1.16 at 200 kV.
For an electrostatic lens, in the non-relativistic limit and after one integration by parts,

:::{math}
:label: eq_cc_electrostatic
C_{c,o} = \sqrt{\varphi_o} \int_{z_o}^{z_i} \frac{3}{8}\, \frac{\varphi'^2}{\varphi^{5/2}}\, h^2\, dz,
:::

with the relative energy spread $\Delta\varphi_o/\varphi_o = \Delta E / E$.
Both integrands are positive everywhere, as Scherzer's theorem requires.
Referred to the image-side angle, $C_{c,i} = M^2 C_{c,o}$.

> Chromatic aberration grows linearly with the angle and relative energy spread, while spherical aberration grows with the cube of the angle, so at small angles chromatic aberration limits low-voltage microscopes, where $\Delta E/E$ is large.

`em-ray-tracer` describes the energy of each ray by the relative deviation $\delta = \Delta E/E$, the last column of its state, and a ray with $\delta \neq 0$ is traced through the potential $\varphi + \delta\,\Phi_0$.
The notebook traces two rays with $\delta = \pm 10^{-5}$ through the same lens, and compares their separation at the image with @eq_cc_magnetic and @eq_cc_electrostatic, which agree with it to within $5 \times 10^{-5}$.
For the Glaser lens near $k^2 = 2$, $C_{c,i} \approx 0.66a$, comparable to $C_{s,i}$, as for real objective lenses.

## Fitting with `em-ray-tracer`

The data points in @fig_w05_integral_vs_fit come from a cone of rays traced at a small angle, so that the third-order term dominates the fifth, and fitted with the axial aberration basis at the paraxial image:

```{code} python
from em_ray_tracer import AberrationBasis, IntegratorParams, ODESolver, OpticalSystem, Plane, Rays, RayTracer

system = OpticalSystem.from_components(lens, Plane(z=z_image, name="image"))
rays = Rays.from_cone(semiangle=1e-4, n_azimuthal=16, n_shells=4, z=z_object, voltage=200e3)
tracer = RayTracer.from_models(system, rays, solver=ODESolver.nonparaxial(3, IntegratorParams.RK4(dz=a / 50)))

coefficients = tracer.fit_aberrations(AberrationBasis.axial(order=5), plane="image")
C30 = float(coefficients["C30"])        # = |M| Cs,o
Cs_image = abs(M) ** 3 * C30            # or coefficients.rescaled(slope_scale=1 / abs(M))["C30"]
```

The integrals in @eq_cs_magnetic and @eq_cs_electrostatic need only the paraxial axial ray $h$, which we get from `ODESolver.paraxial` as in [W04](#fundamental-rays), and the axial field derivatives from `lens.axial_derivative(n, z)`.
For magnetic lenses, `em_ray_tracer.theory.cs_integral` evaluates @eq_cs_magnetic for an axial field given as a function, and integrates the axial ray together with it:

```{code} python
from em_ray_tracer.theory import cs_integral

def field(n, z):   # the n-th derivative of B on the axis, as the lens traces it
    with torch.no_grad():
        return float(lens.axial_derivative(n, torch.as_tensor(z, dtype=torch.float64))["magnetic"])

cs = cs_integral(field, voltage=200e3, z_obj=z_object, z_max=20 * a)
cs["Cs_object"], cs["Cs_image"], cs["M"], cs["z_img"]
```

For electrostatic and mixed lenses, `em_ray_tracer.theory.round_lens_integrals` takes the axial potential as a function `potential(n, z)` like `field` above, the axial field, or both, and returns $C_s$ and $C_c$ from the relativistic integrals, which @eq_cs_electrostatic and @eq_cc_electrostatic approximate at low voltages.
The notebook evaluates the integrals of this page itself, and checks its $C_s$ against both functions.

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w05-spherical-aberration.ipynb).
:::
