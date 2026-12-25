"""Checks of the course field solvers against the exact two-tube series and each other."""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "notebooks"))
from lens_solvers import FDGrid, RingBEM, two_tube_axial_derivative, two_tube_potential  # noqa: E402

R, V1, V2 = 1e-3, 0.0, 1000.0
Z = np.linspace(-2.5 * R, 2.5 * R, 101)
Z = Z[np.abs(Z) > 0.2 * R]


def two_tubes_fd(h):
    g = FDGrid(r_max=R, z_min=-6 * R, z_max=6 * R, h=h)
    g.boundary(lambda r, z: np.where(z < -h / 2, V1, np.where(z > h / 2, V2, (V1 + V2) / 2)))
    g.solve()
    return g


def two_tubes_bem(n=160, grade=0.7):
    b = RingBEM()
    b.electrode([(R, -8 * R), (R, 0.0)], V1, n=n, grade=grade)
    b.electrode([(R, 0.0), (R, 8 * R)], V2, n=n, grade=grade)
    b.solve()
    return b


def test_fd_converges_at_second_order():
    exact = two_tube_potential(0.0, Z, R, V1, V2)
    errors = [
        np.abs(np.interp(Z, g.z, g.axial_potential()) - exact).max()
        for g in (two_tubes_fd(R / 20), two_tubes_fd(R / 40))
    ]
    assert errors[1] < 6e-5 * (V2 - V1)
    assert errors[0] / errors[1] == pytest.approx(4.0, rel=0.1)


def test_bem_matches_series_on_and_off_axis():
    b = two_tubes_bem()
    exact = two_tube_potential(0.0, Z, R, V1, V2)
    assert np.abs(b.axial_derivative(Z) - exact).max() < 2e-5 * (V2 - V1)
    off = two_tube_potential(0.5 * R, Z, R, V1, V2)
    assert np.abs(b.potential(0.5 * R, Z) - off).max() < 3e-5 * (V2 - V1)


@pytest.mark.parametrize("n, tol", [(1, 1e-4), (3, 5e-4), (5, 1e-3), (7, 2e-3)])
def test_bem_axial_derivatives_are_exact(n, tol):
    z = np.linspace(0.3 * R, 2.5 * R, 60)
    exact = two_tube_axial_derivative(z, R, V1, V2, n)
    assert np.abs(two_tubes_bem().axial_derivative(z, n) - exact).max() < tol * np.abs(exact).max()


def test_fd_and_bem_agree_for_an_einzel_lens():
    mm = 1e-3
    plates = [(-4.5 * mm, -3.5 * mm, 0.0), (-0.5 * mm, 0.5 * mm, -8000.0), (3.5 * mm, 4.5 * mm, 0.0)]
    g = FDGrid(r_max=15 * mm, z_min=-30 * mm, z_max=30 * mm, h=mm / 20)
    for z0, z1, v in plates:
        g.electrode((2 * mm, 10 * mm), (z0, z1), v)
    g.boundary(0.0)
    g.solve()
    b = RingBEM()
    for z0, z1, v in plates:
        outline = [(2 * mm, z0), (2 * mm, z1), (10 * mm, z1), (10 * mm, z0), (2 * mm, z0)]
        b.electrode(outline, v, n=30, grade=0.5)
    b.electrode([(0, -30 * mm), (15 * mm, -30 * mm), (15 * mm, 30 * mm), (0, 30 * mm)], 0.0, n=90, grade=0.5)
    b.solve()
    z = np.linspace(-12 * mm, 12 * mm, 241)
    assert np.abs(np.interp(z, g.z, g.axial_potential()) - b.axial_derivative(z)).max() < 1e-3 * 8000
