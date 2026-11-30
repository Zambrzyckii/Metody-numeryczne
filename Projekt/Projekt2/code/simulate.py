"""
Projekt 2: konfiguracja pojedynczej symulacji i wywołanie solvera.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import sys

from solvers import solve_lu, solve_jacobi, solve_gauss_seidel

# 1. Odkomentuj jedno przypisanie. Własny wariant utwórz przez skopiowanie
# pliku structures/*_start.py i zmianę PARAMETERS w kopii.
# structure_name = "mold_1_start"
# structure_name = "cold_plate_1_start"
# structure_name = "heatsink_1_start"
# structure_name = "battery_1_start"
# structure_name = "floor_1_start"
# structure_name = "bridge_1_start"
# structure_name = "my_mold"
structure_name = "bridge_1_own"

# 2. Uzupełnij wybraną funkcję w solvers. Na początku każda jest pusta.
solver = solve_lu
# solver = solve_jacobi
# solver = solve_gauss_seidel

# 3. Flagi wymagane w instrukcji. Dotyczą wyłącznie mapy temperatury.
visualize_solution = 0
save_solution_figure = 1
electromagnetic_problem = 0
solver_dtype = "float64"

target_nodes = 1880  # Orientacyjna wielkość siatki. Raport podaje rzeczywiste N.
# Tolerancje kryterium zakończenia: ||b - A @ x||₂ <= max(atol, rtol * ||b||₂).
# Tak oceniamy wymaganą dokładność, a nie bezpośredni błąd rozwiązania.
relative_tolerance = 1e-8
absolute_tolerance = 1e-12  # Używana także dla b = 0.
iteration_limit = 50000
record_history = (
    False  # Włącz w osobnym przebiegu do D1, wyłącz przy pomiarze B1.
)
temperature_limits = None  # Np. (20.0, 80.0), identyczne dla map A1 i A2, w °C.
em_data_path = None  # None: dołączone EM/001/data4pro2.npz.
output_directory = (
    None  # None: nowy podkatalog results. Możesz podać pusty katalog.
)

ROOT = Path(__file__).resolve().parent


def main() -> int:
    """
    A,b powstają raz. Wywołania solverów można powtarzać dla tego samego układu.
    """
    from postprocessing.solution import solve_system
    from postprocessing.output import save_result

    try:
        if any(
            flag not in (0, 1)
            for flag in (
                visualize_solution,
                save_solution_figure,
                electromagnetic_problem,
            )
        ):
            raise ValueError(
                "Ustaw flagi visualize_solution, save_solution_figure i"
                " electromagnetic_problem na 0 lub 1."
            )

        # 4. Wybór źródła A,b. Tryb EM nie importuje ani nie uruchamia FEM.
        if electromagnetic_problem:
            from EM import load_problem

            path = None if em_data_path is None else ROOT / Path(em_data_path)
            system = load_problem(path)
            print(
                "EM: wczytano gotowe A,b. Wizualizacja temperatury jest"
                " nieaktywna."
            )
        else:
            from structures import make_structure
            from fem import generate_mesh, assemble

            geometry = make_structure(structure_name)
            mesh = generate_mesh(geometry, target_nodes=target_nodes)
            system = assemble(mesh)
        print(
            f"N={len(system.b)}, nnz={system.A.nnz}, solver={solver.__name__},"
            f" {solver_dtype}."
        )

        # 5. Wywołanie solvera przez wspólny interfejs.
        checked = solve_system(
            system.A,
            system.b,
            solver,
            solver_dtype=solver_dtype,
            rtol=relative_tolerance,
            atol=absolute_tolerance,
            maxiter=iteration_limit,
            record_history=record_history,
        )
        print(
            f"Status solvera: {checked.result.status}. Iteracje:"
            f" {checked.result.iterations}."
        )
        print(
            f"Norma residuum: {checked.residual_norm:.6g}, względna:"
            f" {checked.relative_residual}."
        )
        print(
            "Niezależna kontrola residuum:"
            f" {'OK' if checked.residual_passed else 'NIESPEŁNIONA'}."
        )
        print(f"Czas wywołania solvera: {checked.elapsed_seconds:.6g} s.")
        if record_history:
            print(
                "Przebieg z historią. Do porównania czasów obliczeń"
                " wykonaj osobny przebieg bez zapisywania historii."
            )

        # 6. Surowe dane i miary cieplne. Wykresy badań przygotowuje student.
        folder = (
            ROOT / "results" / datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            if output_directory is None
            else ROOT / Path(output_directory)
        )
        save_result(
            system,
            checked,
            folder,
            solver_name=solver.__name__,
            electromagnetic_problem=bool(electromagnetic_problem),
            visualize_solution=visualize_solution,
            save_solution_figure=save_solution_figure,
            temperature_limits=temperature_limits,
        )
        print(f"Wyniki: {folder}")
        return 0 if checked.successful else 2
    except NotImplementedError as error:
        print(f"Do uzupełnienia: {error}", file=sys.stderr)
        return 2
    except (ValueError, OSError, ImportError, RuntimeError) as error:
        print(f"Nie można wykonać symulacji: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
