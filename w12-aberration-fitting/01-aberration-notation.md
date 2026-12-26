---
title: The Aberration Function and Its Notations
short_title: Aberration Notation
label: w12-aberration-notation
numbering:
  enumerator: W12.%s
---

In [W11](#fitting-field-aberrations) we fitted the five third-order aberrations that a round lens allows.
A misaligned lens, a multipole corrector, or a deflector breaks the round symmetry, and many more terms appear.
This page introduces the aberration function and a four-index notation that covers every term, and the [next page](#w12-fitting-in-practice) treats the fit itself.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Derive the ray deviation of a term from the aberration function.
2. Determine the order, the symmetry, and the field dependence of an aberration from its four indices.
3. Identify the terms that a round lens allows.
4. Convert aberration coefficients between the four-index and the polar notation.
:::

(aberration-function)=
## One Function for All Aberrations

In [W11](#five-aberrations), the two coma terms were tied together, since the second carried the conjugate of the first coefficient in @eq_seidel_deviation.
The reason is that all the ray deviations of a lens derive from one scalar function of the slope $\omega$ and the object point $w$ of a ray, the **aberration function** $\chi(\omega, w)$:

:::{math}
:label: eq_aberration_function
\Delta w = 2\,\frac{\partial\chi}{\partial\bar\omega} = \frac{\partial\chi}{\partial x'} + i\,\frac{\partial\chi}{\partial y'} .
:::

The deviation at the image is the gradient of $\chi$ with respect to the slope, like a force that is the gradient of a potential.
In wave optics, $\chi$ is the phase error of the wave, which [W13](#lens-phase) builds on.
Here it is enough that rays are the normals of the wavefronts, so the field of deviations must be a gradient.
A free polynomial in $\omega$, $\bar\omega$, $w$, and $\bar w$ would have more coefficients than a gradient can, and fitting $\chi$ instead builds in the ties between them.

(four-index-notation)=
## The Four-Index Notation

The simplest way to write every possible term of $\chi$ is as a monomial with a complex coefficient,

:::{math}
:label: eq_four_index_term
\chi = \sum \mathrm{Re}\left[\,c_{jklm}\;\omega^j\,\bar\omega^k\,w^l\,\bar w^m\right],
:::

and by @eq_aberration_function each term deflects a ray by

:::{math}
:label: eq_four_index_deviation
\Delta w_{jklm} = c_{jklm}\,\frac{\partial f}{\partial\bar\omega} + \bar c_{jklm}\,\overline{\left(\frac{\partial f}{\partial\omega}\right)},
\qquad f = \omega^j\,\bar\omega^k\,w^l\,\bar w^m .
:::

The ray-tracing code GPT names its aberrations by these four indices, and em-ray-tracer's `AberrationBasis.full` calls the same terms `o{j}{k}w{l}{m}`.

(reading-a-term)=
### Reading a Term

The four indices of a term give its order and its symmetry in the aperture and across the field.

- **Order.** The deviation has order $n = j + k + l + m - 1$ in the slope and the object point together.
- **Symmetry in the aperture.** The pattern of a cone of rays repeats $|j - k|$ times around it: once for coma, twice for astigmatism, three times for three-fold astigmatism.
- **Growth across the field.** The term grows as the distance of the object point from the axis to the power $l + m$. Terms with $l = m = 0$, the axial aberrations, are the same for every object point.
- **Turning across the field.** As the object point goes once around the axis, the pattern turns $l - m$ times.
- **Round lenses.** Turning both $\omega$ and $w$ by an angle $\phi$ multiplies $f$ by $e^{i[(j-k)+(l-m)]\phi}$. A round lens can only have terms that are unchanged by this, so $(j - k) + (l - m) = 0$.
- **Real terms.** When $j = k$ and $l = m$, the monomial is real, and only the real part of $c$ counts. Spherical aberration, defocus, and field curvature have no anisotropic part for this reason.

A term and its partner with the indices swapped in pairs, $k\,j\,m\,l$, describe the same aberration with the conjugate coefficient, so a basis keeps only one of each pair, and @fig_w12_terms shows ten of them.

:::{figure} #fig-w12-terms
:label: fig_w12_terms
The patterns of ten terms of the aberration function, labeled by their indices $j\,k\,l\,m$, for a real coefficient.
Each object point of a 5×5 grid sends two cones of rays (blue, orange), drawn as small circles around the point, which the term deforms.
The top row has the axial aberrations, the same everywhere, and the bottom row has the [off-axial ones](#five-aberrations) and one term that a round lens does not allow.
:::

(notation-crosswalk)=
## One Aberration, Several Names

We now have three notations in use: the names of [W11](#notation-off-axial), the four indices, and the polar $C_{nm}$ of [W05](#cs-check) (and of wave-optics codes such as abTEM).
They differ by constant factors, because each puts a different number in front of the monomial.
For the axial terms, with $n = j + k - 1$ and $m = |k - j|$,

:::{math}
:label: eq_cnm_from_four_index
C_{nm}\, e^{i m \phi_{nm}} = (n + 1)\, c_{jk00} ,
:::

and @tbl_w12_crosswalk lists the terms we use most.
We checked every factor in the notebook by fitting the same rays in both notations, and they agree to all printed digits.

:::{table} The aberrations we meet most, in three notations. The last column converts the four-index coefficient.
:label: tbl_w12_crosswalk

| Aberration | $j\,k\,l\,m$ | em-ray-tracer, `full` | em-ray-tracer, named | Conversion |
|---|---|---|---|---|
| defocus | 1 1 0 0 | `o11w00` | `C10` | $C_{10} = 2c_{1100}$ |
| two-fold astigmatism | 0 2 0 0 | `o02w00` | `C12` | $C_{12}e^{2i\phi_{12}} = 2c_{0200}$ |
| axial coma | 1 2 0 0 | `o12w00` | `C21` | $C_{21}e^{i\phi_{21}} = 3c_{1200}$ |
| three-fold astigmatism | 0 3 0 0 | `o03w00` | `C23` | $C_{23}e^{3i\phi_{23}} = 3c_{0300}$ |
| spherical aberration | 2 2 0 0 | `o22w00` | `C30` | $C_{30} = 4c_{2200}$ |
| coma | 1 2 1 0 | `o12w10` | `coma` | $c_\mathrm{coma} = c_{1210}$ |
| field astigmatism | 0 2 2 0 | `o02w20` | `field_astigmatism` | $c_\mathrm{ast} = 2c_{0220}$ |
| field curvature | 1 1 1 1 | `o11w11` | `field_curvature` | $c_\mathrm{curv} = 2c_{1111}$ |
| distortion | 0 1 2 1 | `o01w21` | `distortion` | $c_\mathrm{dist} = c_{0121}$ |
:::

The [notation appendix](#notation) collects these with the other conventions of the course.

> Every aberration is a term of one function, $\chi$, and four indices say what it does: its order, how it repeats around the aperture, how it grows and turns across the field, and whether a round lens may have it.

(aberration-terms-widget)=
## Try It

The widget draws the pattern of any one term.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/aberration-terms.html",
  cells: ["aberrationTerms", "readoutView"],
}
:::

:::{tip} Things to try
1. Start from coma, $1\,2\,1\,0$, and set $l$ to 0. What is left, and how does it differ across the field?
2. Set $j\,k = 0\,2$ and try $l\,m = 2\,0$, $1\,1$, and $0\,2$. Which of them does a round lens allow, and which way do the line foci point in each?
3. Find every third-order term that a round lens allows, and compare the list with [W11](#five-aberrations).
4. Choose a real monomial, such as $1\,1\,1\,1$, and switch the coefficient to imaginary. Why does nothing happen?
5. Compare $0\,2\,0\,0$ with $2\,0\,0\,0$. Why does em-ray-tracer keep only one of them?
:::

:::{tip} Notebook
The figures on this page and the next are made in [](../notebooks/w12-fitting.ipynb).
:::
