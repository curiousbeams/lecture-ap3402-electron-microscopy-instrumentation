"""Plotting and widget helpers shared by the AP3402 notebooks (after the em-ray-tracer playground).

Only presentation lives here. Every em-ray-tracer call is made in the notebooks themselves,
so what the package does can be read there without opening this file.
"""

import os
from pathlib import Path

import ipywidgets
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, Rectangle

# One width for every widget, matched to the site theme's content column, with every panel and
# control derived from it so the layout stays consistent if the theme changes.
WIDTH = 615
DPI = 72

# The figures are transparent, so the page shows through, and students read the site in both
# light and dark mode. Mid-grey ink stays legible on either background.
INK = "#808080"  # text
INK_2 = "#8c8c8c"  # axes, ticks and guides
FAINT = "#8c8c8c"  # grids and outlines that should recede (drawn with transparency)

# The lab's ordered categorical colours, as in the em-widgets kit: the beam green, the accent
# blue, an orange and a violet. The orange is stepped into the dark-mode lightness band.
# Checked as a set against a dark surface: every pair clears the normal-vision floor, but green
# and orange are close for deuteranopes (Delta E 6.3), so wherever the two meet they also
# differ by panel, line style or label.
BEAM = "#00b863"
BLUE = "#04a1cd"
ORANGE = "#e57d33"
VIOLET = "#7b52d3"
SERIES = (BEAM, BLUE, ORANGE, VIOLET)

STYLE = {"description_width": "initial"}
FIGURES = Path(__file__).resolve().parent.parent / "figures"


def style() -> None:
    """Transparent figures with light ink, and the series colours in their fixed order."""
    plt.rcParams.update(
        {
            "figure.facecolor": "none",
            "axes.facecolor": "none",
            "savefig.facecolor": "none",
            "savefig.transparent": True,
            "font.size": 9,
            "axes.titlesize": 9,
            "axes.labelsize": 9,
            "legend.fontsize": 8,
            "legend.frameon": False,
            "text.color": INK,
            "axes.labelcolor": INK,
            "axes.edgecolor": INK_2,
            "xtick.color": INK_2,
            "ytick.color": INK_2,
            "xtick.labelcolor": INK,
            "ytick.labelcolor": INK,
            "grid.color": FAINT,
            "grid.alpha": 0.35,
            "grid.linewidth": 0.6,
            "contour.negative_linestyle": "solid",
            "lines.linewidth": 1.0,
            "axes.prop_cycle": plt.cycler(color=SERIES),
        }
    )


def figure(height: int, width: int = WIDTH, **subplots):
    """A figure for an ipympl canvas, sized in pixels, with the canvas chrome hidden."""
    with plt.ioff():
        fig, axes = plt.subplots(figsize=(width / DPI, height / DPI), dpi=DPI, **subplots)
    canvas = fig.canvas
    canvas.header_visible = False
    canvas.footer_visible = False
    canvas.toolbar_visible = False
    canvas.resizable = False
    canvas.capture_scroll = False
    canvas.layout.width = f"{width}px"
    return fig, axes


def layout(width: int, height: int = 30) -> ipywidgets.Layout:
    return ipywidgets.Layout(width=f"{width}px", height=f"{height}px")


def slider(description, value, low, high, step, width=WIDTH // 2, label_width=None, fmt=".3g",
           continuous=True):
    """A float slider with its label beside it.

    Left to itself, each label takes the width its text needs and the track gets what is left,
    so sliders in one group end up with tracks of different lengths. ``label_width`` fixes the
    label's width in pixels, so that a group lines up.
    """
    style = STYLE if label_width is None else {"description_width": f"{label_width}px"}
    return ipywidgets.FloatSlider(
        value=value,
        min=low,
        max=high,
        step=step,
        description=description,
        readout_format=fmt,
        continuous_update=continuous,
        style=style,
        layout=layout(width),
    )


