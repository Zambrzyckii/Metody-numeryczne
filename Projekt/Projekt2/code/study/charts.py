"""Charts B1, C1, D1 and D1_CG, docs/requirements-charts.md 3.6."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np  # noqa: E402

from export import METHODS, sci_math  # noqa: E402
from style import (  # noqa: E402
    ANNOTATION_SIZE,
    FAILED_MARKER,
    FAILED_MARKER_SIZE,
    FAILED_MARKER_WIDTH,
    FULL_WIDTH_MM,
    LABEL_SIZE,
    MARKER_SIZE,
    METHOD_STYLES,
    MN_GRID,
    MN_TEXT,
    THRESHOLD_STYLE,
    apply_style,
    failed_label,
    mm_to_inch,
)

SINGLE_HEIGHT_MM = 58.0
STACKED_HEIGHT_MM = 64.0
# Stacked D1 when the iteration counts differ by more than this factor.
STACKED_RATIO = 10.0
# D1_CG gets a logarithmic iteration axis when CG needs this factor fewer
# iterations than the slowest method (docs 3.6, "orders of magnitude").
LOG_AXIS_RATIO = 10.0
# Vertical offset in pt of the "j = ..." labels below the threshold line, so
# that the labels of neighbouring curves do not overlap.
LABEL_OFFSETS = {"Jacobi": -27, "Gauss-Seidel": -14, "CG": -14}
LEGEND_NAMES = {
    "LU": "LU",
    "Jacobi": "Jacobi",
    "Gauss-Seidel": "Gauss-Seidel",
    "CG": "CG (eksperyment)",
}
NBSP = " "


def plain_int(value: int) -> str:
    """Integer, no-break space separator from five digits (as format_int)."""
    number = int(value)
    if abs(number) < 10_000:
        return str(number)
    return f"{number:,}".replace(",", NBSP)


def plain_decimal(value: float, _position: int | None = None) -> str:
    """Tick label without exponent and with a decimal comma."""
    text = np.format_float_positional(value, trim="-")
    return text.replace(".", ",")


def integer_tick(value: float, _position: int | None = None) -> str:
    """Integer tick label with the separator of the annotations."""
    if value < 1:
        return plain_decimal(value)
    return plain_int(round(value))


def use_integer_ticks(axis_side) -> None:
    """Integer labels on a linear axis, axis_side is axis.xaxis or .yaxis."""
    from matplotlib.ticker import FuncFormatter

    axis_side.set_major_formatter(FuncFormatter(integer_tick))


def new_figure(height_mm: float, rows: int = 1):
    """Figure of the exact slide size, constrained layout, no tight bbox."""
    import matplotlib.pyplot as plt

    apply_style()
    figure, axes = plt.subplots(
        rows,
        1,
        figsize=(mm_to_inch(FULL_WIDTH_MM), mm_to_inch(height_mm)),
        layout="constrained",
    )
    for axis in np.atleast_1d(axes):
        axis.set_axisbelow(True)
        axis.grid(True, axis="y", color=MN_GRID, linewidth=0.6)
    return figure, axes


def save(figure, path: Path) -> Path:
    """Writes a vector PDF at the figure size and closes the figure."""
    import matplotlib.pyplot as plt

    path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(path, format="pdf")
    plt.close(figure)
    return path


def method_handle(method: str):
    """Legend handle with the line style and marker of a method role."""
    from matplotlib.lines import Line2D

    style = METHOD_STYLES[method]
    return Line2D(
        [], [], color=style["color"], linestyle=style["linestyle"],
        linewidth=style["linewidth"], marker=style["marker"],
        markersize=MARKER_SIZE, label=LEGEND_NAMES[method],
    )


def failed_handle(label: str = "bieg przerwany, status obok"):
    """Legend entry of the shared failed-run cross (style.py)."""
    from matplotlib.lines import Line2D

    return Line2D(
        [], [], color=MN_TEXT, linestyle="none", marker=FAILED_MARKER,
        markersize=FAILED_MARKER_SIZE, markeredgewidth=FAILED_MARKER_WIDTH,
        label=label,
    )


def draw_points(axis, method, xs, ys, failed, texts) -> None:
    """Markers of one series, failed runs as the shared cross with text."""
    style = METHOD_STYLES[method]
    ok = [i for i, flag in enumerate(failed) if not flag]
    bad = [i for i, flag in enumerate(failed) if flag]
    axis.plot(
        [xs[i] for i in ok], [ys[i] for i in ok], linestyle="none",
        marker=style["marker"], color=style["color"], markersize=MARKER_SIZE,
    )
    axis.plot(
        [xs[i] for i in bad], [ys[i] for i in bad], linestyle="none",
        marker=FAILED_MARKER, color=style["color"],
        markersize=FAILED_MARKER_SIZE, markeredgewidth=FAILED_MARKER_WIDTH,
    )
    for i in bad:
        axis.annotate(
            texts[i], (xs[i], ys[i]), xytext=(5, -10),
            textcoords="offset points", fontsize=ANNOTATION_SIZE,
            color=style["color"],
        )


def set_n_axis(axis, ns: list[int], any_failed: bool = False) -> None:
    """Log N axis with ticks at the real N, room for a failed-run label."""
    from matplotlib.ticker import NullLocator

    axis.set_xscale("log")
    axis.set_xticks(ns, labels=[str(n) for n in ns])
    axis.xaxis.set_minor_locator(NullLocator())
    axis.set_xlim(min(ns) / 1.12, max(ns) * (1.35 if any_failed else 1.12))
    axis.set_xlabel("N (liczba niewiadomych)", fontsize=LABEL_SIZE)


def set_log_ticks(
    axis, which: str, subs=(1.0, 2.0, 5.0), integers: bool = False
) -> None:
    """Log axis with plain tick labels, decimal comma or integers."""
    from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter

    target = axis.yaxis if which == "y" else axis.xaxis
    target.set_major_locator(LogLocator(base=10, subs=subs, numticks=20))
    target.set_major_formatter(
        FuncFormatter(integer_tick if integers else plain_decimal)
    )
    target.set_minor_formatter(NullFormatter())


def chart_b1(study: dict, path: Path) -> Path:
    """B1, total time against N, log-log (Projekt_2.pdf p. 4, sec. 5.3)."""
    meshes = study["meshes"]
    figure, axis = new_figure(SINGLE_HEIGHT_MM)
    ns = [mesh["n"] for mesh in meshes]
    every_time = []
    any_failed = False
    for method in METHODS:
        runs = [mesh["runs"][method] for mesh in meshes]
        times = [run["time_total"] for run in runs]
        failed = [not run["successful"] for run in runs]
        style = METHOD_STYLES[method]
        axis.plot(
            ns, times, color=style["color"], linestyle=style["linestyle"],
            linewidth=style["linewidth"],
        )
        draw_points(
            axis, method, ns, times, failed,
            [failed_label(run["status"]) for run in runs],
        )
        every_time += times
        any_failed = any_failed or any(failed)
    axis.set_yscale("log")
    set_log_ticks(axis, "y")
    set_n_axis(axis, ns, any_failed)
    axis.set_ylim(min(every_time) / 2.5, max(every_time) * 2.5)
    axis.set_ylabel("Czas całkowity [s]", fontsize=LABEL_SIZE)
    axis.set_title("B1", loc="left")
    handles = [method_handle(method) for method in METHODS]
    if any_failed:
        handles.append(failed_handle("bieg przerwany, czas do przerwania"))
    axis.legend(handles=handles, loc="upper left", ncols=2)
    return save(figure, path)


def chart_c1(study: dict, path: Path) -> Path:
    """C1, iterations against N with thresholds (sec. 5.4)."""
    meshes = study["meshes"]
    context = study["context"]
    figure, axis = new_figure(SINGLE_HEIGHT_MM)
    ns = [mesh["n"] for mesh in meshes]
    values = []
    any_failed = False
    for method in ("Jacobi", "Gauss-Seidel"):
        runs = [mesh["runs"][method] for mesh in meshes]
        iterations = [run["iterations"] for run in runs]
        failed = [not run["successful"] for run in runs]
        style = METHOD_STYLES[method]
        axis.plot(
            ns, iterations, color=style["color"],
            linestyle=style["linestyle"], linewidth=style["linewidth"],
        )
        draw_points(
            axis, method, ns, iterations, failed,
            [failed_label(run["status"]) for run in runs],
        )
        values += iterations
        any_failed = any_failed or any(failed)
    limit = context["maxiter"]
    log_scale = max(values) / min(values) > 10
    if log_scale:
        axis.set_yscale("log")
        set_log_ticks(axis, "y", integers=True)
        axis.set_ylim(min(values) / 1.6, limit * 1.8)
    else:
        use_integer_ticks(axis.yaxis)
        axis.set_ylim(0, limit * 1.08)
    axis.axhline(limit, **THRESHOLD_STYLE)
    axis.annotate(
        f"limit iteracji = {plain_int(limit)}", (1, limit),
        xycoords=("axes fraction", "data"), xytext=(-3, 3),
        textcoords="offset points", ha="right", va="bottom",
        fontsize=ANNOTATION_SIZE,
    )
    set_n_axis(axis, ns, any_failed)
    axis.set_ylabel("Liczba iteracji [iter.]", fontsize=LABEL_SIZE)
    axis.set_title("C1", loc="left")
    # The effective threshold is rtol * ||b||_2 on every mesh when this holds,
    # so the legend title can name rtol alone (docs 3.6, v2.6).
    rtol_rules = all(
        context["rtol"] * mesh["b_norm"] >= context["atol"] for mesh in meshes
    )
    legend_options = {}
    if rtol_rules:
        legend_options = {
            "title": f"kryterium $\\eta_j \\leq {sci_math(context['rtol'])}$",
            "title_fontsize": ANNOTATION_SIZE,
        }
    else:
        axis.text(
            0.02, 0.97,
            f"$\\mathrm{{rtol}}={sci_math(context['rtol'])}$, "
            f"$\\mathrm{{atol}}={sci_math(context['atol'])}$\n"
            "próg $\\max(\\mathrm{atol},\\ \\mathrm{rtol}\\,\\|b\\|_2)$, "
            f"limit {plain_int(limit)}",
            transform=axis.transAxes, ha="left", va="top",
            fontsize=ANNOTATION_SIZE,
            bbox={"boxstyle": "square,pad=0.3", "facecolor": "white",
                  "edgecolor": MN_GRID, "linewidth": 0.8},
        )
    handles = [method_handle(m) for m in ("Jacobi", "Gauss-Seidel")]
    if any_failed:
        handles.append(failed_handle("bieg przerwany, iteracje do przerwania"))
    axis.legend(handles=handles, loc="lower right", **legend_options)
    return save(figure, path)


def relative_curve(run: dict, b_norm: float, start: int = 0):
    """Arrays j and eta_j = ||b - A x_j||_2 / ||b||_2 of a history run."""
    data = np.array(run["history"], dtype=float)
    data = data[data[:, 0] >= start]
    return data[:, 0], data[:, 1] / b_norm


def draw_curves(
    axis, history: dict, methods, start: int = 0, floor_decades: int = 3
) -> None:
    """Curves with the threshold line and the marker where eta <= eps."""
    b_norm = history["b_norm"]
    for method in methods:
        run = history["runs"][method]
        style = METHOD_STYLES[method]
        j, eta = relative_curve(run, b_norm, start)
        axis.plot(
            j, eta, color=style["color"], linestyle=style["linestyle"],
            linewidth=style["linewidth"],
        )
        if run["first_below"] is not None and run["first_below"] >= start:
            index = int(np.searchsorted(j, run["first_below"]))
            axis.plot(
                [j[index]], [eta[index]], linestyle="none",
                marker=style["marker"], color=style["color"],
                markersize=MARKER_SIZE,
            )
            axis.annotate(
                f"j = {plain_int(run['first_below'])}", (j[index], eta[index]),
                xytext=(4, LABEL_OFFSETS[method]), textcoords="offset points",
                ha="right", fontsize=ANNOTATION_SIZE, color=style["color"],
            )
        elif run["first_below"] is None:
            axis.plot(
                [j[-1]], [eta[-1]], linestyle="none", marker=FAILED_MARKER,
                color=style["color"], markersize=FAILED_MARKER_SIZE,
                markeredgewidth=FAILED_MARKER_WIDTH,
            )
            axis.annotate(
                failed_label(
                    run["status"], f"j = {plain_int(run['iterations'])}"
                ),
                (j[-1], eta[-1]), xytext=(4, LABEL_OFFSETS[method]),
                textcoords="offset points", ha="right",
                fontsize=ANNOTATION_SIZE, color=style["color"],
            )
    axis.axhline(history["eps"], **THRESHOLD_STYLE)
    axis.set_yscale("log")
    axis.set_ylim(history["eps"] / 10.0**floor_decades, 3.0)
    axis.set_ylabel(
        "Residuum względne $\\eta_j$ [1]", fontsize=LABEL_SIZE
    )


def d1_legend(
    axis, history: dict, methods, loc: str = "upper right", ncols: int = 1
):
    """Legend with the methods and the threshold value."""
    from matplotlib.lines import Line2D

    handles = [method_handle(m) for m in methods]
    for handle in handles:
        handle.set_marker("")
    handles.append(Line2D(
        [], [], label=f"próg $\\varepsilon = {sci_math(history['eps'])}$",
        **THRESHOLD_STYLE,
    ))
    if any(history["runs"][m]["first_below"] is None for m in methods):
        handles.append(failed_handle())
    axis.legend(handles=handles, loc=loc, ncols=ncols)


def chart_d1(study: dict, path: Path) -> Path:
    """D1, eta_j against j, linear j axis (Projekt_2.pdf p. 4, sec. 5.5)."""
    history = study["history"]
    methods = ("Jacobi", "Gauss-Seidel")
    counts = [history["runs"][m]["iterations"] for m in methods]
    stacked = max(counts) / max(min(counts), 1) > STACKED_RATIO
    if not stacked:
        figure, axis = new_figure(SINGLE_HEIGHT_MM)
        draw_curves(axis, history, methods)
        axis.set_xlim(0, max(counts) * 1.04)
        use_integer_ticks(axis.xaxis)
        axis.set_xlabel("Numer iteracji $j$ [iter.]", fontsize=LABEL_SIZE)
        axis.set_title("D1", loc="left")
        d1_legend(axis, history, methods)
        return save(figure, path)
    figure, (top, bottom) = new_figure(STACKED_HEIGHT_MM, rows=2)
    for axis, limit in ((top, max(counts)), (bottom, min(counts))):
        draw_curves(axis, history, methods)
        axis.set_xlim(0, limit * 1.04)
        use_integer_ticks(axis.xaxis)
    top.set_title("D1", loc="left")
    top.set_ylabel("")
    bottom.set_xlabel("Numer iteracji $j$ [iter.]", fontsize=LABEL_SIZE)
    figure.supylabel("Residuum względne $\\eta_j$ [1]", fontsize=LABEL_SIZE)
    bottom.set_ylabel("")
    d1_legend(top, history, methods)
    return save(figure, path)


def chart_d1_cg(study: dict, path: Path) -> Path:
    """D1_CG, CG with Jacobi and Gauss-Seidel, log eta axis (Table 3)."""
    history = study["history"]
    methods = ("Jacobi", "Gauss-Seidel", "CG")
    counts = {m: history["runs"][m]["iterations"] for m in methods}
    slowest = max(counts["Jacobi"], counts["Gauss-Seidel"])
    log_axis = slowest / max(counts["CG"], 1) >= LOG_AXIS_RATIO
    figure, axis = new_figure(SINGLE_HEIGHT_MM)
    # Five decades below the threshold leave room for the legend, which
    # sits there so that it covers no curve.
    draw_curves(
        axis, history, methods, start=1 if log_axis else 0, floor_decades=5
    )
    if log_axis:
        axis.set_xscale("log")
        set_log_ticks(axis, "x", subs=(1.0,), integers=True)
        axis.set_xlim(1, max(counts.values()) * 2.2)
    else:
        axis.set_xlim(0, max(counts.values()) * 1.04)
        use_integer_ticks(axis.xaxis)
    axis.set_xlabel("Numer iteracji $j$ [iter.]", fontsize=LABEL_SIZE)
    d1_legend(axis, history, methods, loc="lower left", ncols=2)
    return save(figure, path)


def make_charts(study: dict, directory: Path) -> list[Path]:
    """B1, C1, D1 and D1_CG into the directory, returns the paths."""
    return [
        chart_b1(study, directory / "B1.pdf"),
        chart_c1(study, directory / "C1.pdf"),
        chart_d1(study, directory / "D1.pdf"),
        chart_d1_cg(study, directory / "D1_CG.pdf"),
    ]
