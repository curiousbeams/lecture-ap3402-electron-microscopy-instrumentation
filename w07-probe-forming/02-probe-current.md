---
title: Current in a Focused Probe
short_title: Probe Current
label: w07-probe-current
numbering:
  enumerator: W07.%s
  equation:
    start: 6
  figure:
    start: 3
---

The signal in an SEM image, the dose in a lithography exposure, and the counts in a STEM detector all scale with the probe current.
On the [previous page](#w07-probe-size) we fixed the current and found the best angle, and here we ask how the smallest probe grows with the current, and how the source, the voltage, and the lenses change that relation.

:::{admonition} Learning objectives
:class: tip

By the end of this page, you should be able to:

1. Calculate the size of the smallest probe of a column against its current, the $I$–$d$ curve.
2. Identify the contributions that limit the probe at small and at large currents.
3. Calculate the characteristic current $I_\Lambda$ of a source from its reduced brightness.
4. Assess when the aberrations of the gun lens increase the size of the probe.
:::

(id-curves)=
## Current Against Probe Size

For every current, we optimize the angle and record the smallest probe, and the result, the $I$–$d$ curve, summarizes what a column can do.
@fig_w07_id_curves shows it for a Schottky source in an SEM at 30 kV and at 1 kV, and for a cold field emitter at 1 kV, all with an objective of $C_s = C_c$ = 5 mm.

:::{figure} #fig-w07-id-curves
:label: fig_w07_id_curves
Probe current against the smallest probe size, at the best half-angle for every current, for a Schottky source ($B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, $\Delta U$ = 0.5 eV) at 30 kV and 1 kV, and for a cold field emitter ($B_r = 10^9~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, $\Delta U$ = 0.3 eV) at 1 kV. The objective has $C_s = C_c$ = 5 mm.
:::

Each curve has two parts.

- **At small currents**, the curve is vertical, because the probe cannot be made smaller than a limit set by diffraction and the aberrations alone, 0.65 nm at 30 kV and 7.9 nm at 1 kV. The source image is negligible there, so this limit does not depend on the brightness. In the assignment you will show that it depends on $\lambda$ and $C_s$ if spherical aberration dominates, and on $\lambda$, $C_c$, and $\Delta U/U$ if chromatic aberration does.
- **At large currents**, the source image dominates, and the current grows roughly as the square of the probe size, with the brightness setting how much.

At 1 kV the wavelength is longer and $\Delta U/U$ is thirty times larger than at 30 kV, so the smallest probe is twelve times larger, and limited by chromatic aberration.
The cold field emitter gives a smaller probe at 1 kV, 6.1 nm, because of its smaller energy spread, while its higher brightness matters only at larger currents.

(current-i-lambda)=
## A Characteristic Current

A reference point between the two parts of the curve is the current at which the source image is as large as the diffraction disc, $d_I = d_A$.
Setting @eq_source_image equal to @eq_diffraction_fw50, with $\lambda = h/\sqrt{2me\hat\Phi}$, the angle and the voltage drop out, and

:::{math}
:label: eq_i_lambda
I_\Lambda = K_\Lambda B_r,
\qquad
K_\Lambda = \left(\frac{0.54\,\pi}{2}\right)^2 \frac{h^2}{2me} = 1.08\times 10^{-18}\ \mathrm{m^2\,sr\,V}.
:::

For a Schottky source with $B_r = 10^8~\mathrm{A\,m^{-2}\,sr^{-1}\,V^{-1}}$, $I_\Lambda$ = 108 pA, at any beam energy and for any lens.
The energy and the lens only set the size of the probe that carries this current, here 0.96 nm at 30 kV and 10.4 nm at 1 kV, the dots in @fig_w07_id_curves.

$I_\Lambda$ is close to the [coherent current](#coherent-current), @eq_coherent_current, which is $3.8\times 10^{-19} B_r$.
It is 2.8 times larger, because a probe whose source image is as large as its diffraction disc is nearly, but not fully, coherent.
A STEM that needs a coherent probe, for example for [ptychography](wiki:Ptychography), is limited to a current of this order however good its lenses are.

> The current in a probe near its smallest size is set by the brightness of the source alone, while the lenses and the beam energy set how small that probe is.

(gun-lens)=
## The Gun Lens

So far only the objective's aberrations entered, since the other lenses form their blur where the beam is still large, and it is demagnified onto the target with the source.
The first lens after the source, the gun lens, can be an exception.
It works at the extraction voltage $V_g$, often a few kilovolts, where its aberrations are large.

Refer the gun lens's coefficients to the source side, as $C_{s,g}$ and $C_{c,g}$.
Its blur at the source is $0.18\, C_{s,g}\alpha_s^3$, with $\alpha_s$ the half-angle at the source, and it reaches the target magnified by the same $M = d_I/d_v$ as the source.
The Helmholtz–Lagrange relation, @eq_helmholtz_lagrange, with the change in voltage between source and target, fixes $\alpha_s = M\alpha\sqrt{\hat\Phi/\hat\Phi_g}$, and so the gun lens adds

:::{math}
:label: eq_gun_lens
d_{S,g} = 0.18\, C_{s,g}\, M^4 \left(\frac{\hat\Phi}{\hat\Phi_g}\right)^{3/2} \alpha^3,
\qquad
d_{C,g} = 0.6\, C_{c,g}\, M^2 \left(\frac{\hat\Phi}{\hat\Phi_g}\right)^{1/2} \frac{\Delta U}{eV_g}\, \alpha
:::

to the objective's contributions, before they enter @eq_barth_kruit.
With the usual strong demagnification, $M^4$ makes the contribution of the gun lens negligible.
A source with a small virtual source size, such as a cold field emitter with $d_v$ of 2 nm, needs much less demagnification for the same probe, and then the gun lens matters.

@fig_w07_gun_lens shows this for a 5 kV SEM.
Without gun-lens aberrations, the cold field emitter gives a smaller probe than the Schottky source at every current.
With a gun lens of $C_{s,g} = C_{c,g}$ = 20 mm, typical of a gun lens designed for a Schottky source, most of this advantage is lost above a few nanoamperes, and a better gun lens, here 2 mm, restores it.

:::{figure} #fig-w07-gun-lens
:label: fig_w07_gun_lens
Probe current against probe size for a 5 kV SEM with an objective of $C_s = C_c$ = 2 mm, for a Schottky source ($d_v$ = 25 nm, $\Delta U$ = 0.9 eV) and a cold field emitter ($d_v$ = 2 nm, $\Delta U$ = 0.3 eV), with and without gun-lens aberrations.
:::

(probe-left-out)=
## Limitations of the Model

@eq_barth_kruit assumes a perfectly focused, stigmated, and aligned probe on the axis.
Several effects make real probes larger:

- **Coulomb interactions** between the electrons in the beam, which grow with the current and are the subject of [](#w08-coulomb-interactions);
- **astigmatism** and other parasitic aberrations of imperfect lenses, which stigmators correct ([W10](#astigmatism-stigmators));
- **off-axis aberrations**, which grow toward the edge of the scanned field ([W11](#w11-off-axial-aberrations));
- **higher-order aberrations**, which dominate once spherical or chromatic aberration is corrected ([W10](#w10-aberration-correctors) and [W13](#w13-wave-aberrations)).
