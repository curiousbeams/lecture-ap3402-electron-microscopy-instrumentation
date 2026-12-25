"""Minimal axisymmetric field solvers for AP3402.

Two ways to compute the electrostatic potential of a set of round electrodes:

- ``FDGrid``: finite differences on a uniform (r, z) grid, solved as one sparse linear system.
  It gives the potential everywhere in a closed box, which is what we need for field maps and
  equipotentials.
- ``RingBEM``: a boundary-element method with ring charges. The unknowns live only on the
  electrode surfaces, and the potential on the axis is a sum of closed-form terms, so its
  derivatives are exact at every order.

``two_tube_potential`` is the exact series solution for two coaxial tubes with no gap, which we
use to check both solvers.

Both solvers work just as well for magnetic lenses made of ideal (unsaturated) iron: the pole
faces are then surfaces of constant magnetic scalar potential, +-NI/2, and B_z(z) = -mu0 psi'(z).

All quantities are SI (m, V).
"""

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.special import ellipk, eval_legendre, j0, j1, jn_zeros

EPS0 = 8.8541878128e-12  # vacuum permittivity [F/m]
MU0 = 1.25663706212e-6  # vacuum permeability [H/m]


# --- exact reference ---------------------------------------------------------------------


def two_tube_potential(r, z, radius, v1, v2, n_terms=400):
    """Exact potential inside two coaxial tubes of the same radius with no gap between them.

    The tube at z < 0 is at ``v1`` and the tube at z > 0 at ``v2``. The series converges slowly
    near z = 0; away from the gap, a few terms suffice.
    """
    r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float))
    j = jn_zeros(0, n_terms)
    terms = (
        np.exp(-np.multiply.outer(np.abs(z), j) / radius)
        * j0(np.multiply.outer(r, j) / radius)
        / (j * j1(j))
    )
    return (v1 + v2) / 2 + np.sign(z) * (v2 - v1) / 2 * (1 - 2 * terms.sum(-1))


def two_tube_axial_derivative(z, radius, v1, v2, n=0, n_terms=400):
    """The n-th z-derivative of ``two_tube_potential`` on the axis (z != 0)."""
    if n == 0:
        return two_tube_potential(0.0, z, radius, v1, v2, n_terms)
    z = np.asarray(z, float)
    j = jn_zeros(0, n_terms)
    s = np.sign(z)[..., None]
    terms = (-s * j / radius) ** n * np.exp(-np.multiply.outer(np.abs(z), j) / radius) / (j * j1(j))
    return -np.sign(z) * (v2 - v1) * terms.sum(-1)


# --- finite differences ------------------------------------------------------------------


class FDGrid:
    """The axisymmetric Laplace equation on a uniform (r, z) grid with spacing ``h``.

    In cylindrical coordinates with no azimuthal dependence, Laplace's equation reads

        d2phi/dr2 + (1/r) dphi/dr + d2phi/dz2 = 0.

    At a node (i, j) with r = i h, the standard 5-point stencil is

        [(1 + 1/2i) phi[i+1, j] + (1 - 1/2i) phi[i-1, j] + phi[i, j+1] + phi[i, j-1] - 4 phi[i, j]] / h^2 = 0,

    and on the axis (i = 0), where (1/r) dphi/dr -> d2phi/dr2, it becomes

        [4 phi[1, j] + phi[0, j+1] + phi[0, j-1] - 6 phi[0, j]] / h^2 = 0.

    Electrodes and the outer boundary are nodes with a fixed potential (Dirichlet conditions).
    Every node on the outer edges (r = r_max, z = z_min, z = z_max) must be fixed.
    """

    def __init__(self, r_max, z_min, z_max, h):
        self.h = h
        self.r = np.arange(0.0, r_max + h / 2, h)
        self.z = np.arange(z_min, z_max + h / 2, h)
        self.R, self.Z = np.meshgrid(self.r, self.z, indexing="ij")
        self.fixed = np.zeros(self.R.shape, bool)
        self.values = np.zeros(self.R.shape)
        self.phi = None

    def electrode(self, r, z, voltage):
        """Fix every node inside the rectangle r[0] <= r <= r[1], z[0] <= z <= z[1]."""
        tol = self.h * 1e-6
        mask = (
            (self.R >= r[0] - tol)
            & (self.R <= r[1] + tol)
            & (self.Z >= z[0] - tol)
            & (self.Z <= z[1] + tol)
        )
        self.fixed |= mask
        self.values[mask] = voltage
        return self

    def boundary(self, voltage=0.0):
        """Fix the outer edges at ``voltage``: a number, or a function of (r, z) for the edges."""
        edge = np.zeros_like(self.fixed)
        edge[-1, :] = edge[:, 0] = edge[:, -1] = True
        edge &= ~self.fixed  # electrodes that touch the edge keep their own voltage
        value = voltage(self.R, self.Z) if callable(voltage) else np.full(self.R.shape, voltage)
        self.fixed |= edge
        self.values[edge] = value[edge]
        return self

    def solve(self):
        """Assemble the sparse system for the free nodes and solve it."""
        nr, nz = self.R.shape
        free = ~self.fixed
        if free[-1, :].any() or free[:, 0].any() or free[:, -1].any():
            raise ValueError("fix every node on the outer edges first (see boundary)")
        index = -np.ones(self.R.shape, int)
        index[free] = np.arange(free.sum())
        i, j = np.nonzero(free)

        # stencil weights (times h^2) for the four neighbours of each free node
        with np.errstate(divide="ignore"):
            outward = np.where(i == 0, 4.0, 1 + 1 / (2 * i))
            inward = np.where(i == 0, 0.0, 1 - 1 / (2 * i))
        neighbours = [
            (i + 1, j, outward),
            (np.maximum(i - 1, 0), j, inward),
            (i, j + 1, np.ones_like(outward)),
            (i, j - 1, np.ones_like(outward)),
        ]
        rows, cols, data = [index[i, j]], [index[i, j]], [-(outward + inward + 2)]
        rhs = np.zeros(free.sum())
        for ni, nj, w in neighbours:
            unknown = free[ni, nj] & (w != 0)
            rows.append(index[i, j][unknown])
            cols.append(index[ni, nj][unknown])
            data.append(w[unknown])
            rhs -= np.where(free[ni, nj], 0.0, w * self.values[ni, nj])
        A = sp.csr_matrix(
            (np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))),
            shape=(free.sum(), free.sum()),
        )
        self.phi = self.values.copy()
        self.phi[free] = spla.spsolve(A, rhs)
        return self.phi

    def axial_potential(self):
        """phi(r = 0, z) at the grid points ``self.z``."""
        return self.phi[0]


