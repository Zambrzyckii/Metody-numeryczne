"""
Wyłącznie mapa rozkładu temperatury P1, z możliwością zapisu wektorowego PDF.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from .assembly import LinearSystem


def visualize(
    system: LinearSystem,
    x: np.ndarray,
    *,
    visualize_solution: int = 0,
    save_solution_figure: int = 0,
    path: Path | str | None = None,
    temperature_limits: tuple[float, float] | None = None,
) -> None:
    """Narysuj temperaturę. Flagi wyświetlania i zapisu są niezależne.

    temperature_limits=(T_min, T_max) ustala wspólną skalę dla map A1 i A2.
    Wartości poza ustalonym zakresem sygnalizują końce paska kolorów.
    Bez podanego zakresu skala wynika z bieżącego rozwiązania.
    """
    if visualize_solution not in (0, 1) or save_solution_figure not in (0, 1):
        raise ValueError("Flagi wizualizacji muszą wynosić 0 albo 1.")
    if not (visualize_solution or save_solution_figure):
        return
    if save_solution_figure and (
        path is None or Path(path).suffix.lower() != ".pdf"
    ):
        raise ValueError("Zapis mapy wymaga ścieżki z rozszerzeniem .pdf.")
    temperature = system.restore(x)
    if temperature_limits is None:
        vmin, vmax = float(temperature.min()), float(temperature.max())
        if vmax <= vmin:
            vmin, vmax = vmin - 0.5, vmax + 0.5
    else:
        limits = np.asarray(temperature_limits, dtype=float)
        if (
            limits.shape != (2,)
            or not np.all(np.isfinite(limits))
            or limits[0] >= limits[1]
        ):
            raise ValueError(
                "Zakres temperatur musi zawierać dwie rosnące, skończone"
                " wartości."
            )
        vmin, vmax = map(float, limits)

    # Import dopiero na żądanie. Brak tworzenia katalogu cache w źródłach
    # programu.
    import matplotlib.pyplot as plt
    import matplotlib.tri as mtri

    mesh = system.mesh
    triangles = mtri.Triangulation(
        mesh.points[:, 0] * 1000, mesh.points[:, 1] * 1000, mesh.triangles
    )
    figure, axes = plt.subplots(figsize=(8, 5), layout="constrained")
    try:
        # Jawne trójkąty zachowują otwory i nie łączą oddzielnych części domeny.
        field = axes.tricontourf(
            triangles,
            temperature,
            levels=np.linspace(vmin, vmax, 31),
            cmap="viridis",
            extend="both",
        )
        axes.set(
            title=f"Temperatura, N={len(system.b)}",
            xlabel="x [mm]",
            ylabel="y [mm]",
            aspect="equal",
        )
        figure.colorbar(field, ax=axes, label="Temperatura [°C]")
        if save_solution_figure:
            destination = Path(path)
            destination.parent.mkdir(parents=True, exist_ok=True)
            figure.savefig(destination, format="pdf")
        if visualize_solution:
            plt.show()
    finally:
        plt.close(figure)
