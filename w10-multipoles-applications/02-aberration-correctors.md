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
This page explains how the two kinds of spherical-aberration correctors in use today work.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Explain which assumption of Scherzer's theorem each kind of aberration corrector breaks.
2. Explain how a combination of multipoles produces a round third-order term that can cancel spherical aberration.
3. Derive the round third-order aberration of a thick hexapole.
4. Calculate the hexapole strength that cancels the spherical aberration of the objective in a Rose corrector.
5. Assess the residual aberrations of a corrected column with `em-ray-tracer`.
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
Each octupole then acts on the rays in one direction only, where its push can be made to oppose the round lens, and a third octupole at a round crossover corrects what is left.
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

@fig_w10_corrector_rays traces such a column with `em-ray-tracer`, at 200 kV.
A thin collimator makes the beam parallel in the first hexapole, and two thin lenses of focal length 50 mm, spaced 100 mm apart, make the $-1$ transfer through an intermediate crossover.
The objective is a strong Glaser lens with $h$ = 2.49 mm and $C_s$ = 1.48 mm, and the probe lies inside its field, as the specimen does in a real objective.
The hexapoles are 40 mm long, traced as `MultipoleFieldLens` fields, at the strength $K^* = 37\,800~\mathrm{m^{-2}}$ of @eq_hexapole_k_star.
This leaves a $C_{30}$ of $-4.5$ µm, because the soft edges of the hexapoles make their round term 0.3% larger than @eq_hexapole_pair_c30, and a strength 0.15% lower cancels it.

The cross-sections of the beam in @fig_w10_corrector_rays show the three-fold astigmatism of H1.
Where the beam is wide, the three-fold displacement hardly changes its shape, but near the intermediate crossover, where the round beam is small, it turns the beam into a triangle (b).
With H1 alone, the triangle appears again just above the probe (c), while with both hexapoles the beam there is round (d).

:::{figure} #fig-w10-corrector-rays
:label: fig_w10_corrector_rays
A Rose corrector traced with `em-ray-tracer` at 200 kV: a thin collimator (C) and transfer doublet (TL1, TL2), two 40 mm hexapoles (shaded) at $K^*$, and a strong Glaser objective (OL).
Top: a fan of rays in the $x$–$z$ plane, from the source to the probe.
Bottom: the cross-section of the beam at the planes marked on top, for rings of rays at 10, 20, and 30 mrad, with the ray launched along $x$ at 30 mrad as a dot.
Planes (c) and (d) lie 48 µm above the probe, with H1 alone and with both hexapoles.
:::

@fig_w10_corrector_probe compares the probes of the column.
The radius of the objective alone grows as $\alpha^3$, and H1 alone adds a three-fold astigmatism of 0.59 mm, which grows as $\alpha^2$ and is far larger.
With both hexapoles, $A_2$ and $C_{30}$ cancel, and what remains grows as $\alpha^5$.
The geometric radius overtakes the diffraction radius $0.61\lambda/\alpha$ at about 6 mrad for the objective alone and at about 17 mrad with the corrector, so the corrected probe can use an aperture three times larger, with a diffraction disk three times smaller.

:::{figure} #fig-w10-corrector-probe
:label: fig_w10_corrector_probe
RMS radius at the Gaussian image of rings of rays in the column of @fig_w10_corrector_rays, against their angle, for the objective alone, with H1 alone, and with both hexapoles, and the diffraction radius at 200 kV.
:::

In the corrected column, the fifth-order spherical aberration $C_{50}$ grows from 1.6 mm to 56 mm, and a six-fold astigmatism $A_5$ of 2.3 mm appears, a residual typical of hexapole correctors.
In a corrected microscope, it is these fifth-order aberrations, and the stability of the many power supplies, that set the new limit on the aperture angle.

(hexapole-check)=
## Checking the Corrector with `em-ray-tracer`

To check @eq_hexapole_pair_c30 on its own, @fig_w10_hexapole replaces the Glaser objective by a thin lens with $h$ = 20 mm, so that every aberration comes from the hexapoles, and fits the aberrations at the probe over three decades of $K$.
The traced $C_{30}$ of the pair follows @eq_hexapole_pair_c30 to better than 1%.
The first hexapole alone has $A_2 = Kh^3$, and the pair cancels it to about one part in $10^{10}$ at small strengths.

:::{figure} #fig-w10-hexapole
:label: fig_w10_hexapole
Aberrations at the probe of a hexapole corrector traced with `em-ray-tracer`, against the integrated strength of each hexapole.
The spherical aberration of the pair follows @eq_hexapole_pair_c30, and the three-fold astigmatism of one hexapole follows $Kh^3$, while the pair cancels it.
:::

(chromatic-correction)=
## Chromatic Aberration

Neither corrector changes $C_c$, and correcting it needs elements whose focusing depends on the electron energy in the opposite way to a round lens, such as combinations of electrostatic and magnetic quadrupoles, whose energy dependences differ like those of the deflectors on the [previous page](#w10-deflectors-stigmators), or electron mirrors.
Such correctors exist, but they are rarer and more complicated than spherical-aberration correctors.

> Combinations of multipoles can correct what round lenses cannot, and a pair of thick hexapoles, separated by a $-1$ transfer, leaves only a round, negative spherical aberration that cancels the objective's.

:::{tip} Notebook
The figures on this page are made in [](../notebooks/w10-correctors.ipynb).
:::
