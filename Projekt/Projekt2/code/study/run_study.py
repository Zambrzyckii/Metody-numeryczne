"""Entry point of the study, docs/requirements-code.md 4.2 and 4.4.

python study/run_study.py writes the whole study into out/.
python study/run_study.py --quick --out DIR runs the smallest mesh only.
python study/run_study.py --charts-only redraws the four study charts from
out/results without measuring.
"""

from __future__ import annotations

import argparse
import platform
import sys
from pathlib import Path
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib  # noqa: E402
import numpy as np  # noqa: E402
import scipy  # noqa: E402

from charts import make_charts  # noqa: E402
from config import (  # noqa: E402
    ATOL,
    DIVERGENCE_FACTOR,
    HISTORY_TOLERANCE,
    LU_RATIO_RANGE,
    MAXITER,
    MESH_TARGETS,
    OUT_DIR,
    REPEATS,
    REPEATS_FAILED,
    REPEATS_LARGEST,
    RTOL,
    STAGNATION_MARGIN,
    STAGNATION_WINDOW,
    STRUCTURE_OWN,
    STRUCTURE_START,
)
from export import (  # noqa: E402
    METHODS,
    load_study,
    speedup,
    write_results,
    write_tex,
)
from maps import make_maps  # noqa: E402
from postprocessing.solution import solve_system  # noqa: E402
from solvers import (  # noqa: E402
    solve_cg,
    solve_gauss_seidel,
    solve_jacobi,
    solve_lu,
)
from system import BuiltSystem, build_system  # noqa: E402
from timing import time_lu_split, time_solver  # noqa: E402

SOLVERS = {
    "LU": solve_lu,
    "Jacobi": solve_jacobi,
    "Gauss-Seidel": solve_gauss_seidel,
    "CG": solve_cg,
}
HISTORY_METHODS = ("Jacobi", "Gauss-Seidel", "CG")
MESH_LABELS = "ABCD"


def cpu_model() -> str:
    """Processor name from /proc/cpuinfo, else what platform reports."""
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown processor"


def run_context(repeats: tuple[int, int, int], quick: bool) -> dict:
    """Versions, machine and settings of the run (docs 4.4, 4.5)."""
    import gmsh

    return {
        "quick": quick,
        "global_warmup": True,
        "machine": (
            f"{cpu_model()}, {platform.machine()},"
            f" {platform.system()} {platform.release()}"
        ),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "matplotlib": matplotlib.__version__,
        "gmsh": gmsh.__version__,
        "repeats": repeats[0],
        "repeats_largest": repeats[1],
        "repeats_failed": repeats[2],
        "maxiter": MAXITER,
        "rtol": RTOL,
        "atol": ATOL,
        "divergence_factor": DIVERGENCE_FACTOR,
        "stagnation_window": STAGNATION_WINDOW,
        "stagnation_margin": STAGNATION_MARGIN,
        "lu_ratio_range": list(LU_RATIO_RANGE),
        "history_tolerance": HISTORY_TOLERANCE,
        "structure_own": STRUCTURE_OWN,
        "structure_start": STRUCTURE_START,
        "mesh_targets": list(MESH_TARGETS),
    }


def global_warmup(built: BuiltSystem) -> None:
    """One untimed pass of every timed code path, nothing is recorded.

    In a fresh process the first measured call is slower (imports, caches,
    allocator), which inflated t_total,LU on the first mesh and showed up in
    the LU split cross-check. The per-method warm-up inside timing.py stays.
    """
    A, b = built.system.A, built.system.b
    kwargs = {"rtol": RTOL, "atol": ATOL}
    time_lu_split(A, b, repeats=1, **kwargs)
    for solver in (solve_jacobi, solve_gauss_seidel, solve_cg, solve_lu):
        time_solver(A, b, solver, repeats=1, maxiter=MAXITER, **kwargs)


def measure_mesh(
    built: BuiltSystem, label: str, repeats: int
) -> dict:
    """All four methods on one A, b, timing with history off (sec. 5.3)."""
    A, b = built.system.A, built.system.b
    kwargs = {"rtol": RTOL, "atol": ATOL}
    runs = {"LU": time_lu_split(A, b, repeats=repeats, **kwargs).as_dict()}
    for method in ("Jacobi", "Gauss-Seidel", "CG"):
        runs[method] = time_solver(
            A, b, SOLVERS[method], repeats=repeats, maxiter=MAXITER, **kwargs
        ).as_dict()
    through_solver = time_solver(
        A, b, solve_lu, repeats=repeats, maxiter=MAXITER, **kwargs
    ).as_dict()
    split_ratio = runs["LU"]["time_total"] / through_solver["time_total"]
    mesh = {
        "label": label,
        "target_nodes": built.target_nodes,
        "n": built.n,
        "nnz": built.nnz,
        "b_norm": float(np.linalg.norm(b)),
        "runs": runs,
        "lu_solve_system": through_solver,
        "lu_split_ratio": split_ratio,
        "lu_split_ratio_in_range": (
            LU_RATIO_RANGE[0] <= split_ratio <= LU_RATIO_RANGE[1]
        ),
    }
    mesh["speedups"] = {method: speedup(mesh, method) for method in METHODS}
    return mesh


