# Uruchomienie

Program rozwiązuje układ równań z modelu przewodzenia ciepła metodami LU, Jacobiego, Gaussa-Seidla i CG oraz wytwarza wszystkie wykresy i liczby z prezentacji końcowej projektu 2.

## Wymagania

- Python 3.11 lub nowszy.
- Pakiety z `requirements.txt` (numpy, scipy, matplotlib, gmsh) w środowisku wirtualnym poza katalogiem z kodem, jak w `README.md` prowadzącego.

```bash
python3 -m venv ../pro2_env
../pro2_env/bin/python -m pip install -r requirements.txt
```

- W Windows interpreterem jest `..\pro2_env\Scripts\python.exe`.
- Pakiet `gmsh` może wymagać biblioteki systemowej OpenGL. Jeśli Linux zgłosi brak `libGLU.so.1`, trzeba zainstalować pakiet `libglu1-mesa` właściwy dla systemu (uwaga z `README.md` prowadzącego).

## Polecenia

Wszystkie polecenia działają z katalogu z tym plikiem, a ścieżki wyników liczą się od katalogu programu, więc można je też uruchomić z innego katalogu.

| Polecenie | Co robi |
|---|---|
| `python study/run_study.py` | całe badanie, czyli cztery siatki wariantu własnego, cztery metody, przebiegi z historią residuum, mapy A1 i A2, wszystkie wykresy i pliki wyników w `out/` |
| `python study/run_study.py --quick --out KATALOG` | szybka kontrola na najmniejszej siatce z jednym powtórzeniem, z przebiegami z historią, mapami i wykresami, zapis do `KATALOG`. Nie zmienia `out/` |
| `python study/run_study.py --charts-only` | ponownie rysuje B1, C1, D1 i D1_CG z `out/results/basic.json` i `cg.json`, bez pomiarów, zapis do `out/charts/` (albo `KATALOG/charts/` z `--out KATALOG`). Nie zmienia `A1_A2.pdf` ani plików wyników |
| `python study/verify_solvers.py` | niezależna kontrola solverów na małym układzie (około 130 niewiadomych) z porównaniem z rozwiązaniem gęstym, kontrolą wzorów składowych i statusów zakończenia |
| `python simulate.py` | jedno uruchomienie programu prowadzącego z wariantem własnym `bridge_1_own` i metodą LU, wynik w `results/` |

Pełne badanie trwało na komputerze autora 29,2 s (Intel Core i5-10400, Linux, Python 3.14.8). Program zapisuje ten czas w `out/results/basic.json` jako `study_seconds`.

## Wykresy i wyniki

| Wykres na slajdach | Plik |
|---|---|
| A1 i A2, mapy temperatury | `out/charts/A1_A2.pdf` |
| B1, czas rozwiązania w funkcji N | `out/charts/B1.pdf` |
| C1, liczba iteracji w funkcji N | `out/charts/C1.pdf` |
| D1, względne residuum Jacobiego i Gaussa-Seidla | `out/charts/D1.pdf` |
| D1_CG, względne residuum CG, Jacobiego i Gaussa-Seidla | `out/charts/D1_CG.pdf` |

Liczby ze slajdów są w `out/results/basic.json` i `out/results/cg.json` (wartości bez zaokrągleń), a slajdy czytają je z makr `out/results/basic.tex`, `out/results/cg.tex` oraz z tabel `out/results/table_b1.tex` i `out/results/table_cg.tex`.

## Pliki

| Rodzaj | Pliki |
|---|---|
| pliki prowadzącego bez zmian | `README.md`, `requirements.txt`, `fem/`, `postprocessing/`, `EM/`, `structures/` poza `bridge_1_own.py`, `solvers/common.py`, `solvers/README.md` |
| pliki prowadzącego uzupełnione przez autora | `solvers/lu.py`, `solvers/jacobi.py`, `solvers/gauss_seidel.py`, `solvers/__init__.py`, `simulate.py` |
| pliki autora | `solvers/cg.py`, `structures/bridge_1_own.py`, `study/*.py`, `out/`, `uruchomienie.md`, `zrodla.md` |

## Dane problemu elektromagnetycznego

Katalog `EM/` to kod prowadzącego. Plik `EM/001/data4pro2.npz` to dane wejściowe prowadzącego, dołączone bez zmian (jego SHA-256 jest równy wartości w `EM/manifest.json`). Problem elektromagnetyczny nie jest częścią tej pracy. `simulate.py` z ustawieniem `electromagnetic_problem = 0` nie czyta tego pliku. Aby wskazać inny plik danych, należy ustawić w `simulate.py` zmienną `em_data_path` na ścieżkę bezwzględną albo liczoną od katalogu programu.
