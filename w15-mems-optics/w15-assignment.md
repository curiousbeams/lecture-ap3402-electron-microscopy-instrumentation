---
title: W15 Assignment
label: w15-assignment
numbering:
  enumerator: W15.%s
---

:::{attention}
The groups of two or three are randomly assigned on Brightspace.
Complete all four exercises and hand in one PDF report per group with your answers, derivations, and figures, and attach the code that produces the figures.

For each coding exercise, explain in the report what your code computes, which numerical parameters you chose and how you checked them, and what limits the accuracy of your result.
Start from the [starter notebook](../notebooks/w15-assignment-starter.ipynb).
It provides the MEMS einzel lens of the lecture at any size, its focal properties from em-ray-tracer, the [probe model](#barth-kruit), and the lens with one or more electrodes moved sideways.

:::

## Derivations

::::{exercise} Scaling laws
:label: ex_w15_scaling

1. Show that if $r(z)$ solves the electrostatic paraxial ray equation [](#eq_paraxial_electrostatic) for the potential $\varphi(z)$, then $s\,r(z/s)$ solves it for $\varphi(z/s)$, and that multiplying $\varphi$ by a constant changes nothing. How do the focal length, $C_s$, $C_c$, the magnification, and the largest field change in each case?
2. With relativity, the equation contains $\hat\varphi = \varphi(1 + \varepsilon\varphi)$, $\varepsilon = e/2mc^2$, in place of $\varphi$. Which of the two symmetries survives? Estimate how far the focus of the 200 µm lens moves at 1 kV when both of its voltages rise by the same fraction, the beam voltage by 1 V, and compare with the 1.6 nm of [](#voltage-tolerances).
3. For a magnetic lens, show from [](#eq_paraxial_magnetic) that the field must scale as $1/s$ at a fixed beam voltage, and that $NI$ does not change. How does the power dissipated in the coil scale, if its cross-section shrinks as $s^2$ and the length of its turns as $s$?
4. With the field between the electrodes limited to $E_\mathrm{max}$, find how each of the four [contributions](#probe-contributions) scales with $R$ at a fixed half-angle, above and below $R_c$ of [](#eq_breakdown_radius). Use them to explain the two slopes of the solid curve in @fig_w15_microcolumn.
::::

## Coding

::::{exercise} A microcolumn
:label: ex_w15_microcolumn

1. With `lens_properties`, compute the focal length, working distance, $C_s$, and $C_c$ of the accelerating lens at $R$ = 200 µm and at 50 µm, and check that they are proportional to $R$.
2. Find the voltage of the middle electrode in the decelerating mode that gives the same working distance, with `brentq` on `focal_plane`, and its $C_s$ and $C_c$. Compute the best probe against $R$, with the field limit, for both modes. Which mode gives the smaller probe, and at which bore? Why does the field limit even out the difference between the modes that we found in [W06](#einzel-modes)?
3. Repeat for a cold field emitter ($B_r = 10^9$ A m$^{-2}$ sr$^{-1}$ V$^{-1}$, $\Delta U$ = 0.3 eV, as in [W07](#id-curves)), and separately for a field limit of $3 \times 10^7$ V/m. Which of the two changes moves the best bore, and which only changes the probe size?
::::

::::{exercise} Moving electrodes
:label: ex_w15_shifts

1. With `moved_lens` and `fit_cone`, reproduce the table of [](#moving-one-electrode) for shifts of 1 µm and 5 µm. Is the response linear? Which other aberration appears, and how does it grow with the shift?
2. Compare the sum of the three electrodes with em-ray-tracer's own shift of the whole lens, `round_lens(bem, R, v_middle, shift=(dx, 0.0))`.
3. Move the entrance and exit electrodes by +1 µm and the middle one by −1 µm. What happens to the coma and to the image position? If you could test a stack for only one pattern of misalignment, which would you choose, and why?
4. Repeat one of the shifts at $R$ = 50 µm, with the shift scaled by the same factor, and confirm that the coefficients per unit shift do not change.
::::

::::{exercise} Tolerance budgets
:label: ex_w15_budget

1. For independent shifts of the three electrodes, in random directions in the plane and with the same root-mean-square size $\epsilon$, show that the root-mean-square coma blur is $\epsilon\sqrt{\sum_i S_i^2}$, and derive both tolerances of [](#eq_tolerance_budget).
2. Compute both shift tolerances at $R$ = 50 µm, 200 µm, and 2 mm, with the best half-angle and probe at each size and the field limit. Fit $T \propto R^p$ for the sizes above $R_c$ and explain $p$. What changes below $R_c$?
3. With `focal_plane`, compute how far the focus of the 200 µm lens moves per volt on the middle electrode and per volt of beam voltage, the two voltage tolerances, and how far it moves when both voltages change by the same fraction.
4. Suppose the column can tilt the beam onto the [coma-free axis](#coma-free-alignment). What would then limit the shift tolerance? Compare your tolerances with the 53 µm and 73 µm of Adriaans et al., and explain what their design does differently.
::::