def toggles(options, value, width=WIDTH, description=""):
    """A row of toggle buttons that share ``width`` between them."""
    return ipywidgets.ToggleButtons(
        options=options,
        value=value,
        description=description,
        style={"button_width": f"{width // len(options) - 6}px", **STYLE},
        layout=ipywidgets.Layout(width=f"{width}px"),
    )


def readout(width: int = WIDTH) -> ipywidgets.HTML:
    """A line of text under a figure, for numbers the figure doesn't show."""
    return ipywidgets.HTML(layout=ipywidgets.Layout(width=f"{width}px"))


def stack(*rows, width: int = WIDTH) -> ipywidgets.VBox:
    """The widget the page embeds: rows of controls, then the figure, centred."""
    return ipywidgets.VBox(
        list(rows), layout=ipywidgets.Layout(align_items="center", width=f"{width + 10}px")
    )


def save_placeholder(fig, name: str) -> None:
    """Write the widget's opening figure as the page's static placeholder.

    Only when ``COURSE_PLACEHOLDERS`` is set (``scripts/make_placeholders.py``), so that
    running a notebook never touches the site's figures by accident.
    """
    if os.environ.get("COURSE_PLACEHOLDERS"):
        fig.savefig(FIGURES / f"{name}_placeholder.png", dpi=2 * DPI, transparent=True)


# --- column drawings, z pointing down as in a microscope -----------------------------------


def draw_lens(ax, z, half_width, height, label=None, color=INK_2, label_x=None):
    """A lens as a flat ellipse across the column, named at its right."""
    ax.add_patch(
        Ellipse((0, z), 2 * half_width, height, facecolor="none", edgecolor=color, lw=1.2)
    )
    if label:
        ax.annotate(
            label, (label_x if label_x is not None else half_width, z), xytext=(4, 0),
            textcoords="offset points", ha="left", va="center", fontsize=8, color=INK,
            annotation_clip=False,
        )


def draw_aperture(ax, z, radius, extent, label=None, thickness=None):
    """An aperture as two plates leaving a hole of ``radius``."""
    thickness = thickness if thickness is not None else 0.004 * (ax.get_ylim()[0] or 1)
    for x0 in (-extent, radius):
        ax.add_patch(
            Rectangle((x0, z - thickness / 2), extent - radius, thickness, color=INK_2, lw=0)
        )
    if label:
        ax.annotate(
            label, (extent, z), xytext=(4, 0), textcoords="offset points", ha="left",
            va="center", fontsize=8, color=INK, annotation_clip=False,
        )


def draw_plane(ax, z, extent, label=None, style="-", color=INK_2, lw=2.0):
    """A specimen, detector or recording plane as a bar across the column."""
    ax.plot([-extent, extent], [z, z], style, color=color, lw=lw, solid_capstyle="butt")
    if label:
        ax.annotate(
            label, (extent, z), xytext=(4, 0), textcoords="offset points", ha="left",
            va="center", fontsize=8, color=INK, annotation_clip=False,
        )


def ray_segments(z, x, alive):
    """Rays as polylines that stop where they die, with the first dead sample kept so a ray
    visibly ends on the plate that stopped it. ``z`` (K,), ``x`` and ``alive`` (K, N)."""
    was_alive = np.vstack([alive[:1], alive[:-1]])
    return np.where(was_alive, x, np.nan)


def code(source: str, width: int = WIDTH) -> ipywidgets.HTML:
    """A block of Python, highlighted (on its own dark background)."""
    from pygments import highlight
    from pygments.formatters import HtmlFormatter
    from pygments.lexers import PythonLexer

    body = highlight(source, PythonLexer(), HtmlFormatter(noclasses=True, style="monokai"))
    return ipywidgets.HTML(
        f'<div style="font-size:11px; line-height:1.35">{body}</div>',
        layout=ipywidgets.Layout(width=f"{width}px"),
    )


