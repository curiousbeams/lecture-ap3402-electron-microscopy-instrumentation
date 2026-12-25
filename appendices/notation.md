---
title: Notation
numbering:
  enumerator: A.%s
---

(notation)=
## Symbols

Electron optics has several notations in use, and the course reader, the slides, textbooks, and codes do not always agree.
This appendix lists the symbols used on this site, what they correspond to elsewhere, and how they appear in em-ray-tracer.
It grows with the course.

| Symbol | Meaning | Elsewhere | em-ray-tracer |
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
| $C_{c,o}$, $C_{c,i}$ | chromatic aberration referred to the object or image side | $C_c$ | measured by changing `voltage` (not fitted yet) |
| $\Delta E / E$ | relative energy deviation | $\Delta U / U$ | state column `delta` (not used by the solvers yet) |

em-ray-tracer works in SI units throughout: meters, volts, and tesla.
The ray state is $(x, x', y, y', \delta)$.

(notation-axial-aberrations)=
## Axial Aberrations

From W12 on, we write the axial aberrations in the polar $C_{nm}$ notation used by em-ray-tracer and by wave-optics codes such as abTEM.
Here $n$ is the order of the ray deviation in the angle and $m$ is the number of times the aberration repeats around the axis.
For an object-side slope $\boldsymbol{\alpha} = \alpha(\cos\phi, \sin\phi)$, the aberration function is

$$
\chi(\boldsymbol{\alpha}) = \sum_{n,m} \frac{1}{n+1}\, C_{nm}\, \alpha^{n+1} \cos\big(m(\phi - \phi_{nm})\big),
$$

and the ray deviation at the image is its gradient with respect to $\boldsymbol{\alpha}$.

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

abTEM's `defocus` is $\Delta f = -C_{10}$, so a positive defocus is an underfocus.

% TODO(W11–W12): off-axial (Seidel) terms, their anisotropic parts, and the four-index notation of
% the aberration-fitting week, described in our own words, with em-ray-tracer's coma, field_astigmatism,
% field_curvature, distortion, and o{a}{b}w{c}{d} names.