def history_run(built: BuiltSystem, method: str, timing: dict) -> dict:
    """Separate call with record_history=True for D1 (sec. 5.3, 5.5)."""
    checked = solve_system(
        built.system.A,
        built.system.b,
        SOLVERS[method],
        rtol=RTOL,
        atol=ATOL,
        maxiter=MAXITER,
        record_history=True,
    )
    history = checked.result.history
    last_norm = history[-1][1]
    matches = abs(last_norm - checked.residual_norm) <= (
        HISTORY_TOLERANCE * checked.residual_norm
    )
    first_below = next(
        (j for j, norm in history if norm <= checked.threshold), None
    )
    return {
        "status": checked.result.status,
        "iterations": checked.result.iterations,
        "timing_iterations": timing["iterations"],
        "iterations_equal": checked.result.iterations == timing["iterations"],
        "last_norm": last_norm,
        "checked_residual_norm": checked.residual_norm,
        "last_norm_matches": bool(matches),
        "relative_residual": checked.relative_residual,
        "residual_passed": checked.residual_passed,
        "successful": checked.successful,
        "threshold": checked.threshold,
        "first_below": first_below,
        "elapsed_seconds": checked.elapsed_seconds,
        "history": [[int(j), float(norm)] for j, norm in history],
    }


def run_study(quick: bool, out_dir: Path) -> dict:
    """Measures everything and returns the data of charts and results."""
    targets = MESH_TARGETS[:1] if quick else MESH_TARGETS
    meshes, last_built = [], None
    for index, target in enumerate(targets):
        label = MESH_LABELS[index]
        largest = index == len(targets) - 1
        repeats = 1 if quick else (REPEATS_LARGEST if largest else REPEATS)
        built = build_system(STRUCTURE_OWN, target)
        if index == 0:
            global_warmup(built)
        mesh = measure_mesh(built, label, repeats)
        meshes.append(mesh)
        last_built = built
        print(
            f"mesh {label}: N={mesh['n']} nnz={mesh['nnz']}"
            f" LU/solve_system ratio={mesh['lu_split_ratio']:.3f}"
        )
    largest = meshes[-1]
    history_runs = {
        method: history_run(last_built, method, largest["runs"][method])
        for method in HISTORY_METHODS
    }
    history = {
        "label": largest["label"],
        "n": largest["n"],
        "b_norm": largest["b_norm"],
        "eps": max(ATOL / largest["b_norm"], RTOL),
        "runs": history_runs,
    }
    group_a = make_maps(out_dir / "charts" / "A1_A2.pdf")
    repeats = (1, 1, REPEATS_FAILED) if quick else (
        REPEATS, REPEATS_LARGEST, REPEATS_FAILED
    )
    context = run_context(repeats, quick)
    context["study_seconds"] = 0.0  # set by main() after the export
    return {
        "mode": "quick" if quick else "full",
        "context": context,
        "meshes": meshes,
        "history": history,
        "group_a": group_a,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--quick", action="store_true",
                        help="smallest mesh only, one repeat")
    parser.add_argument("--out", type=Path,
                        help="output directory, required with --quick")
    parser.add_argument("--export-only", action="store_true",
                        help="rewrite the .tex files from the JSON files in"
                        " <out>/results, no measuring and no charts")
    parser.add_argument("--charts-only", action="store_true",
                        help="redraw B1, C1, D1 and D1_CG from the JSON files"
                        " in <out>/results, no measuring, no .tex or .json"
                        " files and no A1_A2.pdf")
    args = parser.parse_args(argv)
    if args.charts_only:
        if args.quick or args.export_only:
            parser.error("--charts-only cannot be combined with --quick"
                         " or --export-only")
        out_dir = (args.out or OUT_DIR).resolve()
        study = load_study(out_dir / "results")
        # basic.json keeps b_norm per mesh only, history is the largest mesh.
        study["history"]["b_norm"] = study["meshes"][-1]["b_norm"]
        for path in make_charts(study, out_dir / "charts"):
            print(f"wrote {path}")
        return 0
    if args.export_only:
        if args.quick:
            parser.error("--export-only cannot be combined with --quick")
        results_dir = (args.out or OUT_DIR).resolve() / "results"
        for path in write_tex(load_study(results_dir), results_dir):
            print(f"wrote {path}")
        return 0
    if args.quick and args.out is None:
        parser.error("--quick needs --out DIR, it never writes into out/")
    out_dir = (args.out or OUT_DIR).resolve()
    committed = OUT_DIR.resolve()
    if args.quick and (out_dir == committed or committed in out_dir.parents):
        parser.error("--quick must not write into or below the committed out/")
    started = perf_counter()
    study = run_study(args.quick, out_dir)
    paths = [out_dir / "charts" / "A1_A2.pdf"]
    paths += make_charts(study, out_dir / "charts")
    write_results(study, out_dir / "results")
    # The time covers measurement, maps, charts and one export pass. The
    # files are then written again with it, so the final write is not in it.
    study["context"]["study_seconds"] = perf_counter() - started
    paths += write_results(study, out_dir / "results")
    for path in paths:
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
