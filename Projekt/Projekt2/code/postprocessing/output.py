"""
Zapis pojedynczego wyniku i wywołanie mapy temperatury, bez wykresów badań.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
from scipy import sparse
from scipy.linalg.blas import dnrm2

from .solution import CheckedSolution


def _json_value(value: Any) -> Any:
    """Zamień typy NumPy i niefinitywne wyniki na poprawne dane JSON."""
    if isinstance(value, dict):
        return {str(key): _json_value(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_json_value(item) for item in value]
    if isinstance(value, np.ndarray):
        return _json_value(value.tolist())
    if isinstance(value, np.generic):
        return _json_value(value.item())
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def save_result(
    system: Any,
    checked: CheckedSolution,
    directory: Path | str,
    *,
    solver_name: str,
    electromagnetic_problem: bool = False,
    visualize_solution: int = 0,
    save_solution_figure: int = 0,
    temperature_limits: tuple[float, float] | None = None,
) -> dict:
    """Zapisz A, b, x oraz liczby do samodzielnych wykresów i interpretacji.

    W EM nie importujemy FEM ani nie próbujemy odtworzyć nieznanego pola.
    Fizyczne miary i mapę temperatury generujemy tylko dla zaakceptowanego x.
    """
    folder = Path(directory)
    if folder.exists() and any(folder.iterdir()):
        raise ValueError(
            "Katalog wyników nie jest pusty. Wybierz nowy katalog, aby nie"
            " mieszać przebiegów."
        )
    folder.mkdir(parents=True, exist_ok=True)
    result = checked.result
    report = {
        "problem": "electromagnetic" if electromagnetic_problem else "thermal",
        "solver": solver_name,
        "N": len(system.b),
        "nnz": system.A.nnz,
        "solver_dtype": checked.solver_dtype,
        "solver_status": result.status,
        "iterations": result.iterations,
        "elapsed_seconds": checked.elapsed_seconds,
        "timing_scope": (
            "Całe wywołanie solvera, bez konwersji kopii, FEM i końcowej"
            " kontroli."
        ),
        "record_history": checked.record_history,
        "rtol": checked.rtol,
        "atol": checked.atol,
        "maxiter": checked.maxiter,
        "history": result.history,
        "history_columns": ["iteration", "absolute_residual_norm"],
        "history_system": "A i b przekazane solverowi w solver_dtype",
        "rhs_norm_original": float(dnrm2(system.b)),
        "residual_norm": checked.residual_norm,
        "relative_residual": checked.relative_residual,
        "residual_is_finite": bool(np.isfinite(checked.residual_norm)),
        "residual_reference": (
            "Oryginalne A64,b64, obliczenia float64 poza timerem."
        ),
        "residual_threshold": checked.threshold,
        "residual_passed": checked.residual_passed,
        "successful": checked.successful,
        "metadata": system.metadata,
    }
    arrays = {"b": system.b, "x": result.x}
    if not electromagnetic_problem:
        # Dane pozwalają skojarzyć niewiadome x z węzłami pełnego pola
        # temperatury.
        arrays.update(
            points=system.mesh.points,
            triangles=system.mesh.triangles,
            free_dofs=system.free_dofs,
            dirichlet_dofs=system.dirichlet_dofs,
            dirichlet_values=system.dirichlet_values,
        )
        if checked.successful:
            from .analysis import analyze, objective_metrics
            from fem.visualization import visualize

            arrays["temperature"] = system.restore(result.x)
            report["physical"] = analyze(system, result.x)
            report["thermal_metrics"] = objective_metrics(
                system, result.x, physical=report["physical"]
            )
            visualize(
                system,
                result.x,
                visualize_solution=visualize_solution,
                save_solution_figure=save_solution_figure,
                path=folder / "temperature.pdf",
                temperature_limits=temperature_limits,
            )
    sparse.save_npz(folder / "A.npz", system.A)
    np.savez_compressed(folder / "solution.npz", **arrays)
    serializable = _json_value(report)
    (folder / "result.json").write_text(
        json.dumps(serializable, indent=2, ensure_ascii=False, allow_nan=False)
        + "\n",
        encoding="utf-8",
    )
    return serializable
