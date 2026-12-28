"""Static schematics for the AP3402 pages, written as SVG files to figures/.

Unlike the notebook figures, these are drawings that the pages embed as files. The fields in
them are still computed, with the ring-charge solver of ``lens_solvers``, so the equipotentials,
field lines and rays are those of the electrodes drawn. Run from the notebooks folder:

    python schematics.py

Lengths are in units of the bore radius, and potentials in units of the beam potential.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Rectangle
from mpl_toolkits.mplot3d import proj3d
from scipy.integrate import cumulative_trapezoid, solve_ivp

import course_plots as cp
from lens_solvers import RingBEM

cp.style()
plt.rcParams.update({"svg.hashsalt": "ap3402", "svg.fonttype": "path"})

IRON = cp.INK_2  # electrodes and iron
EQUI = cp.ORANGE  # equipotentials
RAY = cp.BEAM  # rays


def save(fig, name):
    fig.savefig(cp.FIGURES / f"{name}.svg", transparent=True, metadata={"Date": None})
    plt.close(fig)


# --- electrostatic lenses ------------------------------------------------------------------


def plate(z0, z1, inner=1.0, outer=2.5):
    """The outline of a plate with a round hole in the (r, z) half-plane."""
    return [(inner, z0), (inner, z1), (outer, z1), (outer, z0), (inner, z0)]


def paraxial_rays(lens, z0, z1, heights, mesh=None):
    """Paraxial rays entering parallel to the axis, through the axial potential of ``lens``.

    Non-relativistic paraxial equation: r'' = -(phi' r' / 2 + phi'' r / 4) / phi. A fine mesh
    passes the beam without a net lens effect, so the rays step over the kink in phi at ``mesh``.
    """

    def rhs(z, y):
        p0, p1, p2 = (lens.axial_derivative(z, n) for n in (0, 1, 2))
        return [y[1], -(p1 * y[1] / 2 + p2 * y[0] / 4) / p0]

    spans = [(z0, z1)] if mesh is None else [(z0, mesh - 1e-3), (mesh + 1e-3, z1)]
    rays = []
    for h in heights:
        zs, rs, y = [], [], [h, 0.0]
        for a, b in spans:
            sol = solve_ivp(rhs, (a, b), y, max_step=0.02, rtol=1e-8)
            zs.append(sol.t), rs.append(sol.y[0])
            y = sol.y[:, -1]
        rays.append((np.concatenate(zs), np.concatenate(rs)))
    return rays


ZLIM, RLIM = (-3.0, 7.5), 1.75


def electrostatic_panel(ax, lens, plates, levels, title, labels, mesh=None):
    """Electrodes (gray), equipotentials (orange) and paraxial rays (green) of one lens."""
    r, z = np.meshgrid(np.linspace(0, RLIM, 90), np.linspace(*ZLIM, 380), indexing="ij")
    phi = lens.potential(r, z)
    inside = np.zeros_like(r, bool)
    for z0, z1 in plates:
        inside |= (z >= z0) & (z <= z1) & (r >= 1.0)
    phi = np.where(inside, np.nan, phi)
    for sign in (1, -1):
        ax.contour(z, sign * r, phi, levels=levels, colors=EQUI, linewidths=0.6)
        for z0, z1 in plates:
            ax.add_patch(Rectangle((z0, sign * 1.0), z1 - z0, sign * RLIM, color=IRON, alpha=0.75, lw=0))
    if mesh is not None:
        ax.plot([mesh, mesh], [-RLIM, RLIM], color=IRON, lw=1.2, ls=(0, (1.5, 1.5)))
    heights = [0.25, 0.5, 0.75]
    for zr, ray in paraxial_rays(lens, ZLIM[0], ZLIM[1], heights, mesh):
        for sign in (1, -1):
            ax.plot(zr, sign * ray, color=RAY, lw=1.1)
    ax.axhline(0, color=cp.INK_2, lw=0.5, ls="--")
    for zz, text in labels:  # above the panel, legible on light and dark pages
        ax.text(zz, RLIM + 0.06, text, ha="center", va="bottom", fontsize=9, color=cp.INK, clip_on=False)
    ax.set_title(title, loc="left", fontsize=9, color=cp.INK)
    ax.set_xlim(*ZLIM)
    ax.set_ylim(-RLIM, RLIM)
    ax.set_aspect("equal")
    ax.axis("off")


def electrode_geometries():
    rc = 4.0  # radius of the enclosing cans

    # Single aperture: no field before the plate, and a uniform accelerating field after it, up
    # to a mesh. Guard rings at graded potentials keep that field uniform out to the can.
    pa, zg, pg, t = 1.0, 2.5, 5.0, 0.3
    single = RingBEM()
    single.electrode([(0, -12), (rc, -12), (rc, 0)], pa, n=40, grade=0.5)
    single.electrode(plate(0.0, t), pa, n=30, grade=0.5)
    single.electrode([(0, zg), (rc, zg), (rc, zg + 10), (0, zg + 10)], pg, n=40, grade=0.5)
    for z in np.linspace(t, zg, 14)[1:-1]:
        single.electrode([(rc, z - 0.03), (rc, z + 0.03)], pa + (pg - pa) * (z - t) / (zg - t), n=4)
    single.solve()

    # Immersion lens: two thick apertures, accelerating by a factor six.
    p1, p2 = 1.0, 6.0
    immersion = RingBEM()
    immersion.electrode(plate(-1.0, -0.4), p1, n=30, grade=0.5)
    immersion.electrode(plate(0.4, 1.0), p2, n=30, grade=0.5)
    immersion.electrode([(0, -12), (rc, -12), (rc, -0.1)], p1, n=40, grade=0.5)
    immersion.electrode([(rc, 0.1), (rc, 14), (0, 14)], p2, n=40, grade=0.5)
    immersion.solve()

    # Einzel lens, decelerating, with the middle plate at 0.15 of the outer potential.
    einzel_plates = [(-1.75, -1.25), (-0.5, 0.5), (1.25, 1.75)]
    einzel = RingBEM()
    for (z0, z1), v in zip(einzel_plates, (1.0, 0.15, 1.0)):
        einzel.electrode(plate(z0, z1), v, n=30, grade=0.5)
    einzel.electrode([(0, -12), (rc, -12), (rc, 14), (0, 14)], 1.0, n=60, grade=0.5)
    einzel.solve()

    fig, axes = plt.subplots(3, 1, figsize=(cp.WIDTH / cp.DPI, 540 / cp.DPI), dpi=cp.DPI)
    electrostatic_panel(axes[0], single, [(0.0, t)], np.linspace(1.3, 4.7, 12), "single aperture",
                        [(t / 2, r"$\Phi$"), (zg, "mesh")], mesh=zg)
    electrostatic_panel(axes[1], immersion, [(-1.0, -0.4), (0.4, 1.0)], np.linspace(1.4, 5.6, 12),
                        "immersion lens", [(-0.7, r"$\Phi_1$"), (0.7, r"$\Phi_2$")])
    electrostatic_panel(axes[2], einzel, einzel_plates, np.linspace(0.2, 0.95, 16), "einzel lens",
                        [(-1.5, r"$\Phi_1$"), (0.0, r"$\Phi_2$"), (1.5, r"$\Phi_1$")])
    fig.tight_layout(h_pad=0.6)
    save(fig, "w03_electrode_geometries")


def schiske_field():
    """Schiske's model of the einzel lens for three depths of the potential dip."""
    z = np.linspace(-6, 6, 601)
    fig, ax = plt.subplots(figsize=(cp.WIDTH / cp.DPI, 190 / cp.DPI), dpi=cp.DPI)
    for k2, color in zip((0.25, 0.5, 0.75), (cp.BEAM, cp.BLUE, cp.VIOLET)):
        ax.plot(z, 1 - k2 / (1 + z**2), color=color, lw=1.6, label=f"$k^2 = {k2}$")
    half = 1 - 0.75 / 2
    ax.annotate("", (1, half), (0, half), arrowprops=dict(arrowstyle="<->", color=cp.INK, lw=0.8,
                                                          shrinkA=0, shrinkB=0))
    ax.text(0.5, half + 0.03, "$a$", ha="center", va="bottom", color=cp.INK)
    ax.axhline(1, color=cp.INK_2, lw=0.6, ls="--")
    ax.set_xlim(-6, 6)
    ax.set_ylim(0, 1.08)
    ax.set_xlabel("$z / a$")
    ax.set_ylabel(r"$\varphi(z) / \Phi_0$")
    ax.legend(loc="lower right")
    fig.tight_layout()
    save(fig, "w03_schiske_field")


