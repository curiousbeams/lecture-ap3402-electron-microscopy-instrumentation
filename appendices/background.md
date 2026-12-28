---
title: "Appendix A: Imaging Basics"
short_title: "A: Imaging Basics"
label: appendix-background
numbering:
  enumerator: A.%s
---

(background)=
## About This Appendix

This course assumes some familiarity with how microscopes form images, with the basics of electricity and magnetism, and with how electrons interact with a specimen.
The interactive textbook *Basic Principles of Biological Electron Microscopy* by Jacob Hoogenboom and Arjen Jakobi {cite:p}`10.59490/mt.270` covers all of this, with videos and live simulations.
This appendix summarizes the parts of it that are about imaging in general and leaves out those that are specific to biology and cryo-EM, such as sample preparation and three-dimensional reconstruction.
Each section ends with links to the corresponding sections of the book, where you will find the full explanations.

The summary is written in our own words and in the notation of this course, and where the book uses different symbols or sign conventions, we point this out.
The book is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), except for some figures that it reproduces with permission. This appendix uses none of its figures.

(background-lenses)=
## Lenses and Magnification

A thin lens with focal length $f$ forms an image of an object at a distance $v$ in front of it at a distance $b$ behind it, with

$$
\frac{1}{v} + \frac{1}{b} = \frac{1}{f}.
$$

