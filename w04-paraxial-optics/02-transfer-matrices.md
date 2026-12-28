---
title: Transfer Matrices & Ray Diagrams
short_title: Ray Diagrams
label: w04-transfer-matrices
numbering:
  enumerator: W04.%s
  equation:
    start: 13
  figure:
    start: 4
---

Because the paraxial ray equation is linear, every element of a column maps the position and slope of a ray linearly onto new ones, so each element is a matrix, and a whole column is a product of matrices.
Ray diagrams built this way show where the beam converges, where crossovers and images form, and how apertures limit the angles and the current.
On this page, we use them to model a scanning electron microscope with two condenser lenses, an objective lens, and two apertures.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the transfer matrix of a column of drifts and thin lenses.
2. Determine the image planes and magnifications of a column from its transfer matrix.
3. Construct a ray diagram of an electron column with apertures in `em-ray-tracer`.
4. Explain the reciprocity between TEM and STEM imaging.
:::

(transfer-matrix)=
## The Transfer Matrix

We represent a ray at axial position $z$ by the vector $(r, r')^T$.
By @eq_ray_combination, the ray at any later plane is

:::{math}
:label: eq_transfer_matrix_rays
\begin{pmatrix} r \\ r' \end{pmatrix}_z
= \begin{pmatrix} g(z) & h(z) \\ g'(z) & h'(z) \end{pmatrix}
\begin{pmatrix} r \\ r' \end{pmatrix}_{z_o}
\equiv \begin{pmatrix} A & B \\ C & D \end{pmatrix}
\begin{pmatrix} r \\ r' \end{pmatrix}_{z_o}.
:::

The columns of the [transfer matrix](wiki:Ray_transfer_matrix_analysis) are the two fundamental rays.
By @eq_wronskian, its determinant is $AD - BC = \sqrt{\hat\varphi(z_o)/\hat\varphi(z)}$, which equals 1 whenever the beam has the same energy at both ends.

### Drifts and Thin Lenses

In field-free space a ray travels in a straight line, so a drift over a distance $d$ is

$$
M_\text{drift}(d) = \begin{pmatrix} 1 & d \\ 0 & 1 \end{pmatrix}.
$$

An ideal thin lens of focal length $f$ changes only the slope, by $-r/f$ ([%s](#eq_thin_lens_kick)):

$$
M_\text{lens}(f) = \begin{pmatrix} 1 & 0 \\ -1/f & 1 \end{pmatrix}.
$$

The matrix of a sequence of elements is the product of their matrices, with the first element on the right:

$$
M = M_N \cdots M_2\, M_1.
$$

For an imaging system, the ray height at the image must not depend on the slope at the object, so $B = 0$, and then $A$ is the magnification.
You will use this in the assignment to derive the lens equation @eq_lens_equation.

### Apertures

Apertures play a different role from lenses and drifts, because instead of transforming rays they select which rays continue:

- if $|r(z_\text{ap})| \le R$, the ray passes unchanged;
- if $|r(z_\text{ap})| > R$, the ray is stopped.

In a ray diagram, apertures clip the bundle, and they set the beam current and the angles that reach the specimen rather than any focusing.

`em-ray-tracer` does not delete the rays that an aperture stops, but clears a flag, `alive`, that travels with the rays, so that every array keeps one row per ray from the source to the specimen.
Each ray also carries a `weight`, its share of the beam current, and the transmitted current is the sum of the weights of the rays that are still alive.

With a hard edge, as above, that sum jumps each time the edge passes a ray, so the current is a staircase in the radius $R$, whose derivative is zero between the steps.
Gradient-based optimization ([](#ert-optimization)) cannot find a radius from a staircase, so `em-ray-tracer` also has soft apertures.
With `edge_width` $w > 0$, a ray in the band $R \pm w/2$ keeps a fraction of its weight that falls smoothly from 1 at the inner edge of the band to 0 at the outer edge, which makes the current a smooth function of $R$.
A soft edge blurs the aperture over $w$, so it is used only while the radius is optimized, and a hard edge once it is fixed ([](#ert-apertures)).

### Beyond Two Dimensions

A magnetic lens rotates the image, which mixes $x$ and $y$, so a full description needs a $4\times 4$ matrix acting on $(x, x', y, y')$.
In fact, `em-ray-tracer` uses $6\times 6$ matrices acting on $(x, x', y, y', \delta, 1)$, where $\delta$ is the relative energy deviation of the ray.
The constant 1 in the last entry makes a deflector a matrix too, because a deflection by $\alpha_x$ adds $\alpha_x$ to $x'$ whatever the ray, which is an entry in the last column.
For a round system without deflectors, the top-left $2\times 2$ block is the matrix of @eq_transfer_matrix_rays.

## A Scanning Electron Microscope

@table_sem_column defines each element of a simple two-condenser SEM column by its axial position and its focal length or aperture radius.

:::{table}
:label: table_sem_column
:align: center

| type | name | axial position | aperture radius | focal length |
|:--:|:--:|:--:|:--:|:--:|
| lens | first condenser (C1) | 0.2 | | 0.05 |
| aperture | spray aperture | 0.5 | 0.05 | |
| lens | second condenser (C2) | 0.7 | | 0.15 |
| aperture | objective aperture | 1.2 | 0.05 | |
| lens | objective | 1.3 | | 0.13 |
| plane | specimen | 1.5 | | |

The elements of the SEM column, with positions, aperture radii, and focal lengths in meters.
:::

In `em-ray-tracer`, the drifts between the elements follow from their positions and are not elements themselves:

```{code} python
from em_ray_tracer import Aperture, OpticalSystem, Plane, Rays, RayTracer, ThinLens

system = OpticalSystem.from_components(
    ThinLens.from_focal_length(0.05, z=0.2, name="C1"),     # positions and focal lengths in m
    Aperture(radius=0.05, z=0.5, name="spray aperture"),
    ThinLens.from_focal_length(0.15, z=0.7, name="C2"),
    Aperture(radius=0.05, z=1.2, name="objective aperture"),
    ThinLens.from_focal_length(0.13, z=1.3, name="objective"),
    Plane(z=1.5, name="specimen"),
)
rays = Rays.from_fan(semiangle=0.15, num_rays=41)  # a fan in the x-z plane, from the source

tracer = RayTracer.from_models(system, rays, z_end=1.5)  # thin elements: transfer matrices
trace = tracer.trace(record=True)
trace.transmission("specimen")          # the fraction of the current that reaches the specimen
system.transfer_map(0.0, 1.5).matrix    # the 6 x 6 system matrix
```

:::{figure} #fig-w04-sem-column
:label: fig_w04_sem_column
The column of @table_sem_column traced with `em-ray-tracer`, with $z$ running down the page as in a microscope.
C1 forms a crossover just below it, C2 images it above the objective aperture, and the objective focuses the beam onto the specimen.
The apertures stop the outer rays, and 22% of the fan reaches the specimen.
:::

For this column, the system matrix from the source to the specimen has $B \approx 0$ and $A = -0.077$, so the specimen plane is an image of the source, demagnified 13 times.
That demagnification matters for the [probe size](#probe-contributions), because the probe can be no smaller than the demagnified image of the source.

(column-widget)=
## Interactive Electron Columns

The widget below draws an SEM or an S/TEM ray diagram from one table of components, like the one above.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/electron-column.html",
  cells: ["electronColumn", "readoutView"],
}
:::

The S/TEM ray diagrams of the widget are adapted from the [TEM Ray Diagrams](https://www.epfl.ch/labs/lsme/tem-ray-diagrams/) of EPFL, © 2025 Duncan T.L. Alexander, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Things to try:

1. **Weaken C1** in the SEM. Its crossover moves down, the spray aperture stops fewer rays, and more current reaches the specimen. What happens to the size of the source image on the specimen?
2. **Strengthen C2** until the crossover moves above the objective aperture, and watch the convergence angle at the specimen.
3. **Switch to the S/TEM column** and step through the preset modes. Between imaging and diffraction, which lens changes, and which plane ends up on the detector?
4. **Raise the scattering angle** in the S/TEM column, and find the back focal plane, where the direct and scattered beams separate.

(reciprocity)=
### Reciprocity

By the principle of [reciprocity](wiki:Helmholtz_reciprocity), an electron that travels from a source to a detector would follow the same path backward if the two were swapped.
Reversing every ray of a TEM column, and swapping its source for its detector, therefore gives a STEM column:

- a point of the TEM camera becomes the point source of the STEM;
- the objective aperture of the TEM becomes the aperture that sets the convergence angle of the STEM probe;
- each direction of the parallel TEM illumination becomes a point in the bright-field disk of the STEM detector plane.

A TEM image taken with parallel illumination along the axis therefore corresponds to a bright-field STEM image recorded with a small detector on the axis.
Tilting the TEM illumination corresponds to moving that small detector off the axis, within the bright-field disk.

In the widget below, the STEM column on the right is computed from the TEM column on the left by exchanging its ends.
The thick ray is one ray followed through both columns.
In the TEM, it crosses the center of the specimen at the illumination angle.
In the STEM, it is traced from the source with the slope at which the TEM ray reaches the camera, reversed.

:::{anywidget} https://curiousbeams.github.io/em-widgets/observable-notebook.mjs
{
  notebook: "https://curiousbeams.github.io/em-widgets/notebooks/reciprocity.html",
  cells: ["reciprocity", "readoutView"],
}
:::

Things to try:

1. **Read the STEM column upward** with the toggle, so that the two columns line up plane for plane. How closely does the thick ray of the STEM retrace the thick ray of the TEM, and in which direction does each one travel?
2. **Change the beam direction.** Where does the thick ray reach the STEM detector plane, and how does that point move as the TEM illumination tilts further?
3. **Use the preset modes** of the electron-column widget above to switch between TEM imaging and diffraction, and predict which STEM detector plane each one corresponds to.

:::{tip} Notebook
The figure on this page is made in [](../notebooks/w04-ray-diagrams.ipynb).
:::
