"""A minimal Monte Carlo simulation of stochastic Coulomb interactions in a beam segment, for AP3402.

Electrons enter a field-free segment of length L at random (Poisson) times, at the rate I/e that
makes up the current. Without interactions, each would travel in a straight line through a
crossover of radius r_c at z = S_c L, inside a cone of half-angle alpha that it fills uniformly.
Inside the segment, every electron pushes on every other one by Coulomb's law, and we integrate
all their motions together in time with the leapfrog scheme.

Afterwards, each electron is projected back along its final direction to the crossover plane.
The distance from where it would have crossed without interactions is its displacement, and
the change in its kinetic energy is its share of the Boersch effect. Part of the displacement is
the same for all electrons with the same slope and starting point: that is the space-charge lens,
which refocusing removes. ``refocus`` fits and removes it, and what is left is the trajectory
displacement.

Non-relativistic, point electrons, no image charges on the electrodes, and no interactions with
electrons outside the segment. All quantities are SI, energies in eV.

``fw50_holtsmark`` and ``fw50_pencil`` are the analytic estimates for the same segment in the two
limiting regimes (reader, eqs. 6-8 and 6-9), and ``fw50_segment`` combines them.

``em_ray_tracer.coulomb`` runs the same simulation, with the same arguments, in torch and on any
device, and the course notebooks use it. This NumPy version is kept because it is shorter to read.
"""

import math

import numpy as np
import torch

E = 1.602176634e-19  # elementary charge [C]
M_E = 9.1093837015e-31  # electron mass [kg]
EPS0 = 8.8541878128e-12  # vacuum permittivity [F/m]
K_COULOMB = E**2 / (4 * math.pi * EPS0 * M_E)  # e^2 / (4 pi eps0 m) [m^3 s^-2]


def simulate_segment(current, voltage, length, semiangle, crossover=0.5, crossover_radius=0.5e-6,
                     steps=1000, runs=1, seed=0):
    """Trace a stream of interacting electrons through a field-free beam segment.

    current, voltage, length, semiangle: the beam current [A], beam energy [eV], segment length [m],
    and half-angle of the beam [rad]. crossover: the position S_c of the crossover as a fraction
    of the length (0 at the entrance, 1 at the exit). steps: time steps per run (a run lasts three
    transit times). runs: independent runs, with their electrons pooled.

    Returns a dict with one row per electron that crossed the whole segment in steady state:
    'displacement' (n, 2) where it appears to cross the crossover plane, minus where it would
    have crossed without interactions [m]; 'slope' (n, 2) its initial slope; 'start' (n, 2) where
    it would have crossed the crossover plane [m]; 'energy' (n,) its change in kinetic energy [eV];
    and 'in_flight', the largest number of electrons inside the segment at one time.
    """
    v = math.sqrt(2 * E * voltage / M_E)
    transit = length / v
    z_c = crossover * length
    dt = 3 * transit / steps
    out = {"displacement": [], "slope": [], "start": [], "energy": []}
    in_flight = 0
    for run in range(runs):
        rng = np.random.default_rng(seed + run)
        # entry times over four transit times; we keep the electrons that enter in the middle two
        n = rng.poisson(current / E * 4 * transit)
        t_in = rng.uniform(-transit, 3 * transit, n)
        start = crossover_radius * _uniform_disc(rng, n)
        slope = semiangle * _uniform_disc(rng, n)
        # positions at t = 0 on the unperturbed paths (z < 0: not entered yet)
        z = -v * t_in
        pos = torch.as_tensor(np.column_stack([start + (z - z_c)[:, None] * slope, z]))
        vel = torch.as_tensor(np.column_stack([v * slope, np.full(n, v)]))

        def acceleration(pos):
            a = torch.zeros_like(pos)
            inside = ((pos[:, 2] >= 0) & (pos[:, 2] < length)).nonzero().squeeze(1)
            p = pos[inside]
            d = p[:, None, :] - p[None, :, :]
            r2 = (d**2).sum(-1)
            r2.fill_diagonal_(float("inf"))
            a[inside] = K_COULOMB * (d / r2[..., None] ** 1.5).sum(1)
            return a, len(inside)

        a, count = acceleration(pos)
        for _ in range(steps):  # leapfrog: kick, drift, kick
            vel += 0.5 * dt * a
            pos += dt * vel
            a, count = acceleration(pos)
            in_flight = max(in_flight, count)
            vel += 0.5 * dt * a
        keep = (t_in >= 0) & (t_in < 2 * transit)
        p, u = pos[keep].numpy(), vel[keep].numpy()
        final_slope = u[:, :2] / u[:, 2:]
        apparent = p[:, :2] - (p[:, 2:] - z_c) * final_slope
        out["displacement"].append(apparent - start[keep])
        out["slope"].append(slope[keep])
        out["start"].append(start[keep])
        energy0 = 0.5 * M_E * v**2 * (1 + (slope[keep] ** 2).sum(1))
        out["energy"].append((0.5 * M_E * (u**2).sum(1) - energy0) / E)
    result = {key: np.concatenate(value) for key, value in out.items()}
    result["in_flight"] = in_flight
    return result