The lateral magnification is the ratio of image height to object height, and the angular magnification is the ratio of the angles of a ray at the image and at the object.
For a thin lens with the same medium on both sides, they are each other's inverse, so an image that is demagnified ten times is formed by rays whose angles are ten times larger.
This is a special case of the Helmholtz–Lagrange relation ([%s](#eq_helmholtz_lagrange)), which also holds for thick lenses and for lenses that change the electron energy.

:::{note} Notation
The book writes $u$ and $v$ for the object and image distances and takes the magnification $M_T = v/u$ as positive.
The course, like the course reader, writes $v$ and $b$, and its magnification $M = -b/v$ is negative for a real, inverted image.
:::

Read more in the book: [Lensmaker's formula, thin lens approximation](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/2_essential-background.html#lensmakers-formula-thin-lens-approximation).

(background-aberrations)=
## Lens Aberrations

A perfect lens deflects each ray in proportion to its distance from the axis, so that all rays from a point meet again in one image point.
Real electron lenses deflect rays far from the axis too strongly, which is **spherical aberration**, and deflect slower electrons more strongly than faster ones, which is **chromatic aberration**.
For a parallel beam focused with semi-angle $\alpha$, they blur the focus to a disk of radius

$$
r_s = C_s\, \alpha^3, \qquad r_c = C_c\, \frac{\Delta E}{E}\, \alpha,
$$

where $C_s$ and $C_c$ are the spherical and chromatic aberration coefficients of the lens, both lengths, and $\Delta E/E$ is the relative energy spread of the beam.
The angles in electron microscopes are small, about 10 mrad, so we can always set $\sin\alpha \approx \alpha$.

The book also gives how the coefficients change when the lens works at a finite magnification $M_T$ instead of with a parallel beam, $C_s(M_T) = (1 + M_T)^4 C_s(\infty)$ and $C_c(M_T) = (1 + M_T)^2 C_c(\infty)$.
This is a different statement from the relation $C_{s,i} = M^4 C_{s,o}$ of [W05](#object-image-side), which compares the coefficients referred to the two sides of the same lens at the same setting.
We derive both coefficients from the field of the lens in [](#w05-spherical-aberration).

Read more in the book: [Aberrations](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/2_essential-background.html#aberrations).

(background-diffraction)=
## The Diffraction Limit

A lens collects only part of the wave that leaves an object point, so it cannot focus it to a point.
The image of an ideal point, the **point spread function** (PSF), is for a round aperture the Airy pattern.
Two points can be told apart if their PSFs overlap little enough, and Abbe's estimate of the smallest resolvable distance is

$$
d = \frac{\lambda}{2 n \sin\alpha},
$$

with $n\sin\alpha$ the numerical aperture.
The [Rayleigh criterion](wiki:Angular_resolution), in which the maximum of one Airy pattern falls on the first zero of the other, gives the slightly larger $0.61\lambda/(n\sin\alpha)$.
Which of the two applies in practice depends on how small a dip between two peaks can be detected in the presence of noise.
For visible light, $d$ is a few hundred nanometers.

Electrons have a de Broglie wavelength of a few picometers at the voltages used in microscopes ([%s](#eq_wavelength)), so diffraction alone would allow a resolution far below an atomic spacing.
In practice, electron microscopes are limited by lens aberrations long before they reach the diffraction limit, which is why correcting them took so much effort ([W01](#history)).

Read more in the book: [Diffraction and diffraction limit](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/2_essential-background.html#diffraction-and-diffraction-limit), [The diffraction limit](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/3_basics-of-electron-microscopy.html#the-diffraction-limit), and [Quantum mechanics and the wave character of electrons](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/3_basics-of-electron-microscopy.html#quantum-mechanics-and-the-wave-character-of-electrons).

(background-em)=
## Electricity and Magnetism

Two charges $q_1$ and $q_2$ a distance $r$ apart repel or attract each other with the Coulomb force $q_1 q_2 / 4\pi\varepsilon_0 r^2$.
The force on a charge $q$ divided by $q$ is the electric field $\mathbf{E}$, and the work done per unit charge in moving between two points is the difference in electric potential, measured in volts.
An electron that moves through a potential difference of 1 V gains a kinetic energy of 1 electronvolt (eV), $1.602 \times 10^{-19}$ J.
An electron microscope operated "at 200 kV" accelerates its electrons through 200 kV, so they arrive with 200 keV of kinetic energy.

A magnetic field acts only on moving charges, and the total force on a charge $q$ with velocity $\mathbf{v}$ is the Lorentz force

$$
\mathbf{F} = q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right).
$$

The magnetic part is perpendicular to the velocity, so it changes the direction of an electron but never its speed.
Both kinds of fields are used in electron microscopes: electric fields to extract and accelerate the electrons, and electric or magnetic fields to focus and deflect them ([W03](#w03-round-lenses)).

Read more in the book: [Electricity and magnetism](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/2_essential-background.html#electricity-and-magnetism).

(background-modes)=
## Wide-Field and Scanning Microscopes

Every microscope has a source, optics that bring the radiation to the specimen, the specimen itself, optics that bring the signal to a detector, and the detector.
There are two ways to form an image.

- In **wide-field** imaging, the whole field of view is illuminated at once and imaged onto a camera, as in a conventional light microscope or a TEM.
- In **scanning** imaging, a focused probe visits one point at a time and a detector records the signal from each point as one pixel, as in a confocal microscope, an SEM, or a STEM.

An SEM typically works at landing energies up to 30 keV and detects the electrons that leave the surface of a bulk specimen.
A TEM works at 80–300 keV and detects the electrons transmitted through a thin specimen.
Electrons scatter strongly from gas molecules, so the whole column is kept in vacuum, with the best vacuum, around $10^{-9}$ mbar, in the source.

Read more in the book: [Wide field versus scanning](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/3_basics-of-electron-microscopy.html#wide-field-versus-scanning), [Photons vs electrons](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/3_basics-of-electron-microscopy.html#photons-vs-electrons), and [SEM, TEM, and STEM imaging modes](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/4_scanning-electron-microscopy.html#sem-tem-and-stem-imaging-modes).

(background-sem)=
## The Scanning Electron Microscope

An SEM column consists of the source, one or two condenser lenses with apertures, and an objective lens that forms the probe and houses the scan deflectors.
The apertures set the current that reaches the specimen, which is many orders of magnitude smaller than the current the source emits, with typical probe currents of tens of picoamperes to a few nanoamperes.
They also separate the column into sections that can be pumped to different vacuum levels.

A few practical points recur throughout the course.

- **Dwell time and pixel size.** The beam sweeps continuously, and the time over which the detector integrates the signal for one pixel is the dwell time. The pixel size is not the resolution, and by the [Nyquist criterion](wiki:Nyquist–Shannon_sampling_theorem) the pixel should be at most half the smallest feature to be resolved, and pixels much smaller than half the probe add measurement time but no information.
- **Current and probe size.** More current shortens the dwell time, but it makes the probe larger, both through the source contribution ([W02](#brightness), [W07](#probe-contributions)) and through Coulomb interactions between the electrons, which spread the beam sideways and increase its energy spread ([W08](#w08-coulomb-interactions)).
- **Depth of field.** The small angles of an electron probe give a large depth of field, which is why SEM images of rough objects look sharp from front to back.
- **Astigmatism.** A lens whose field is not perfectly round focuses more strongly in one direction than in the perpendicular one. Through focus, the probe is first a line in one direction and then in the other. Stigmators, quadrupole fields that add an astigmatism of their own, correct it ([W10](#astigmatism-stigmators)).

Read more in the book: [Scanning electron microscopy](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/4_scanning-electron-microscopy.html).

(background-signals)=
## Electron–Specimen Interactions and Signals

A beam electron that enters a specimen can scatter **elastically**, changing direction without losing energy, mostly through the Coulomb attraction of a nucleus, or **inelastically**, losing energy to the electrons of the specimen.
Elastic scattering is stronger for heavier atoms and weaker at higher beam energy, and it falls off quickly with scattering angle.
The probability of scattering is expressed as a cross section $\sigma$ per atom, and in a material with $N$ atoms per unit volume, the average distance between scattering events is the mean free path $\Lambda = 1/N\sigma$.
In a thick specimen, an electron scatters many times, and its path can only be followed statistically, with Monte Carlo simulations.

These interactions produce the signals that microscopes detect:

- **Transmitted and elastically scattered electrons** leave a thin specimen at the bottom. Unlike inelastically scattered electrons, they keep their phase relation with the incident wave, so they can interfere and form phase-contrast images and diffraction patterns.
- **Backscattered electrons** (BSE) are beam electrons that leave through the top surface after scattering through more than 90°. Their yield increases with atomic number, which gives compositional contrast, and they come from a depth set by the interaction volume.
- **Secondary electrons** (SE) are specimen electrons knocked loose by inelastic scattering, with energies below 50 eV and mostly below a few eV. They escape only from the top few nanometers, which makes them sensitive to the topography of the surface. They are collected by an [Everhart–Thornley detector](wiki:Everhart–Thornley_detector), or pulled up through the objective lens to an in-lens detector.
- **Characteristic X-rays** are emitted when an inner-shell vacancy is filled. Their energies identify the elements in the specimen, which is the basis of energy-dispersive X-ray spectroscopy (EDX). Braking radiation (bremsstrahlung) adds a continuous background. **Auger electrons** and **cathodoluminescence** come from related relaxation processes.

Inelastic scattering also deposits energy in the specimen, which can break chemical bonds, heat the specimen, or at high energy displace atoms directly (beam damage).
If fewer electrons leave a poorly conducting specimen than arrive, it charges up and deflects the beam.

Read more in the book: [Signals in electron microscopy](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/5_signals-in-electron-microscopy.html).

(background-tem)=
## The Transmission Electron Microscope

The TEM column has three parts.

- **Illumination.** The first condenser lens sets how strongly the source is demagnified, and with it the beam current (the "spot size" setting). The second condenser and its aperture set the illuminated area and the convergence angle. A third condenser makes it possible to change the illuminated area while keeping the illumination parallel.
- **Objective lens.** The specimen sits inside the field of a strong magnetic lens with a focal length of a few millimeters. The field before the specimen acts as a last condenser, and the field after it forms the first image, magnified tens of times. Its spherical and chromatic aberration coefficients, comparable to its focal length, set the resolution of the instrument.
- **Projection.** Intermediate and projector lenses magnify the first image onto the detector, with total magnifications up to about $10^6$. An energy filter can remove inelastically scattered electrons before the detector.

Rays that leave the specimen in the same direction meet in one point of the **back focal plane** of the objective, whatever their position in the specimen.
This plane therefore holds the diffraction pattern, the Fourier transform of the wave leaving the specimen, while the image plane holds the image.
The intermediate lens selects which of the two is projected onto the detector (imaging or diffraction mode), as you can try in the [electron-column widget](#column-widget).
An objective aperture in the back focal plane removes electrons scattered beyond $\theta_\text{max}$ and so limits the resolution to about $\lambda/\theta_\text{max}$, while increasing the contrast.

Modern detectors record electrons directly in a silicon sensor.
Their **modulation transfer function** (MTF) describes how much contrast they transfer at each spatial frequency, and their **detective quantum efficiency** (DQE) how much of the signal-to-noise ratio of the incident electrons they keep.
The pixel size at the specimen is the physical pixel size divided by the magnification, and it should again be at most half the resolution we want to record.

Read more in the book: [The transmission electron microscope](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/10_transmission-electron-microscopy.html).

(background-fourier)=
## Fourier Essentials

A signal can be written as a sum of sinusoids, and the Fourier transform gives their amplitudes and phases,

$$
\hat f(\nu) = \int f(x)\, e^{-2\pi i \nu x}\, dx, \qquad f(x) = \int \hat f(\nu)\, e^{2\pi i \nu x}\, d\nu,
$$

with $\nu$ the spatial frequency, the inverse of a period.
Its magnitude is the amplitude spectrum, its argument the phase spectrum, and its squared magnitude the power spectrum.
Sharp features need high spatial frequencies, and smooth ones only low frequencies.
In two dimensions, the frequency becomes a vector $\mathbf{k}$, whose length is the inverse of the period of a stripe pattern and whose direction is perpendicular to the stripes.

Four properties are used throughout this course:

- **Shift.** Shifting a signal changes only the phases of its transform, not its amplitudes.
- **Scaling.** A narrow feature has a wide transform, and vice versa.
- **Convolution.** The image of an object is its convolution with the PSF, and the [convolution theorem](wiki:Convolution_theorem) turns this into a product: $\hat g = \hat f\, \hat h$. The transform of the PSF is the **transfer function**, which describes how strongly each spatial frequency reaches the image.
- **Sampling.** A signal sampled with pixel size $\Delta x$ can only represent frequencies up to the Nyquist frequency $1/(2\Delta x)$. Higher frequencies are not lost but reappear at lower ones (aliasing).

Read more in the book: [Essentials of Fourier analysis](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/11_fourier-transform.html).

(background-ctf)=
## Phase Contrast and the Contrast Transfer Function

A thin specimen of light atoms barely changes the amplitude of the electron wave, but it shifts its phase in proportion to the electrostatic potential projected along the beam,

$$
\phi(\mathbf{r}) = \sigma \int V(x, y, z)\, dz,
$$

where the interaction constant $\sigma$ depends only on the beam energy: $7.3~\mathrm{mrad\,V^{-1}\,nm^{-1}}$ at 200 keV.
For small phase shifts, the wave leaving the specimen is $\psi \approx 1 + i\phi$, the **weak phase object** approximation.
Its intensity is $|1 + i\phi|^2 \approx 1$, so a phase object is invisible in a perfectly focused, aberration-free image.

The phase becomes visible because the scattered waves travel at an angle to the unscattered wave.
A component of the specimen with spatial frequency $k$ scatters at an angle $\lambda k$, and over a distance $z$ it falls behind the unscattered wave by a phase $\pi\lambda z k^2$.
Defocus and aberrations of the objective lens do the same, so the image contrast of a weak phase object is its phase multiplied by a factor that depends on $k$, the **contrast transfer function** (CTF).
In the book's notation, for a lens with defocus $\Delta f$ and spherical aberration $C_s$,

$$
\mathrm{CTF}(k) = -\sin\gamma(k)\, E(k), \qquad \gamma(k) = \pi\lambda\Delta f\, k^2 - \frac{\pi}{2} C_s \lambda^3 k^4,
$$

with $\Delta f > 0$ for underfocus.
The CTF oscillates, so some spatial frequencies are transferred with positive contrast, others with negative contrast, and some not at all.
In the power spectrum of an image of a thin amorphous film, these oscillations show up as **Thon rings**.
The envelope $E(k)$ describes how partial spatial and temporal coherence, drift, and the detector damp the transfer at high spatial frequency, and so sets the information limit.
A small amplitude-contrast term adds a constant phase to $\gamma$.

Three consequences matter for us:

- **Scherzer defocus.** For a given $C_s$ and $\lambda$, a defocus of about $1.2\sqrt{C_s\lambda}$ makes the spherical aberration term partly compensate the defocus term, so the CTF keeps one sign over a wide band of frequencies.
- **Delocalization.** A spatial frequency $k$ is displaced in the image by about $\lambda \Delta f\, k$, so large defocus spreads fine detail over a wide area.
- **Astigmatism.** If the defocus depends on direction, the Thon rings become ellipses. Stigmators correct it.

:::{note} Notation
From [W13](#w13-wave-aberrations) on, we write the aberrations in the $C_{nm}$ notation of the [notation appendix](#notation-axial-aberrations), with defocus $C_{10} = -\Delta f$ and $C_{30} = C_s$.
The phase of the aberration function is then $\chi(k) = \pi\lambda C_{10} k^2 + \tfrac{\pi}{2} C_{30} \lambda^3 k^4 + \dots$, which is $-\gamma(k)$ in the book's notation.
:::

Read more in the book: [Image formation and phase contrast](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/12_image-formation.html), in particular [The weak phase object approximation](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/12_image-formation.html#the-weak-phase-object-approximation) and [The contrast transfer function](https://interactivetextbooks.tudelft.nl/basic-principles-of-biological-electron-microscopy/content/12_image-formation.html#the-contrast-transfer-function).
