"""Temperature maps A1 and A2 and the thermal measures of both variants."""

from __future__ import annotations

import json
import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np  # noqa: E402

from config import (  # noqa: E402
    ATOL,
    MAP_TARGET,
    MAXITER,
    RTOL,
    STRUCTURE_OWN,
    STRUCTURE_START,
)
from postprocessing.analysis import objective_metrics  # noqa: E402
from postprocessing.solution import solve_system  # noqa: E402
from solvers import solve_lu  # noqa: E402
from style import (  # noqa: E402
    MAP_HEIGHT_MM,
    MAP_WIDTH_MM,
    apply_style,
    mm_to_inch,
)
from system import BuiltSystem, build_system  # noqa: E402

TITLES = {
    STRUCTURE_START: "A1 · wariant startowy",
    STRUCTURE_OWN: "A2 · wariant własny",
}
HEAT_LOSS = "heat_loss_per_length"
MIN_INSIDE = "min_inside_surface_temperature"


def solve_variant(built: BuiltSystem) -> tuple[np.ndarray, dict]:
    """LU through solve_system, residual check of the original A, b."""
    checked = solve_system(
        built.system.A,
        built.system.b,
        solve_lu,
        rtol=RTOL,
        atol=ATOL,
        maxiter=MAXITER,
    )
    if not checked.successful:
        raise RuntimeError(
            f"{built.structure_name}: status {checked.result.status},"
            f" residual {checked.residual_norm:.3g}."
        )
    x = np.asarray(checked.result.x, dtype=np.float64)
    metrics = objective_metrics(built.system, x)
    return x, {
        "n": built.n,
        "nnz": built.nnz,
        "residual_norm": checked.residual_norm,
        "relative_residual": checked.relative_residual,
        "residual_passed": checked.residual_passed,
        "heat_loss_per_length": metrics[HEAT_LOSS]["value"],
        "min_inside_surface_temperature": metrics[MIN_INSIDE]["value"],
    }


def draw_maps(
    built: list[BuiltSystem],
    fields: list[np.ndarray],
    limits: tuple[float, float],
    path: Path,
) -> None:
    """Two maps with one colour scale, mm axes, vector PDF (docs 3.6)."""
    import matplotlib.pyplot as plt
    import matplotlib.tri as mtri
    from matplotlib.ticker import MaxNLocator

    apply_style()
    figure, axes = plt.subplots(
        1,
        2,
        figsize=(mm_to_inch(MAP_WIDTH_MM), mm_to_inch(MAP_HEIGHT_MM)),
        sharey=True,
        layout="constrained",
    )
    try:
        field = None
        for axis, item, temperature in zip(axes, built, fields):
            points = item.system.mesh.points * 1000
            triangles = mtri.Triangulation(
                points[:, 0], points[:, 1], item.system.mesh.triangles
            )
            # Explicit triangles keep holes and separate parts of the domain.
            field = axis.tripcolor(
                triangles,
                temperature,
                shading="gouraud",
                cmap="viridis",
                vmin=limits[0],
                vmax=limits[1],
                rasterized=False,
            )
            axis.set(
                title=TITLES[item.structure_name],
                xlabel="x [mm]",
                aspect="equal",
            )
        axes[0].set_ylabel("y [mm]")
        colour_bar = figure.colorbar(field, ax=axes, label="Temperatura [°C]")
        colour_bar.locator = MaxNLocator(nbins=5)
        colour_bar.update_ticks()
        colour_bar.solids.set_rasterized(False)
        colour_bar.solids.set_edgecolor("face")
        path.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(path, format="pdf")
    finally:
        plt.close(figure)


def changed_parameter() -> dict:
    """The one PARAMETERS entry that differs between the two variants."""
    start = import_module(f"structures.{STRUCTURE_START}").PARAMETERS
    own = import_module(f"structures.{STRUCTURE_OWN}").PARAMETERS
    names = [name for name in start if start[name] != own[name]]
    if len(names) != 1:
        raise RuntimeError(f"Expected one changed parameter, got {names}.")
    return {"name": names[0], "start": start[names[0]], "own": own[names[0]]}


def make_maps(path: Path, target_nodes: int = MAP_TARGET) -> dict:
    """Solves both variants, draws A1_A2.pdf (Projekt_2.pdf p. 4, sec. 5.2)."""
    built = [
        build_system(name, target_nodes)
        for name in (STRUCTURE_START, STRUCTURE_OWN)
    ]
    solved = [solve_variant(item) for item in built]
    fields = [
        item.system.restore(x) for item, (x, _) in zip(built, solved)
    ]
    limits = (
        float(min(field.min() for field in fields)),
        float(max(field.max() for field in fields)),
    )
    draw_maps(built, fields, limits, path)
    start, own = solved[0][1], solved[1][1]
    return {
        "target_nodes": target_nodes,
        "temperature_limits": list(limits),
        "changed_parameter": changed_parameter(),
        "start": start,
        "own": own,
        "gain": {
            "heat_loss_per_length": own[HEAT_LOSS] - start[HEAT_LOSS],
            "min_inside_surface_temperature": (
                own[MIN_INSIDE] - start[MIN_INSIDE]
            ),
            "heat_loss_relative_percent": (
                100.0 * (own[HEAT_LOSS] - start[HEAT_LOSS]) / start[HEAT_LOSS]
            ),
        },
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python study/maps.py <output.pdf>")
    print(json.dumps(make_maps(Path(sys.argv[1])), indent=2))
