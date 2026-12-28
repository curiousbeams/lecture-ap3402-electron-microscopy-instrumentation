# AP3402: Electron Microscopy Instrumentation

Interactive lecture notes for AP3402, Physics of Electron Microscopy Instrumentation, taught in
Q3–Q4 2026–27 at TU Delft by Ali Mohammadi-Gheidari, Jacob Hoogenboom, and Georgios
Varnavides. The notes are a MyST site, published on Curvenote at
[cbl.curve.space/articles/curious-beams-lecture-ap3402-electron-microscopy-instrumentation](https://cbl.curve.space/articles/curious-beams-lecture-ap3402-electron-microscopy-instrumentation).

The fifteen weeks start with electron sources and round lenses. They continue through paraxial
and non-paraxial ray tracing, lens simulation, probe forming, Coulomb interactions, and
multipoles, and end with off-axial and wave aberrations, aberration measurement, and MEMS
electron optics. The notebooks and assignments use
[em-ray-tracer](https://github.com/curiousbeams/em-ray-tracer), and the interactive widgets in
the pages come from [em-widgets](https://github.com/curiousbeams/em-widgets).

## Running it locally

```bash
uv sync
uv run jupyter lab
```

opens the notebooks. `myst.yml` uses the `curvenote` site template, so the site is previewed
with the [Curvenote CLI](https://www.npmjs.com/package/curvenote) rather than plain `myst`:

```bash
curvenote start          # live preview at http://localhost:3000
curvenote build --site   # one-off build into _build/site
```

The notebook pages need a kernel for live code. For a local one, start a Jupyter server in
this folder,

```bash
uv run jupyter lab --no-browser --IdentityProvider.token=<token> \
  --ServerApp.allow_origin='http://localhost:3000'
```

and swap `jupyter: true` in `myst.yml` for

```yaml
  jupyter:
    server:
      url: http://localhost:8888
      token: <token>
```

before `curvenote start`. Keep that block out of commits. On Curvenote, the `Dockerfile` and
`requirements.txt` build the kernel's image instead.

## Deploying

The site is part of the curious-beams venue on Curvenote, in the `lectures` collection.

- **Pull requests to `main`** build a preview draft and comment its link on the PR
  (`.github/workflows/draft.yml`).
- **Pushes to `main`** create a new submission (`.github/workflows/submit.yml`). It goes live
  only once it is approved by hand on the Curvenote platform.

Both use the curiousbeams organization's `CURVENOTE_TOKEN` secret, so they only run for
branches in this repository, not for pull requests from forks.

Students get the notebooks from Brightspace, as the archive that the landing page's
"Running the Code" section describes. Make it from the committed files, so the private
`solutions/` folder and local caches stay out:

```bash
git archive --format=zip --prefix=ap3402-notebooks/ -o ap3402-notebooks.zip HEAD \
  notebooks pyproject.toml uv.lock .python-version
```

Unzipped, `uv run jupyter lab` in `ap3402-notebooks/` installs the locked environment and
starts JupyterLab.

## Layout

- `index.md`: the landing page, with the learning objectives, the schedule, and how to run
  the code.
- `wNN-<topic>/`: one folder per week, with the lecture pages (`01-*.md`, `02-*.md`) and the
  assignment (`wNN-assignment.md`). The pages of a week share the enumerator `WNN.%s`, so the
  second page sets `numbering.<kind>.start` to continue the numbering of the first. Update
  these values after adding or removing an equation, figure, or table on a first page.
- `appendices/`: background from *Basic Principles of Biological Electron Microscopy*
  (summarized in our own words), the notation crosswalk, and the source-code pages of the
  course modules. The em-ray-tracer appendix is `notebooks/appendix-em-ray-tracer.ipynb`.
- `notebooks/`:
  - `wNN-<topic>.ipynb` compute the figures of each week, and are committed with their
    outputs. A page embeds a cell by its label (`#| label: fig-wNN-…`, then
    `:::{figure} #fig-wNN-…`), so rerun a notebook after editing it:
    `uv run jupyter nbconvert --to notebook --execute --inplace notebooks/<name>.ipynb`.
  - `wNN-assignment-starter.ipynb` are the assignment starters, committed without outputs.
  - `lens_solvers.py` (finite-difference and ring-charge boundary-element field solvers),
    `coulomb_mc.py` (Monte Carlo of Coulomb interactions in a beam segment), `course_plots.py`
    (plotting and widget helpers), and `schematics.py`, which draws the W03 SVGs in
    `figures/`.
  - `data/w02-double-slit.npz`: the simulated double-slit fringes of the W02 assignment.
- `figures/`: static schematics, the SEM and TEM animations, and the thumbnail.
- `references.bib`: an entry for every cited DOI, so the build does not depend on doi.org.
- `tests/`: `uv run pytest`. The numbering test reads the built site in `_build/site/content`,
  so build it first; without a build it is skipped.

The widgets are Observable notebooks, embedded from
[curiousbeams.github.io/em-widgets](https://curiousbeams.github.io/em-widgets/) through its
`observable-notebook.mjs` loader. Changes to a widget are made, and published, in the
em-widgets repository.

Solution keys to the assignments are kept out of this repository. The previous version of the
notes, used in 2026, is kept at the tag
[`2026`](https://github.com/curiousbeams/lecture-ap3402-electron-microscopy-instrumentation/tree/2026).

## Dependencies

em-ray-tracer is pinned to 0.1.0 from PyPI. Torch comes from the CPU wheel index, which keeps
the image free of the CUDA libraries. The writing and testing tools (mystmd, jupytext, nbclient,
pytest) are in the `dev` group and stay out of the image.

After changing `pyproject.toml`:

```bash
uv lock
uv export --no-dev --hashes --no-emit-project --emit-index-url -o requirements.txt
```

## License

The notes are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), except
for material credited to others where it is used, such as the SEM and TEM animations on the
landing page.
