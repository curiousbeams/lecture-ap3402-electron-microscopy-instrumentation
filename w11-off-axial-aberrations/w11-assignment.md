---
title: W11 Assignment
label: w11-assignment
numbering:
  enumerator: W11.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w11-assignment-starter.ipynb).
It provides the Glaser lens of @table_glaser_aberrations, an electrostatic Schiske lens, the bundle of rays for an off-axial fit, the fit itself, and the deviations of the five third-order aberrations.

:::

## Derivations

::::{exercise} The five patterns
:label: ex_w11_patterns

1. List every product of three factors from $\omega$, $\bar\omega$, $w$, and $\bar w$ that turns by the angle $\phi$ when both $\omega$ and $w$ turn by $\phi$. Show that these are the six terms of @eq_seidel_deviation, and that no term of second order passes the same test. What does this say about the second-order aberrations of a round lens?
2. Show that coma maps the cone of rays with $|\omega| = \rho$ from the object point $w$ onto a circle of radius $|c_\mathrm{coma}|\rho^2|w|$, centered $2c_\mathrm{coma}\rho^2 w$ from the Gaussian image point. Show that the circles of all cones fill a comet with an opening angle of 60°.
3. Add a defocus term $\Delta\,\omega$ to field curvature and astigmatism, with real coefficients and an object point on the $x$ axis. Find the two values of $\Delta$ at which the spot becomes a line, and the direction of each line. Where between them is the spot a round disc? The two surfaces on which the lines lie, for all object points, are the sagittal and tangential image surfaces.
4. Sketch the image of a square grid for a positive and a negative real $c_\mathrm{dist}$, and for an imaginary one. Which sign gives pincushion distortion?
::::

::::{exercise} Moving the aperture
:label: ex_w11_stop_shift

An aperture selects, from each object point $w$, a bundle of rays centered on a chief ray with slope $\omega_c = -w/d$, aimed at the point a distance $d$ from the object on the axis.
The rays in the bundle have slopes $\omega = \omega_c + \omega_a$.

1. Take a lens with spherical aberration $C_{30}$ only. Expand its deviation in powers of $\omega_a$, and find the coefficients of coma, astigmatism, field curvature, and distortion for the bundles of the aperture.
2. Now take the Glaser lens of @table_glaser_aberrations. Where must the aperture be for the bundles to have no isotropic coma? Where is that point relative to the lens? Can the anisotropic coma be removed in the same way?
3. Find all five coefficients of the Glaser lens for bundles centered on rays through that point. Which aberrations are left? Why does a thin lens with its aperture in the lens have no distortion? Check your answer by tracing cones of 1 mrad from object points 100 and 200 µm from the axis, centered on the chief ray (the starter's `cone` takes its slope), and compare their RMS spots with those of cones centered on the direction of the axis.
::::

## Coding

::::{exercise} Fitting the Glaser lens
:label: ex_w11_fit

1. Reproduce @table_glaser_aberrations with the starter notebook. Refit with fields of 25, 100, and 200 µm and aperture angles of 0.5, 2, and 4 mrad, scaled together. How do the coefficients change, and what does that tell you about the aberrations of fifth order?
2. Trace cones of 1 mrad from object points 0, 50, and 100 µm from the axis to planes up to 160 µm in front of the Gaussian image, and find the plane where the RMS radius of each spot is smallest. Using that a ray with object-side slope $\omega$ leaves the image with slope $\omega/M$, predict how far the best focus of an off-axis point moves, and compare with the traced shifts. How much smaller is the spot of the 100 µm point at its best focus than at the Gaussian image?
3. Use @eq_pattern_sizes to find the radius of the field within which every off-axial aberration stays below the axial spherical aberration, for aperture angles of 0.5, 1, and 2 mrad. Which aberration sets the radius? How much larger would the field get with dynamic focus and dynamic stigmation, and what would you need to gain more?
::::

::::{exercise} Anisotropic and chromatic aberrations
:label: ex_w11_anisotropic

1. Reverse the field of the Glaser lens and refit. Which coefficients change, and how? Explain the change with the direction of the image rotation.
2. Fit the Schiske lens of the starter notebook, and show that its anisotropic aberrations vanish.
3. Trace the chief ray of the object point 100 µm from the axis through the Glaser lens at 10 kV, and again at 10 kV plus 1 V. How far does its image move, radially and tangentially? Compare the change in the image rotation with $d\theta/d\delta \approx -\theta/2$, and explain the small difference.
4. For an energy spread of 0.5 eV, compare the chromatic smear of that image point with its geometric spot at 1 mrad. Which matters more for this lens?
::::
