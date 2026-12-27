---
title: Correcting Spherical Aberration
short_title: Aberration Correctors
label: w10-aberration-correctors
numbering:
  enumerator: W10.%s
  equation:
    start: 3
  figure:
    start: 3
---

By [Scherzer's theorem](#scherzer-theorem), a lens that is rotationally symmetric, static, free of space charge, and forms a real image always has positive spherical and chromatic aberration.
In [W07](#optimum-angle) we saw the consequence, a probe limited by $C_s$ and $C_c$ rather than by the wavelength.
A corrector gets around the theorem by giving up rotational symmetry, combining multipoles so that their aberrations cancel those of the round lenses.
This page explains how the two kinds of spherical-aberration correctors in use today work, and checks one of them with `em-ray-tracer`.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Explain how a combination of multipoles produces a round third-order term that can cancel spherical aberration.
2. Derive the round third-order aberration of a thick hexapole.
3. Calculate the hexapole strength that cancels the spherical aberration of the objective in a Rose corrector.
4. Assess the residual aberrations of a corrected column with `em-ray-tracer`.
:::

(round-from-multipoles)=
## Round Effects from Non-Round Elements

The spherical aberration of a round lens is a round, third-order deviation, $\Delta w' \propto -|w|^2 w$ for a ray at height $w$, that bends the outer rays too strongly toward the axis.
To cancel it, we need an element that bends them away, by an amount that is the same in every direction.
A single multipole cannot do this, because its field has $n$-fold symmetry, but a combination of multipoles can, if their non-round parts cancel and leave a round remainder.

(quadrupole-octupole)=
## Quadrupoles and Octupoles

An octupole's field grows as $r^3$, like spherical aberration, but with four-fold symmetry, pushing rays outward along two directions and inward along the two at 45° to them.
Scherzer proposed in 1947 to use quadrupoles to make the beam astigmatic, so that it passes one octupole as a line along $x$, and another as a line along $y$.
Each octupole then acts on the rays in one direction only, where its push can be made to oppose the round lens, and a third octupole at a round crossover takes care of what is left.
Every element has to be aligned and stable to a small fraction of its strength, and a quadrupole–octupole corrector first improved the resolution of a dedicated STEM at the end of the 1990s [@Krivanek_1999].

(thick-hexapole)=
## The Thick Hexapole

A hexapole is simpler, since to first order in its strength it only adds three-fold astigmatism, $A_2$, the triangle of [W09](#four-multipoles), but to second order it also gives a round term.

Take a hexapole of length $L$ and integrated strength $K$, in which a ray obeys $w'' = -(K/L)\,\bar w^2$, as for `em-ray-tracer`'s thin `Multipole(3, K)` spread over $L$.
A ray that enters parallel to the axis at $w_0$ leaves, to first order, with the slope $-K\bar w_0^2$, which is $A_2$.
Inside the hexapole, though, the ray has already moved by $-(K/L)z^2\bar w_0^2/2$ by the time it reaches depth $z$, and the hexapole acts on the moved ray.
Putting the moved ray back into the equation and integrating again gives, at the exit,

:::{math}
:label: eq_thick_hexapole
w' = -K\,\bar w_0^2 + \frac{K^2 L}{3}\,|w_0|^2 w_0 .
:::

The second term is round and third order, and it points away from the axis, opposite to the spherical aberration of a round lens.
It grows with the square of the strength and with the length, so a thin hexapole does not have it.

(hexapole-corrector)=
## Rose's Hexapole Corrector

The three-fold term in @eq_thick_hexapole is far larger than the round one, so it has to be removed without removing the round term.
Rose's design does this with two identical hexapoles and a pair of round lenses between them that images the center of the first onto the center of the second with magnification $-1$.
The inversion turns the three-fold slope of the first hexapole into its opposite at the second, which cancels it.
The round term changes sign under the inversion as well, but so does the ray at the second hexapole, so the round terms of the two hexapoles add up.
An objective of focal length $h$ behind the second hexapole turns slopes into positions in the probe plane, so the pair adds a negative spherical aberration,

:::{math}
:label: eq_hexapole_pair_c30
\Delta C_{30} = -\frac{2}{3}\,K^2 L h^4,
:::

that cancels the objective's own when

:::{math}
:label: eq_hexapole_k_star
K^* = \sqrt{\frac{3C_s}{2Lh^4}}.
:::

Haider and colleagues built it into a 200 kV TEM, the first transmission microscope with corrected spherical aberration [@Haider_1998; @Haider_1998b].

(hexapole-check)=
## Checking the Corrector with `em-ray-tracer`

In @fig_w10_hexapole we build the column from thin lenses, which have no aberrations of their own, and two 40 mm hexapoles traced as `MultipoleFieldLens` fields.
A collimator makes the beam parallel in the first hexapole, two lenses of focal length 50 mm, spaced 100 mm apart, make the $-1$ transfer, and an objective with $h$ = 20 mm focuses the probe.
Over three decades of $K$, the traced $C_{30}$ of the pair follows @eq_hexapole_pair_c30 to better than 1%.
The first hexapole alone has $A_2 = Kh^3$, and the pair cancels it to about one part in $10^{10}$ at small strengths.

:::{figure} #fig-w10-hexapole
:label: fig_w10_hexapole
Aberrations at the probe of a hexapole corrector traced with `em-ray-tracer`, against the integrated strength of each hexapole.
The spherical aberration of the pair follows @eq_hexapole_pair_c30, and the three-fold astigmatism of one hexapole follows $Kh^3$, while the pair cancels it.
:::

Replacing the thin objective by a Glaser lens with $f$ = 8.46 mm and $C_s$ = 166 mm, @eq_hexapole_k_star gives $K^* = 34\,900~\mathrm{m^{-2}}$.
At that strength, the traced column has $C_{30}$ = 3.4 µm, a correction to two parts in $10^5$.
The fifth-order spherical aberration $C_{50}$ grows in the process, from 3.9 m to 60 m.
In a corrected microscope, it is the fifth-order aberrations, and the stability of the many power supplies, that set the new limit on the aperture angle.

(chromatic-correction)=
## Chromatic Aberration

Neither corrector changes $C_c$, and correcting it needs elements whose focusing depends on the electron energy in the opposite way to a round lens, such as combinations of electrostatic and magnetic quadrupoles, whose energy dependences differ like those of the deflectors on the [previous page](#w10-deflectors-stigmators), or electron mirrors.
Such correctors exist, but they are rarer and more complicated than spherical-aberration correctors.
In [W13](#partial-coherence) we see what limiting the energy spread instead does to the contrast transfer of a TEM.

> Combinations of multipoles can correct what round lenses cannot, and a pair of thick hexapoles, separated by a $-1$ transfer, leaves only a round, negative spherical aberration that cancels the objective's.