# --- magnetic lenses -----------------------------------------------------------------------


def magnetic_lens():
    """Half a cross-section of a magnetic lens with its field lines, above Glaser's model of B(z)."""
    gap, coil_r, coil_z, yoke_r, yoke_z = 1.0, (2.6, 4.8), 3.0, 5.6, 4.5
    # Ideal iron: the faces of the two pole pieces are at magnetic scalar potentials +-1/2.
    poles = RingBEM()
    for sign in (1, -1):
        face = [(coil_r[0], -sign * gap), (1.0, -sign * gap), (1.0, -sign * yoke_z), (yoke_r, -sign * yoke_z)]
        poles.electrode(face, sign * 0.5, n=50, grade=0.5)
    poles.solve()

    # Field lines are lines of constant flux through a circle about the axis, F = int B_z r dr.
    r = np.linspace(0, coil_r[0], 120)
    z = np.linspace(-yoke_z, yoke_z, 361)
    rr, zz = np.meshgrid(r, z, indexing="ij")
    bz = -np.gradient(poles.potential(rr, zz), z, axis=1)
    flux = cumulative_trapezoid(bz * rr, r, axis=0, initial=0.0)
    flux = np.where((rr <= 1.0) | (np.abs(zz) <= gap), flux, np.nan)
    levels = np.interp([0.3, 0.55, 0.75, 0.9, 1.05, 1.3, 1.65], r, flux[:, len(z) // 2])

    z_axis = np.linspace(-6, 6, 801)
    b_axis = -poles.axial_derivative(z_axis, 1)
    right = z_axis > 0
    a = np.interp(0.5 * b_axis.max(), b_axis[right][::-1], z_axis[right][::-1])  # half width

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(cp.WIDTH / cp.DPI, 400 / cp.DPI), dpi=cp.DPI,
                                      sharex=True, gridspec_kw={"height_ratios": [6.1, 2.6]})
    yoke = [(-yoke_z, 1), (-yoke_z, yoke_r), (yoke_z, yoke_r), (yoke_z, 1), (gap, 1),
            (gap, coil_r[0]), (coil_z, coil_r[0]), (coil_z, coil_r[1]), (-coil_z, coil_r[1]),
            (-coil_z, coil_r[0]), (-gap, coil_r[0]), (-gap, 1)]
    top.add_patch(Polygon(yoke, color=IRON, alpha=0.75, lw=0))
    top.add_patch(Rectangle((-coil_z + 0.25, coil_r[0] + 0.25), 2 * coil_z - 0.5, coil_r[1] - coil_r[0] - 0.5,
                            facecolor=cp.ORANGE, alpha=0.3, edgecolor=cp.ORANGE, lw=0.8))
    top.contour(zz, rr, flux, levels=levels, colors=cp.BLUE, linewidths=0.9)
    for zc in (-1.6, 0.0, 1.6):
        top.plot(zc, 3.55, "o", ms=8, mfc="none", mec=cp.INK, mew=0.8)
        top.plot(zc, 3.55, "x", ms=5, mec=cp.INK, mew=0.8)
    top.annotate("", (gap, 2.05), (-gap, 2.05), arrowprops=dict(arrowstyle="<->", color=cp.INK, lw=0.8,
                                                              shrinkA=0, shrinkB=0))
    top.text(0, 2.12, "$S$", ha="center", va="bottom", color=cp.INK)
    top.text(-yoke_z, yoke_r + 0.1, "iron", ha="left", va="bottom", fontsize=8, color=cp.INK)
    top.text(-coil_z + 0.45, coil_r[1] - 0.4, "coil", ha="left", va="top", fontsize=8, color=cp.INK)
    top.annotate("", (-5.3, 1.0), (-5.3, 0.0), arrowprops=dict(arrowstyle="<->", color=cp.INK, lw=0.8,
                                                               shrinkA=0, shrinkB=0))
    top.text(-5.45, 0.5, "$R$", ha="right", va="center", color=cp.INK)
    top.axhline(0, color=cp.INK_2, lw=0.6, ls="--")
    top.text(5.9, 0.12, "axis", ha="right", va="bottom", fontsize=8, color=cp.INK)
    top.set_ylim(-0.1, yoke_r + 0.6)
    top.set_aspect("equal")
    top.axis("off")

    bottom.plot(z_axis, 1 / (1 + (z_axis / a) ** 2), color=cp.BLUE, lw=1.6)
    bottom.annotate("", (a, 0.5), (0, 0.5), arrowprops=dict(arrowstyle="<->", color=cp.INK, lw=0.8,
                                                            shrinkA=0, shrinkB=0))
    bottom.text(a / 2, 0.56, "$a$", ha="center", va="bottom", color=cp.INK)
    bottom.axvspan(-gap, gap, color=cp.INK_2, alpha=0.15, lw=0)
    bottom.set_ylim(0, 1.1)
    bottom.set_yticks([0, 0.5, 1])
    bottom.set_ylabel("$B(z) / B_0$")
    bottom.set_xlabel("$z / R$")
    bottom.set_xlim(-6, 6)
    for side in ("top", "right"):
        bottom.spines[side].set_visible(False)
    fig.tight_layout(h_pad=0.1)
    save(fig, "w03_magnetic_lens")
    return a


def uniform_field_helix():
    """Electrons from an on-axis point in a uniform field B along z, at one angle and five azimuths."""
    t = np.linspace(0, 2 * 2 * np.pi, 800)  # cyclotron phase, two periods
    radius, pitch = 0.55, 4.0  # helix radius, and the axial distance per period
    fig = plt.figure(figsize=(cp.WIDTH / cp.DPI, 170 / cp.DPI), dpi=cp.DPI)
    ax = fig.add_axes([-0.06, -0.72, 0.86, 2.3], projection="3d")
    end = fig.add_axes([0.79, 0.04, 0.2, 0.86])
    for k, phase in enumerate(np.linspace(0, 2 * np.pi, 5, endpoint=False)):
        x = radius * (np.sin(t + phase) - np.sin(phase))
        y = radius * (-np.cos(t + phase) + np.cos(phase))
        z = pitch * t / (2 * np.pi)
        color, lw, alpha = (cp.BEAM, 1.7, 1.0) if k == 0 else (cp.BLUE, 0.8, 0.75)
        ax.plot(z, x, y, color=color, lw=lw, alpha=alpha)
        end.plot(x, y, color=color, lw=lw, alpha=alpha)
    zmax = 2 * pitch
    ax.plot([-0.6, zmax + 0.6], [0, 0], [0, 0], color=cp.INK_2, lw=0.6, ls="--")
    for zp in (0, pitch, 2 * pitch):
        ax.scatter([zp], [0], [0], color=cp.INK, s=12, depthshade=False)
    ax.quiver(0.3, 0, 1.5, 1.6, 0, 0, color=cp.INK, lw=0.9, arrow_length_ratio=0.25)
    ax.text(2.1, 0, 1.5, "  $B$", ha="left", va="center", color=cp.INK)
    ax.set_xlim(-0.6, zmax + 0.6)
    ax.set_ylim(-1.2, 1.2)
    ax.set_zlim(-1.2, 1.2)
    ax.set_box_aspect((zmax + 1.2, 2.4, 2.4))
    ax.view_init(elev=22, azim=-60)
    ax.set_axis_off()
    for zp, text in ((0, "object"), (pitch, "image"), (2 * pitch, "image")):  # labels in screen space
        x2, y2, _ = proj3d.proj_transform(zp, 0, 0, ax.get_proj())
        ax.annotate(text, (x2, y2), xytext=(0, -9), textcoords="offset points", ha="center", va="top",
                    fontsize=8, color=cp.INK)
    end.plot(0, 0, "o", color=cp.INK, ms=3)
    end.set_xlim(-1.25, 1.25)
    end.set_ylim(-1.25, 1.25)
    end.set_aspect("equal")
    end.set_title("seen along $z$", fontsize=8, color=cp.INK)
    end.axis("off")
    save(fig, "w03_uniform_field")


if __name__ == "__main__":
    electrode_geometries()
    schiske_field()
    print(f"Glaser half-width of the drawn pole pieces: a = {magnetic_lens():.2f} R")
    uniform_field_helix()
