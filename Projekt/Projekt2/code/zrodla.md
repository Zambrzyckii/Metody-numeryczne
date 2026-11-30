# Źródła

## Kod startowy prowadzącego

Program powstał na bazie kodu startowego prowadzących przedmiot, czyli archiwum `pro2_src.zip` z kursu „Metody Numeryczne Informatyka” na portalu eNauczanie, moduł `pro2_src`.

Pliki prowadzącego bez zmian. `README.md`, `requirements.txt`, katalogi `fem/`, `postprocessing/`, `EM/` (z danymi `EM/001/data4pro2.npz`), pliki `structures/*.py` poza `bridge_1_own.py`, oraz `solvers/common.py` i `solvers/README.md`.

Pliki prowadzącego uzupełnione przez autora.

| Plik | Zmiana |
|---|---|
| `solvers/lu.py` | treść funkcji `solve_lu` (biblioteka SciPy, `splu`) |
| `solvers/jacobi.py` | treść funkcji `solve_jacobi` i wspólna pętla metod stacjonarnych |
| `solvers/gauss_seidel.py` | treść funkcji `solve_gauss_seidel` |
| `solvers/__init__.py` | import i eksport `solve_cg` |
| `simulate.py` | wybór struktury `bridge_1_own` i `target_nodes = 1880` |

Pliki nowe, napisane w ramach projektu. `solvers/cg.py`, `structures/bridge_1_own.py` (kopia `bridge_1_start.py` ze zmienionym parametrem `beam_insulation_width`), wszystkie pliki w `study/`, katalog wyników `out/` oraz ten plik i `uruchomienie.md`.

## Algorytmy i biblioteki

- Metoda gradientów sprzężonych (CG) według Y. Saad, *Iterative Methods for Sparse Linear Systems*, wyd. 2, SIAM 2003, Algorithm 6.18. W programie użyta przez funkcję `scipy.sparse.linalg.cg` bez preconditionera.
- Rozkład LU macierzy rzadkiej przez `scipy.sparse.linalg.splu`, czyli bibliotekę SuperLU.
- Pakiety `numpy`, `scipy`, `matplotlib` i `gmsh` instalowane przez `pip` z pliku `requirements.txt` prowadzącego.
- Czcionka wykresów TeX Gyre Heros (GUST e-foundry) z dystrybucji TeX Live, używana tylko wtedy, gdy plik czcionki jest dostępny w systemie.

## Slajdy

Nie wykorzystano zewnętrznych szablonów LaTeX. Prezentacja używa własnego pliku stylu `mnstyle.sty` opartego na domyślnym motywie klasy Beamer.

## Narzędzia AI

Kod i slajdy powstały przy pomocy narzędzia AI Claude Code. Sposób pracy z AI opisuje prezentacja końcowa.
