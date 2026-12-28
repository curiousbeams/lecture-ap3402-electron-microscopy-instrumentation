---
title: "AP3402 | Electron Microscopy Instrumentation"
short_title: EM Instrumentation
numbering:
  enumerator: 1.%s
---

In this course, you will learn the physics of electron microscopy instrumentation: how electrons are emitted, how electric and magnetic fields focus and deflect them, what limits the size of the probe, and how modern instruments correct these limits.

The lecture notes derive the physics and mathematics, while interactive widgets in the browser show how the examples change with their fields, lenses, and aberrations.
For numerical implementations and the computational assignments, we will use the open-source ray tracer [`em-ray-tracer`](https://github.com/curiousbeams/em-ray-tracer).
[Appendix C](#appendix-em-ray-tracer) walks through the parts of it that the course uses.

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

(learning-objectives)=
## Learning Objectives

By the end of this course, you should be able to:

- **LO1.** Derive the paraxial and third-order optical properties of round lenses and multipoles from their axial fields.
- **LO2.** Compute the fields, focal properties, and aberration coefficients of electron-optical elements with numerical field solvers and `em-ray-tracer`.
- **LO3.** Determine the smallest probe that a column can form at a given current, from the source and lens properties, and the Coulomb interactions in the beam.
- **LO4.** Design a round lens or a multipole element, such as an einzel lens, a deflector, a stigmator, or a corrector, to meet given specifications.
- **LO5.** Analyze the aberrations of a misaligned or non-round system by fitting the aberration function to rays traced with `em-ray-tracer`.
- **LO6.** Interpret the probe, the contrast transfer function, and the Ronchigram of a lens in terms of its wave aberrations.
- **LO7.** Assess the limits that vacuum breakdown, iron saturation, and fabrication tolerances set on the size and performance of electron lenses.
- **LO8.** Justify, in a written report prepared in a group of two or three, the methods, approximations, and numerical parameters behind an electron-optical result.

(schedule)=
## Schedule & Assignments

Each week has lecture notes and an assignment, which you complete in a group of two or three and hand in as a written report on Brightspace before the next week's lecture.
The groups are assigned at random on Brightspace each week.
Your two lowest assignment grades do not count toward your final grade.
@table_schedule lists the topic of each week.

:::{table}
:label: table_schedule
:align: center

| Week | Topic |
|---|---|
| W01 | [Introduction to electron microscopy](#w01-introduction) |
| W02 | [Sources, brightness, and coherence](#w02-electron-sources) |
| W03 | [Round lenses](#w03-laplace-expansion) |
| W04 | [Paraxial optics and transfer matrices](#w04-paraxial-ray-equation) |
| W05 | [Non-paraxial tracing and first aberrations](#w05-non-paraxial-ray-equations) |
| W06 | [Lens simulation: finite differences and boundary elements](#w06-field-solvers) |
| W07 | [Probe-forming systems](#w07-probe-size) |
| W08 | [Coulomb interactions](#w08-coulomb-interactions) |
| W09 | [Multipoles I](#w09-multipole-fields) |
| W10 | [Multipoles II: stigmators, deflectors, and correctors](#w10-deflectors-stigmators) |
| W11 | [Off-axial aberrations](#w11-off-axial-aberrations) |
| W12 | [Aberration fitting and notation](#w12-aberration-notation) |
| W13 | [Wave aberrations](#w13-wave-aberrations) |
| W14 | [Measuring and correcting wave aberrations](#w14-ronchigrams) |
| W15 | [MEMS electron optics: scaling and tolerances](#w15-scaling) |

The weekly topics, each linked to its first page.
:::

(running-code)=
## Running the Code

Each page links to the notebook that computes its figures, and every assignment comes with a starter notebook.
You can run them in two ways.

- **In the browser.** Click the launch button at the top of a notebook page to start a Jupyter session on the course's dedicated compute, with dependencies installed.
- **On your own computer.** Download `ap3402-notebooks.zip` from Brightspace and unzip it.
  It holds the `notebooks/` folder, with the course modules and data that the notebooks import, and the files that pin the versions of Python and of every dependency.
  Install [uv](https://docs.astral.sh/uv/getting-started/installation/), and then run, in the unzipped `ap3402-notebooks` folder,

  ```bash
  uv run jupyter lab
  ```

  The first run installs Python 3.12 and the dependencies into a `.venv` folder next to the notebooks, which takes a few minutes, and later runs start JupyterLab right away.