# --- boundary elements -------------------------------------------------------------------

_GAUSS_X, _GAUSS_W = np.polynomial.legendre.leggauss(8)  # an even rule: no node at the midpoint


class RingBEM:
    """Round electrodes as thin sheets of surface charge, solved by collocation.

    Each electrode is a polyline in the (r, z) half-plane, its generating curve, which we split
    into straight panels. Panel j carries a uniform surface charge density sigma_j, so a ring of
    radius a and length ds on it holds the charge sigma_j 2 pi a ds. A ring of charge q gives

        phi(r, z) = q / (4 pi eps0) * (2/pi) K(m) / sqrt((r + a)^2 + (z - z')^2),
        m = 4 a r / ((r + a)^2 + (z - z')^2),

    with K the complete elliptic integral of the first kind. Requiring the potential at the
    midpoint of every panel to equal its electrode's voltage gives one dense linear system for
    the sigma_j. On the axis m = 0 and K = pi/2, so

        phi(0, z) = sum_k c_k / sqrt(a_k^2 + (z - z_k)^2),

    a sum over the quadrature rings (a_k, z_k). Its n-th derivative is exact:

        d^n/dz^n (1/R) = (-1)^n n! P_n(u/R) / R^(n+1),   u = z - z_k, R = sqrt(a_k^2 + u^2).

    The potential is zero at infinity, so give every grounded electrode explicitly.
    """

    def __init__(self):
        self.starts, self.ends, self.voltages = [], [], []
        self.sigma = None

    def electrode(self, points, voltage, n=40, grade=0.0):
        """Add an electrode along the polyline ``points`` [(r0, z0), (r1, z1), ...].

        Each segment is split into ``n`` panels. ``grade`` in [0, 1) packs panels towards both
        ends of a segment (0: uniform), where the charge density is largest.
        """
        points = np.asarray(points, float)
        t = np.linspace(0, 1, n + 1)
        t = (1 - grade) * t + grade * (1 - np.cos(np.pi * t)) / 2
        for p, q in zip(points[:-1], points[1:]):
            nodes = p + np.outer(t, q - p)
            self.starts.extend(nodes[:-1])
            self.ends.extend(nodes[1:])
            self.voltages.extend([voltage] * n)
        return self

    # quadrature rings: for every panel, 8 Gauss points with their weights (times length)
    def _rings(self):
        p0, p1 = np.array(self.starts), np.array(self.ends)
        length = np.linalg.norm(p1 - p0, axis=1)
        s = (_GAUSS_X + 1) / 2
        pts = p0[:, None, :] + s[None, :, None] * (p1 - p0)[:, None, :]
        weights = length[:, None] * _GAUSS_W[None, :] / 2
        return pts[..., 0], pts[..., 1], weights, length

    def _kernel(self, r, z, a, zs):
        """Potential at (r, z) of a band of unit surface charge per unit length, at (a, zs)."""
        d_plus = np.sqrt((r + a) ** 2 + (z - zs) ** 2)
        m = np.clip(4 * a * r / d_plus**2, 0.0, 1 - 1e-16)
        return a * ellipk(m) / (np.pi * EPS0 * d_plus)

    def solve(self):
        a, zs, w, length = self._rings()
        mid = (np.array(self.starts) + np.array(self.ends)) / 2
        r_c, z_c = mid[:, 0], mid[:, 1]
        G = np.einsum(
            "ijq,jq->ij",
            self._kernel(r_c[:, None, None], z_c[:, None, None], a[None], zs[None]),
            w,
        )
        # Self terms: K(m) ~ ln(4 d+/d-) near the midpoint, with d- = |s| on a straight panel.
        # Integrate the smooth remainder K + ln|s| by quadrature and the log analytically.
        idx = np.arange(len(r_c))
        d_plus = np.sqrt((r_c[:, None] + a) ** 2 + (z_c[:, None] - zs) ** 2)
        s = np.abs(_GAUSS_X)[None, :] * length[:, None] / 2
        m = np.clip(4 * a * r_c[:, None] / d_plus**2, 0.0, 1 - 1e-16)
        c = a / (np.pi * EPS0 * d_plus)
        smooth = np.sum(w * c * (ellipk(m) + np.log(s)), axis=1)
        c_mid = 1 / (2 * np.pi * EPS0)  # a / d+ = 1/2 at the midpoint itself
        log_part = np.sum(w * (c - c_mid) * np.log(s), axis=1) + c_mid * length * (
            np.log(length / 2) - 1
        )
        G[idx, idx] = smooth - log_part
        self.sigma = np.linalg.solve(G, np.array(self.voltages))
        self._a, self._zs = a.ravel(), zs.ravel()
        self._c = (self.sigma[:, None] * w * a / (2 * EPS0)).ravel()  # on-axis ring strengths
        return self.sigma

    def potential(self, r, z, chunk=2000):
        """phi(r, z) at any points, from the solved charges."""
        r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float))
        a, zs, w, _ = self._rings()
        q = (self.sigma[:, None] * w).ravel()
        a, zs = a.ravel(), zs.ravel()
        flat_r, flat_z, out = r.ravel(), z.ravel(), np.empty(r.size)
        for k in range(0, r.size, chunk):
            sl = slice(k, k + chunk)
            out[sl] = self._kernel(flat_r[sl, None], flat_z[sl, None], a, zs) @ q
        return out.reshape(r.shape)

    def axial_derivative(self, z, n=0):
        """The n-th z-derivative of phi(0, z), exact (see the class docstring)."""
        u = np.subtract.outer(np.asarray(z, float), self._zs)
        R = np.sqrt(self._a**2 + u**2)
        factorial = np.prod(np.arange(1, n + 1)) if n else 1
        terms = (-1) ** n * factorial * eval_legendre(n, u / R) / R ** (n + 1)
        return terms @ self._c

    def axial_torch(self, scale=1.0, points=8, derivative=0):
        """phi(0, z) as a torch function of a 0-d z, for ``RoundFieldLens.from_axial_analytical``.

        em-ray-tracer differentiates it with autograd, so its derivatives are exact too. ``scale``
        multiplies the potential, which is how one solution with unit voltages is reused at any
        excitation. ``points`` is the number of rings per panel in the on-axis sum: 8 reuses the
        quadrature of the solve, and 2 (a 2-point Gauss rule on each panel) is four times
        faster and, for panels much shorter than their distance to the axis, as accurate.

        ``derivative=1`` returns d phi / dz instead. For a magnetic lens solved for the scalar
        potential psi of ideal iron pole pieces, ``axial_torch(scale=-MU0, derivative=1)`` is
        the axial field B(z) = -mu0 psi'(z).
        """
        import torch

        if points == 8:
            a, zs, c = self._a, self._zs, self._c
        else:
            x, w = np.polynomial.legendre.leggauss(points)
            p0, p1 = np.array(self.starts), np.array(self.ends)
            length = np.linalg.norm(p1 - p0, axis=1)
            pts = p0[:, None, :] + ((x + 1) / 2)[None, :, None] * (p1 - p0)[:, None, :]
            a, zs = pts[..., 0].ravel(), pts[..., 1].ravel()
            c = (self.sigma[:, None] * length[:, None] * w[None, :] / 2 * pts[..., 0] / (2 * EPS0)).ravel()
        a, zs, c = (torch.as_tensor(v) for v in (a, zs, scale * c))

        if derivative == 0:
            def phi(z):
                return (c / torch.sqrt(a**2 + (z - zs) ** 2)).sum()
        elif derivative == 1:
            def phi(z):
                u = z - zs
                return -(c * u / (a**2 + u**2) ** 1.5).sum()
        else:
            raise ValueError("derivative must be 0 or 1")

        return phi