# Inverse CIECAM02 under colorspacious's sRGB viewing conditions, as in the em-widgets kit
# (kit/color.js, checked there against colorspacious 1.1.2), so the figures and the widgets
# colour a complex wave the same way: amplitude as lightness, phase as hue.
_CAM = dict(c=0.69, N_c=1.0, F_L=0.27313053667320736, n=0.2, z=1.9272135954999579,
            N_bb=1.0003040045593807, N_cb=1.0003040045593807, A_w=25.515986669780446,
            D_RGB=np.array([1.0444367755899502, 0.9715728131498355, 0.9332914123252806]))
_M_CAT02 = np.array([[0.7328, 0.4296, -0.1624], [-0.7036, 1.6975, 0.0061], [0.003, 0.0136, 0.9834]])
_M_HPE = np.array([[0.38971, 0.68898, -0.07868], [-0.22981, 1.1834, 0.04641], [0.0, 0.0, 1.0]])
_M_XYZ_TO_LINEAR = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.204, 1.057]])
_M_AB = np.array([[460, 451, 288], [460, -891, -261], [460, -220, -6300]]) / 1403


def jch_to_srgb(J, C, h):
    """CIECAM02 lightness J (0-100), chroma C and hue h (degrees) to sRGB, unclipped, shape (..., 3)."""
    J, C, h = np.broadcast_arrays(*(np.asarray(v, float) for v in (J, C, h)))
    k = _CAM
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (C / (np.sqrt(J / 100) * (1.64 - 0.29 ** k["n"]) ** 0.73)) ** (1 / 0.9)
        hr = np.radians(h)
        e_t = 0.25 * (np.cos(hr + 2) + 3.8)
        A = k["A_w"] * (J / 100) ** (1 / (k["c"] * k["z"]))
        p1 = (50000 / 13) * k["N_c"] * k["N_cb"] * e_t / t
        p2 = A / k["N_bb"] + 0.305
        p3 = 21 / 20
        s, co = np.sin(hr), np.cos(hr)
        num = p2 * (2 + p3) * (460 / 1403)
        d2, d3 = (2 + p3) * (220 / 1403), -27 / 1403 + p3 * (6300 / 1403)
        use_sin = np.abs(s) >= np.abs(co)
        b_s = num / (p1 / s + d2 * (co / s) + d3)
        a_c = num / (p1 / co + d2 + d3 * (s / co))
        a = np.where(use_sin, b_s * co / s, a_c)
        b = np.where(use_sin, b_s, a_c * s / co)
    a, b = np.nan_to_num(a), np.nan_to_num(b)  # zero chroma: t = 0, p1 infinite
    rgb_a = np.stack([p2, a, b], axis=-1) @ _M_AB.T
    d = rgb_a - 0.1
    rgb_p = np.sign(d) * (100 / k["F_L"]) * (27.13 * np.abs(d) / (400 - np.abs(d))) ** (1 / 0.42)
    rgb = rgb_p @ (_M_CAT02 @ np.linalg.inv(_M_HPE)).T / k["D_RGB"]
    linear = (rgb @ np.linalg.inv(_M_CAT02).T / 100) @ _M_XYZ_TO_LINEAR.T
    out = np.where(linear <= 0.0031308, 12.92 * linear, 1.055 * np.abs(linear) ** (1 / 2.4) - 0.055)
    return np.where((J > 0)[..., None], out, 0.0)


def complex_rgb(z, vmax=None):
    """A complex array as an RGB image, as the em-widgets draw it: the amplitude, scaled to vmax
    (default its maximum), sets the lightness and the phase the hue, at a chroma tied to the
    lightness, so equal steps of phase look equally different."""
    amplitude = np.abs(z) / (np.abs(z).max() if vmax is None else vmax)
    J = np.clip(amplitude, 0, 1) * 61.5
    C = np.minimum(98 * J / 123, 110)
    return np.clip(jch_to_srgb(J, C, np.degrees(np.angle(z)) + 180), 0, 1)
