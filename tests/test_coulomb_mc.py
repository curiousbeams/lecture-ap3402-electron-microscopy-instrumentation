"""Checks of the Coulomb Monte Carlo: no interactions without current, and the Holtsmark limit."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "notebooks"))
from coulomb_mc import fw50_2d, fw50_holtsmark, refocus, simulate_segment  # noqa: E402

SEGMENT = dict(voltage=5e3, length=0.05, semiangle=30e-3, crossover=0.5)


def test_straight_paths_without_interactions():
    # at 10 pA the electrons are centimetres apart, so almost all of them cross where they were
    # aimed (the odd pair that enters close together still interacts, which is physics)
    out = simulate_segment(1e-11, runs=300, steps=200, **SEGMENT)
    assert len(out["energy"]) > 30
    assert np.median(np.linalg.norm(out["displacement"], axis=1)) < 1e-14
    assert np.median(np.abs(out["energy"])) < 1e-6


def test_dense_beam_approaches_holtsmark_estimate():
    # deep in the Holtsmark regime the simulation should sit a little below the slice estimate
    out = simulate_segment(1e-7, runs=1, steps=600, **SEGMENT)
    residual, shift, _ = refocus(out)
    ratio = fw50_2d(residual) / fw50_holtsmark(1e-7, **SEGMENT)
    assert 0.45 < ratio < 0.85
    assert shift != 0.0
