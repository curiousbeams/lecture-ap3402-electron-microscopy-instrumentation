---
title: "Appendix B: Notation"
short_title: "B: Notation"
label: appendix-notation
numbering:
  enumerator: B.%s
---

(notation)=
## Symbols

Electron optics has several notations in use, and the course reader, the slides, textbooks, and codes are not always consistent.
@table_symbols lists the symbols used on this site, what they correspond to elsewhere, and how they appear in `em-ray-tracer`.

:::{table}
:label: table_symbols
:align: center

| Symbol | Meaning | Elsewhere | `em-ray-tracer` |
|---|---|---|---|
| $\Phi(r, z)$ | electrostatic potential, measured from the cathode, so that $e\Phi$ is the kinetic energy | $V$, $U$ | beam `voltage` plus the lens's `"electrostatic"` value |
| $\varphi(z) = \Phi(0, z)$ | axial potential | $\Phi(z)$, $V(z)$ | `lens.axial_derivative(0, z)["electrostatic"]` (relative to ground) |
| $\Phi_0$ | beam potential (accelerating voltage) | $U_0$, $V_0$ | `voltage` |
| $\hat\Phi$, $\hat\varphi$ | relativistic potential, $\Phi\left(1 + e\Phi/2mc^2\right)$ | $\Phi^*$, $V^*$ | `relativistic_potential` |
| $\gamma$ | Lorentz factor, $1 + e\Phi/mc^2$ | | `lorentz_factor` |
| $B(z)$ | axial magnetic field | $B_z(z)$ | `lens.axial_derivative(0, z)["magnetic"]` |
| $\eta$ | $\sqrt{e/2m}$ | | `ETA` |
| $x' = dx/dz$ | slope of a ray (not its angle) | $\dot x$ | state columns `x'`, `y'` |
| $g(z)$ | field ray: $g(z_o) = 1$, $g'(z_o) = 0$ | $r_b$ | `Rays.principal`, ray 0 |
| $h(z)$ | axial ray: $h(z_o) = 0$, $h'(z_o) = 1$ | $r_a$ | `Rays.principal`, ray 1 |
| $M$, $M_\alpha$ | lateral and angular magnification | | `gaussian_image()` returns $M e^{i\theta}$ |
| $\theta$ | Larmor (image) rotation | | `system.larmor_angle` |
| $k^2$ | Glaser strength, $\eta^2 B_0^2 a^2 / 4\hat\Phi_0$ | | set through `B0` in `RoundFieldLens.glaser` |
| $k$ | Schiske strength, @eq_schiske | | `k` in `RoundFieldLens.schiske` |
| $C_{s,o}$, $C_{s,i}$ | spherical aberration referred to the object or image side | $C_3$, $C_s$ | `C30` $= \lvert M \rvert\, C_{s,o}$, see @eq_c30_convention |
| $C_{c,o}$, $C_{c,i}$ | chromatic aberration referred to the object or image side | $C_c$ | `C10_d1` $= -\kappa\,\lvert M \rvert\, C_{c,o}$ with `chromatic=1` ([W12](#fitting-chromatic)) |
| $\Delta E / E$ | relative energy deviation | $\Delta U / U$ | state column `delta`: a ray is traced at the potential $\varphi + \delta V$ |

Symbols used on this site, their names elsewhere, and their counterparts in `em-ray-tracer`.
:::

(notation-axial-aberrations)=
## Axial Aberrations

From [W12](#notation-crosswalk) on, we write the axial aberrations in the polar $C_{nm}$ notation used by `em-ray-tracer` and by wave-optics codes such as abTEM.
Here $n$ is the order of the ray deviation in the angle and $m$ is the number of times the aberration repeats around the axis.
For an object-side slope $\boldsymbol{\alpha} = \alpha(\cos\phi, \sin\phi)$, the aberration function is

:::{math}
:label: eq_notation_chi_slope
\chi(\boldsymbol{\alpha}) = \sum_{n,m} \frac{1}{n+1}\, C_{nm}\, \alpha^{n+1} \cos\big(m(\phi - \phi_{nm})\big),
:::

and the ray deviation at the image is its gradient with respect to $\boldsymbol{\alpha}$.
@table_axial_notation names the terms up to third order and the fifth-order spherical aberration.

:::{table}
:label: table_axial_notation
:align: center

| $C_{nm}$ | Name | Haider | Round lens |
|---|---|---|---|
| $C_{10}$ | defocus | $C_1$ | adjustable |
| $C_{12}$ | two-fold astigmatism | $A_1$ | zero |
| $C_{21}$ | axial coma | $B_2$ | zero |
| $C_{23}$ | three-fold astigmatism | $A_2$ | zero |
| $C_{30}$ | spherical aberration | $C_3$, $C_s$ | positive |
| $C_{32}$ | star aberration | $S_3$ | zero |
| $C_{34}$ | four-fold astigmatism | $A_3$ | zero |
| $C_{50}$ | fifth-order spherical aberration | $C_5$ | positive |

Axial aberrations in the $C_{nm}$ and Haider notations, and their values in a round lens.
:::

abTEM's `defocus` is $\Delta f = -C_{10}$, so a positive defocus is an underfocus.

(notation-off-axial-aberrations)=
## Off-Axial Aberrations

In [](#w11-off-axial-aberrations), the third-order deviation at the image of a round lens, for a ray with object-side slope $\omega = x' + iy'$ from the object point $w = x + iy$, is written as

$$
\begin{aligned}
\Delta w = C_{30}|\omega|^2\omega &+ 2c_\mathrm{coma}|\omega|^2 w + \bar c_\mathrm{coma}\,\omega^2\bar w \\
&+ c_\mathrm{ast}\,\bar\omega w^2 + c_\mathrm{curv}|w|^2\omega + c_\mathrm{dist}|w|^2 w .
\end{aligned}
$$

The slides write the same polynomial with the position $u_a = \omega\, h_a$ of the ray in the aperture, where $h_a$ is the axial ray there, and the object position $u_0 = w$.
@table_off_axial_notation converts between the two.

:::{table}
:label: table_off_axial_notation
:align: center

| Term | Name | `em-ray-tracer` | Slides | Complex in a magnetic lens |
|---|---|---|---|---|
| $\lvert\omega\rvert^2\omega$ | spherical aberration | `C30` | $C_1 = C_{30}/h_a^3$ | no |
| $\lvert\omega\rvert^2 w$, $\omega^2\bar w$ | coma | `coma` | $C_3 = 2c_\mathrm{coma}/h_a^2$, $C_2 = \bar c_\mathrm{coma}/h_a^2$ | yes |
| $\bar\omega w^2$ | astigmatism (field astigmatism) | `field_astigmatism` | $C_5 = c_\mathrm{ast}/h_a$ | yes |
| $\lvert w\rvert^2\omega$ | field curvature | `field_curvature` | $C_4 = c_\mathrm{curv}/h_a$ | no |
| $\lvert w\rvert^2 w$ | distortion | `distortion` | $C_6 = c_\mathrm{dist}$ | yes |

The third-order aberrations of a round lens, in `em-ray-tracer` and in the slides.
:::

The imaginary parts are the anisotropic aberrations of magnetic lenses, and they vanish in electrostatic lenses.
`em-ray-tracer` fits these terms with `AberrationBasis.round_lens(3)`, to rays from `Rays.from_object_points`, which are centered on the direction of the axis.
With `rotation="larmor"`, the coefficients refer to the Larmor frame of the lens.

(notation-four-index)=
## The Four-Index Notation

[W12](#four-index-notation) writes every term of the aberration function as $\mathrm{Re}[c_{jklm}\,\omega^j\bar\omega^k w^l\bar w^m]$, the notation of the GPT code, which `em-ray-tracer`'s `AberrationBasis.full` names `o{j}{k}w{l}{m}`.
The order is $j + k + l + m - 1$, the pattern repeats $|j - k|$ times around a cone of rays, and rotational symmetry allows only terms with $(j - k) + (l - m) = 0$.

For axial terms, $C_{nm} e^{im\phi_{nm}} = (n + 1)\, c_{jk00}$ with $n = j + k - 1$ and $m = |k - j|$, and @table_aberration_names converts the others.
Chromatic terms, the same terms times $\delta^c$, are named with the suffix `_d{c}` in `em-ray-tracer`.

(notation-wave-aberrations)=
## Wave Aberrations

From [W13](#w13-wave-aberrations) on, the [aberration function](#aberration-function), a length, is the wavefront error $W$, and $\chi = 2\pi W/\lambda$ is the phase it puts on the wave.
With the spatial frequency $k = \alpha/\lambda$, this is abTEM's

:::{math}
:label: eq_notation_chi_wave
\chi(k, \phi) = \frac{2\pi}{\lambda} \sum_{n,m} \frac{1}{n+1}\, C_{nm}\, (\lambda k)^{n+1} \cos m(\phi - \phi_{nm}).
:::

The sum is the aberration function @eq_notation_chi_slope at the angle $\alpha = \lambda k$, with the same coefficients $C_{nm}$ and angles $\phi_{nm}$.
The two differ in what they describe.
@eq_notation_chi_slope is the length $W$, whose gradient gives the deviation of a ray, and @eq_notation_chi_wave is the phase $2\pi W/\lambda$ that the same wavefront error puts on the wave at the spatial frequency $k$.
Both must use the slopes at the same plane, which for a probe is the specimen, on the image side of the lens ([](#object-image-side)).

@table_wave_notation lists the symbols that go with it, and their names in abTEM and in Jacob and Arjen's book.

:::{table}
:label: table_wave_notation
:align: center

| Symbol | Meaning | Elsewhere |
|---|---|---|
| $W$ | wavefront error, a length | $\chi$ in [W12](#aberration-function) |
| $\chi$ | phase of the wavefront error | $-\gamma$ in Jacob and Arjen's book |
| $\sin\chi$ | contrast transfer function of a weak phase object | $-\sin\gamma$ in the book |
| $\sigma_f$ | standard deviation of the focus, $\kappa C_c\,\sigma_E/E$ | abTEM's `focal_spread` is $\sqrt2\,\sigma_f$ |
| $\sigma_\theta$ | standard deviation of the illumination angle | abTEM's `angular_spread` is $\sqrt2\,\sigma_\theta$ (in mrad) |
| $\ell_c$ | coherence length, $\lambda/2\pi\sigma_\theta$ | |

Symbols of the wave aberrations and their counterparts elsewhere.
:::
