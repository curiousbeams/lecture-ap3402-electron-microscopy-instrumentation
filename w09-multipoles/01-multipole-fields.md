---
title: Multipole Fields
short_title: Multipole Fields
label: w09-multipole-fields
numbering:
  enumerator: W09.%s
---

The round lenses of the previous weeks focus a beam, but they cannot steer it.
To move a beam across a sample, to bring it back onto the axis after a misaligned lens, or to undo the [astigmatism](wiki:Astigmatism_(optical_systems)) of a lens that is not quite round, we need forces that point in a given direction.
Fields that do this have no rotational symmetry, and they come from electrodes or pole pieces arranged around the beam, called [multipoles](wiki:Multipole_magnet).
This page works out their fields and how to make them from real electrodes, and the [next page](#w09-quadrupole-optics) treats the quadrupole as a lens.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the potential and the field of a multipole of order $n$ from Laplace's equation.
2. Describe the effect of a thin dipole, quadrupole, hexapole, and octupole on a beam.
3. Calculate the harmonics that a set of electrodes produces from a Fourier analysis.
4. Design a set of electrodes that produces a given multipole without its lowest unwanted harmonics.
:::

(why-multipoles)=
## Uses of Multipoles

All electron microscopes need several kinds of multipoles.
- **Deflectors** (dipoles) tilt and shift the beam to align it with the lenses, and scan it across the sample.
- **[Stigmators](wiki:Stigmator)** (quadrupoles) correct the astigmatism of lenses whose bores or pole pieces are slightly out of round.
- **Correctors** combine quadrupoles, hexapoles, and octupoles to cancel the spherical and chromatic aberration of the objective.

(multipole-expansion)=
## The Multipole Expansion

We'll start with a long multipole, whose potential does not change along $z$.
Laplace's equation in the cross-section, in polar coordinates, is solved by $r^n\cos n\varphi$ and $r^n\sin n\varphi$ for every integer $n$, so inside a bore of radius $a$ the general potential is

:::{math}
:label: eq_multipole_expansion
\Phi(r, \varphi) = \sum_{n=0}^{\infty}\left(\frac{r}{a}\right)^n\left(\phi_n\cos n\varphi + \psi_n\sin n\varphi\right).
:::

Each term is a multipole of order $n$, whose strength, $\phi_n$ (normal) or $\psi_n$ (skew), is the amplitude of its potential on the bore wall, $r = a$, where the electrodes sit.
The skew term is the normal one turned by $90°/n$.
With the complex coordinate $w = x + iy$, each term is the real part of a power of $\bar w = x - iy$:

:::{math}
:label: eq_multipole_complex
\Phi = \mathrm{Re}\sum_n A_n\bar w^{\,n}, \qquad A_n = \frac{\phi_n + i\psi_n}{a^n}.
:::

The field follows from the derivative, $E_x + iE_y = -2\,\partial\Phi/\partial\bar w$:

:::{math}
:label: eq_multipole_field
E_x + iE_y = -n A_n\bar w^{\,n-1}.
:::

> A multipole of order $n$ has a field that grows as $r^{n-1}$ and repeats $n$ times around the axis, so the low orders act on the whole beam, and the high orders mostly on its edge.

(four-multipoles)=
## Dipoles to Octupoles

@fig_w09_multipole_fields shows the equipotentials and the force on an electron, $\mathbf F = e\nabla\Phi$, for the first four multipoles.

- **The dipole** ($n = 1$) has a uniform field, so every electron gets the same kick, and the beam is deflected as a whole.
- **The quadrupole** ($n = 2$) has a field that grows linearly with the distance from the axis, like a lens. It pulls electrons outward along one axis and pushes them inward along the other, so it focuses in one plane and defocuses in the other.
- **The hexapole** ($n = 3$) has a field that grows as $r^2$, with three-fold symmetry. Close to the axis it does almost nothing, but it bends the edge of a wide beam into a triangle.
- **The octupole** ($n = 4$) has a field that grows as $r^3$, like spherical aberration, but with four-fold symmetry instead of round.

:::{figure} #fig-w09-multipole-fields
:label: fig_w09_multipole_fields
Equipotentials (gray) and the force on an electron (green arrows) inside a dipole, quadrupole, hexapole, and octupole.
The arcs mark electrodes at a positive (orange) and negative (blue) potential.
:::

A short multipole of length $L$ acts on a beam like a thin element that changes the slope of every electron.
Integrating @eq_multipole_field over $L$, with the force $-e\mathbf E$ and the momentum of the electron, gives

:::{math}
:label: eq_thin_multipole
\Delta w' = \frac{\gamma\, n L}{2\hat\Phi}\,A_n\bar w^{\,n-1},
:::

where $\gamma$ is the Lorentz factor and $\hat\Phi$ the relativistic beam potential.
`em-ray-tracer`'s thin `Multipole(order, power, z)` applies exactly this kick, written as $\Delta w' = -K\bar w^{\,n-1}$ with a complex power $K$.
@fig_w09_footprints uses it to show what a round, parallel beam looks like a short distance behind each multipole.
The dipole shifts it, the quadrupole stretches it into an ellipse, the hexapole bends it into a triangle, and the octupole into a square with drawn-out corners.

:::{figure} #fig-w09-footprints
:label: fig_w09_footprints
A round, parallel beam (dotted circle) a short distance behind thin multipoles, traced with `em-ray-tracer`.
The color of each electron marks how far from the axis it started.
:::

(magnetic-multipoles)=
## Magnetic Multipoles

Magnetic multipoles are built from pole pieces with coils, and in the space between the poles the magnetic scalar potential obeys the same Laplace equation.
A pole wound with $N$ turns carrying a current $I$ is equivalent to an electrode at the potential $NI$.
The field pattern is the same, but the force on an electron moving along the axis, $-e\mathbf v\times\mathbf B$, is perpendicular to $\mathbf B$, so a magnetic multipole acts like an electrostatic one turned by $90°/n$: its normal term acts like the electrostatic skew term of @eq_multipole_expansion, and the other way round.
Magnetic multipoles are used where the beam energy is high, and electrostatic ones where it is low, or where they must switch fast, as in scanning.

(electrode-harmonics)=
## Harmonics of Real Electrodes

Real electrodes are metal segments at fixed voltages, separated by gaps, so the potential $V(\varphi)$ that they set on the bore wall is not a pure $\cos n\varphi$.
At $r = a$, @eq_multipole_expansion is a Fourier series in $\varphi$, so the strengths are the Fourier coefficients of $V(\varphi)$,

:::{math}
:label: eq_electrode_harmonics
\phi_n = \frac{1}{\pi}\int_0^{2\pi}V(\varphi)\cos n\varphi\,d\varphi, \qquad
\psi_n = \frac{1}{\pi}\int_0^{2\pi}V(\varphi)\sin n\varphi\,d\varphi.
:::

Any set of electrodes therefore also makes unwanted multipoles, of higher order than the intended one, which grow faster with $r$ and matter most for wide beams.

@fig_w09_deflector_harmonics compares three designs of a deflector.
- **Two plates**, each covering half the circle at $\pm U$, give a dipole with a hexapole of a third of its strength at the bore wall.
- **Two 120° electrodes** at $\pm U$, separated by grounded 60° electrodes, cancel the hexapole. The first unwanted term is then $n = 5$, at a fifth of the dipole.
- **Eight electrodes**, with $\pm U_1$ on the four next to the $y$ axis and $\pm U_2$ on the four next to the $x$ axis, cancel both $n = 3$ and $n = 5$ when $U_2/U_1 = 1 + \sqrt 2$. The first unwanted term is $n = 7$.

At half the bore radius, the field of the eight-electrode deflector deviates from uniform by about 1%, against 5% for the 120° electrodes and 20% for the two plates.

:::{figure} #fig-w09-deflector-harmonics
:label: fig_w09_deflector_harmonics
Three electrostatic deflectors.
Top: their electrodes and voltages, with grounded electrodes in gray and darker colors for larger voltages.
Bottom left: strengths of the harmonics at the bore wall, relative to the dipole.
Bottom right: how much the field along the $x$ axis deviates from its value at the center.
:::

(combined-multipoles)=
## Combined Multipoles

The eight-electrode deflector follows a general recipe, in which a multipole of order $n$ is made from $2m$ identical electrodes by giving electrode $k$ the voltage that the pure multipole has at its center, $U_k = \cos n(\varphi_k - \theta)$.
Because the electrodes sample $\cos n\varphi$ at $2m$ points around the circle, the harmonics they make are $n$ and its aliases, $2mj \pm n$ for $j = 1, 2, \ldots$.

Eight electrodes driven as a dipole make $n = 1, 7, 9, 15, \ldots$, and as a quadrupole $n = 2, 6, 10, \ldots$.
The angle $\theta$ turns the multipole without moving the electrodes, and since the voltages add, one set of electrodes can make a dipole and a quadrupole at the same time, to align a beam and correct its astigmatism.
Twelve electrodes can do the same with a hexapole added.

(multipole-widget)=
## Interactive Multipole Fields

The widget below brings together everything on this page, and it is worth spending some time with.
It drives a set of electrodes in this way and shows, as you change them, the equipotentials, the harmonics, and a round beam after a short multipole.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/multipole-fields.html",
  cells: ["multipoleFields", "readoutView"],
}
:::

:::{tip} Things to try
1. Make a dipole with two electrodes, then with six and with eight. Which harmonic comes first, and how strong is it at the edge of a beam that fills half the bore?
2. Make a hexapole with four electrodes. What do you get, and why?
3. Make a quadrupole with four electrodes and widen the beam to 0.9 of the bore. Where does the distortion of the beam come from? Compare with twelve electrodes.
4. Turn a quadrupole on four electrodes by 45°, then on eight. Why do stigmators have eight poles?
5. On eight electrodes, add a quadrupole to a dipole. Which harmonics does each of them bring?
:::

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w09-multipoles.ipynb).
:::