def refocus(result, keep=0.8):
    """Remove the space-charge lens from the displacements of ``simulate_segment``.

    Fits displacement = A * slope + B * start, the part that is the same for all electrons with
    the same path, ignoring the largest (1 - keep) of the residuals so that rare close encounters
    do not set the lens. Returns the residual displacements (centred), the shift of the crossover
    along the axis, -A [m], and its change in magnification, B.
    """
    s, x, d = result["slope"], result["start"], result["displacement"]
    X = np.column_stack([np.concatenate([s[:, 0], s[:, 1]]), np.concatenate([x[:, 0], x[:, 1]])])
    y = np.concatenate([d[:, 0], d[:, 1]])
    use = np.ones(len(y), bool)
    for _ in range(4):
        (A, B), *_ = np.linalg.lstsq(X[use], y[use], rcond=None)
        r = np.abs(y - X @ (A, B))
        use = r <= np.quantile(r, keep)
    residual = (y - X @ (A, B)).reshape(2, -1).T
    return residual - np.median(residual, axis=0), -A, B


def fw50_2d(points):
    """Diameter of the circle, centred on the median, that holds half of the points (n, 2)."""
    points = np.asarray(points)
    return 2 * np.median(np.linalg.norm(points - np.median(points, axis=0), axis=1))


def fw50_1d(values):
    """Width of the interval, centred on the median, that holds half of the values."""
    values = np.asarray(values)
    return 2 * np.median(np.abs(values - np.median(values)))


def fw50_holtsmark(current, voltage, length, semiangle, crossover=0.5):
    """FW50 trajectory displacement of a segment in the Holtsmark regime (reader eq. 6-8) [m]."""
    s = crossover ** (2 / 3) + (1 - crossover) ** (2 / 3)
    return (0.172 * M_E ** (1 / 3) / EPS0 * s * current ** (2 / 3) * length ** (2 / 3)
            / (voltage ** (4 / 3) * semiangle ** (4 / 3)))


def fw50_pencil(current, voltage, length, semiangle, crossover=0.5):
    """FW50 trajectory displacement of a segment in the pencil-beam regime (reader eq. 6-9) [m]."""
    s = crossover**3 + (1 - crossover) ** 3
    return 0.145 * M_E**1.5 / (E**3.5 * EPS0) * s * current**3 * semiangle * length**3 / voltage**2.5


def fw50_segment(current, voltage, length, semiangle, crossover=0.5):
    """Both regimes combined: the smaller of the two estimates dominates (reader eq. 6-7) [m]."""
    h = fw50_holtsmark(current, voltage, length, semiangle, crossover)
    p = fw50_pencil(current, voltage, length, semiangle, crossover)
    return (h ** (-6 / 7) + p ** (-6 / 7)) ** (-7 / 6)


def _uniform_disc(rng, n):
    """n points spread uniformly over the unit disc."""
    r, phi = np.sqrt(rng.random(n)), 2 * math.pi * rng.random(n)
    return np.column_stack([r * np.cos(phi), r * np.sin(phi)])
