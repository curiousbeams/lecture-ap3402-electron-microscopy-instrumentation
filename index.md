---
title: "AP3402 | Electron Microscopy Instrumentation"
short_title: EM Instrumentation
numbering:
  enumerator: 1.%s
---

Interactive lecture notes for AP3402: Physics of Electron Microscopy Instrumentation, as taught by Georgios Varnavides, Ali Mohammadi-Gheidari, and Jacob Hoogenboom at TU Delft in Q3-Q4 2026-27.

This course is about how an electron microscope works as an instrument: how electrons are emitted, how electric and magnetic fields focus and deflect them, what limits the sharpness of the probe or image, and how modern instruments correct those limits.
We build the physics up from the fields of a round lens to aberration correction, and compute each step numerically.
Concept demonstrations run as interactive widgets in the page.
For anything you need to apply yourself, and for all assignments, we use the open-source ray tracer [em-ray-tracer](https://github.com/curiousbeams/em-ray-tracer).

:::::{tab-set}

::::{tab-item} Scanning Electron Microscopy
:::{figure} ./figures/sem-animation.mp4
:label: sem-animation
:align: center

Animation illustrating how a scanning electron microscope (SEM) works.
🎥: Physics Reimagined, [https://toutestquantique.fr/sem/](https://toutestquantique.fr/sem/)
:::
::::

::::{tab-item} Transmission Electron Microscopy
:::{figure} ./figures/tem-animation.mp4
:label: tem-animation
:align: center

Animation illustrating how a scanning/transmission electron microscope (S/TEM) works.
🎥: Physics Reimagined, [https://toutestquantique.fr/tem/](https://toutestquantique.fr/tem/)
:::
::::

:::::

(schedule)=
## Schedule

Each week has lecture notes and an assignment, which you complete in pairs and hand in on Brightspace before the next week's lecture.
The course starts on 8 February 2027. Further dates follow the TU Delft academic calendar and are announced on Brightspace.

| Week | Topic |
|---|---|
| W01 | [Introduction to electron microscopy](#why-electrons) |
| W02 | [Sources, brightness, and coherence](#brightness) |
| W03 | [Round lenses](#laplace-cylindrical) |
| W04 | [Paraxial optics and transfer matrices](#paraxial-electrostatic) |
| W05 | [Non-paraxial tracing and first aberrations](#cartesian-expansion) |
| W06 | [Lens simulation: finite differences and boundary elements](#simulation-workflow) |
| W07 | [Probe-forming systems](#probe-column) |
| W08 | [Coulomb interactions](#electron-spacing) |
| W09 | [Multipoles I](#why-multipoles) |
| W10 | [Multipoles II: stigmators, deflectors, and correctors](#deflection-angle) |
| W11 | [Off-axial aberrations](#shifted-spherical) |
| W12 | [Aberration fitting and notation](#aberration-function) |
| W13 | [Wave aberrations](#lens-phase) |
| W14 | [Measuring and correcting wave aberrations](#shadow-image) |
| W15 | [MEMS electron optics: scaling and tolerances](#scale-invariance) |

(running-code)=
## Running the Code

Each page links to the notebook that makes its figures, and every assignment comes with a starter notebook in the [`notebooks/` folder](https://github.com/curiousbeams/lecture-ap3402-electron-microscopy-instrumentation/tree/main/notebooks) of the repository.
You can run them in two ways.

- **In the browser.** Click the launch button at the top of a notebook page to start a Jupyter session on the course's dedicated compute, with everything installed.
- **On your own computer.** Clone the [repository](https://github.com/curiousbeams/lecture-ap3402-electron-microscopy-instrumentation) and install the dependencies with [uv](https://docs.astral.sh/uv/):

  ```bash
  git clone https://github.com/curiousbeams/lecture-ap3402-electron-microscopy-instrumentation
  cd lecture-ap3402-electron-microscopy-instrumentation
  uv sync
  uv run jupyter lab
  ```

The notebooks use em-ray-tracer, which is installed from a fixed version so that everyone runs the same code, while the interactive widgets need no installation.
