# Projekt 2 — kod startowy

Program dostarcza układ `A x = b`, kontroluje wynik funkcji studenta i umożliwia
wizualizację temperatury. Trzy funkcje w `solvers` celowo zgłaszają
`NotImplementedError`. Przed uzupełnieniem wybranego solvera program kończy się
czytelnym komunikatem i kodem wyjścia 2. Nie jest to awaria generatora FEM.

Użyj Pythona 3.11 lub nowszego. Z katalogu zawierającego ten README wykonaj:

```bash
python3 -m venv ../pro2_env
../pro2_env/bin/python -m pip install -r requirements.txt
../pro2_env/bin/python simulate.py
```

W Windows odpowiednikiem interpretera jest `..\pro2_env\Scripts\python.exe`.
Pakiet `gmsh` może wymagać biblioteki systemowej OpenGL. Jeśli Linux zgłosi brak
`libGLU.so.1`, zainstaluj pakiet `libglu1-mesa` właściwy dla swojego systemu.
Środowisko instalujesz samodzielnie, poza katalogiem z kodem.

**Od czego zacząć.** W `simulate.py` wybierz strukturę i funkcję solvera przez
odkomentowanie odpowiedniego przypisania. Domyślnie wybrane są `mold_1_start`
oraz `solve_lu`. Uzupełnij `solvers/lu.py`, zachowując jego sygnaturę i format
`SolverResult` opisany w [solvers/README.md](solvers/README.md). Możesz użyć
biblioteki. Następnie uzupełnij pozostałe dwie metody. W części podstawowej
zachowaj macierze rzadkie i `solver_dtype = "float64"`.

- **Plik lub katalog:** `simulate.py`.

  **Przeznaczenie:** Konfiguracja i kolejne etapy jednej symulacji.

- **Plik lub katalog:** `structures/*_start.py`.

  **Przeznaczenie:** Parametry sześciu geometrii startowych do kopiowania i
  modyfikacji.

- **Plik lub katalog:** `structures/*.py` bez `_start`.

  **Przeznaczenie:** Wspólne konstrukcje geometrii i walidacja parametrów.

- **Plik lub katalog:** `solvers`.

  **Przeznaczenie:** Puste funkcje LU, Jacobiego i Gaussa–Seidla oraz format
  wyniku.

- **Plik lub katalog:** `fem`.

  **Przeznaczenie:** Geometria, siatka, montaż A,b, mapowanie niewiadomych i
  mapa temperatury.

- **Plik lub katalog:** `postprocessing`.

  **Przeznaczenie:** Wywołanie solvera, niezależne residuum, miary cieplne i
  zapis danych.

- **Plik lub katalog:** `EM`.

  **Przeznaczenie:** Gotowe dane elektromagnetyczne i czytnik, bez generowania
  FEM.

**Własna struktura.** Skopiuj np. `structures/mold_1_start.py` jako
`structures/my_mold.py`. Zmień `PARAMETERS` w kopii i ustaw
`structure_name = "my_mold"`. Nie musisz zmieniać generatora FEM ani fabryki
struktur. Wymiary podajemy w metrach, temperatury w °C, moce w W,
przewodność w W/(m·K), współczynnik wymiany w W/(m²·K).
`depth` oznacza długość poza przekrojem w metrach. Bilans dotyczy całego tego
odcinka, a przepływ na jednostkę długości ma jednostkę W/m.
Parametry i ograniczenia każdej rodziny opisują jej pliki w `structures`.

**Ustawienia w `simulate.py`.**

- **Zmienna:** `target_nodes`.

  **Znaczenie:** Orientacyjny rozmiar siatki, nie gwarantowana liczba
  niewiadomych. Używaj rzeczywistego `N` z raportu.

- **Zmienna:** `relative_tolerance`, `absolute_tolerance`.

  **Znaczenie:** Tolerancje kryterium zakończenia
  `||b − Ax||₂ ≤ max(atol, rtol·||b||₂)`. Dla `b = 0` obowiązuje warunek
  bezwzględny `||b − Ax||₂ ≤ atol`.

- **Zmienna:** `iteration_limit`.

  **Znaczenie:** Limit pełnych iteracji przekazany metodzie.

- **Zmienna:** `record_history`.

  **Znaczenie:** Zbieranie historii przez solver w osobnym przebiegu. Do
  pomiarów czasu pozostaw `False`.

- **Zmienna:** `solver_dtype`.

  **Znaczenie:** Kopie A,b przekazane solverowi: `float64` albo `float32`.

- **Zmienna:** `visualize_solution`.

  **Znaczenie:** `1` otwiera mapę temperatury.

- **Zmienna:** `save_solution_figure`.

  **Znaczenie:** `1` zapisuje wektorowy `temperature.pdf`. Działa niezależnie od
  wyświetlania.

- **Zmienna:** `temperature_limits`.

  **Znaczenie:** `None` daje skalę automatyczną, np. `(20.0, 80.0)` ustala
  wspólny zakres A1 i A2.

- **Zmienna:** `electromagnetic_problem`.

  **Znaczenie:** `1` wczytuje gotowe EM i pomija cały tor cieplny.

- **Zmienna:** `em_data_path`.

  **Znaczenie:** `None` wybiera dołączony zbiór. Inna ścieżka jest bezwzględna
  albo względem katalogu programu.

- **Zmienna:** `output_directory`.

  **Znaczenie:** `None` tworzy nowy katalog `results/<data_czas>`. Własny
  katalog musi być pusty.

**Wynik i jego kontrola.** Program zachowuje oryginalne A,b w `float64`.
Solver otrzymuje kopie, a czas obejmuje całe jego wywołanie, w tym faktoryzację
LU i podstawienia. Konwersja kopii, FEM, zapis, rysowanie i końcowa kontrola
nie wchodzą do tego czasu. Nie wypisuj komunikatów ani nie rysuj w solverze.
Jeżeli funkcja zbiera historię, jej koszt wejdzie do czasu wywołania. Dlatego
pomiar czasu i zbieranie historii przeprowadź osobno.

Po wyjściu z solvera program sprawdza końcowe residuum z oryginalnych A64,b64.
W projekcie osiągnięcie wymaganej dokładności rozwiązania oznacza spełnienie
powyższego kryterium residuum. Program sprawdza w ten sposób, jak dobrze
otrzymane przybliżenie spełnia układ równań. Nie wyznacza rozwiązania
referencyjnego ani nie oszacowuje bezpośrednio błędu wektora rozwiązania.
Małe residuum nie gwarantuje równie małego błędu tego wektora.
W raporcie pozostawia osobno status podany przez metodę i wynik niezależnej
kontroli `residual_passed`. `successful` wymaga zarówno statusu `converged`,
jak i poprawnego residuum. Nieudana próba także jest zapisywana, ale bez mapy
temperatury i miar cieplnych. Kod wyjścia 0 oznacza zaakceptowany wynik,
2 oznacza brak implementacji, błędne dane albo nieudaną próbę rozwiązania.

Każdy zakończony przebieg zapisuje:

- `A.npz` — oryginalną rzadką macierz, do odczytu przez `scipy.sparse.load_npz`,
- `solution.npz` — oryginalne `b`, wynik `x`, a dla problemu cieplnego także
  siatkę i mapowanie węzłów. Pole `temperature` jest obecne dla zaakceptowanego
  wyniku.
- `result.json` — N, nnz, precyzję, parametry kryterium zakończenia, limit
  iteracji, czas, iteracje, status, residuum, opcjonalną historię oraz miary
  cieplne,
- `temperature.pdf` — wyłącznie gdy włączono zapis mapy i zaakceptowano
  rozwiązanie cieplne.

Historia zawiera pary `(numer_iteracji, bezwzględna_norma_residuum)` dla układu
przekazanego solverowi. Do wykresu względnego w części podstawowej dziel normy
przez `||b||₂`, które zapisano również jako `rhs_norm_original`. W eksperymencie
`float32` historia może dotyczyć zaokrąglonych A32,b32, co należy opisać.
Końcowe residuum zawsze dotyczy A64,b64. Dla `b = 0` wartość względna jest
`null`. `null` przy normie absolutnej oznacza niefinitywny wynik, a rozróżnia go
pole `residual_is_finite`. LU nie ma historii ani liczby iteracji.

Miary cieplne dostępne są w `physical` i `thermal_metrics` w JSON. Obejmują
temperatury, moce na brzegach, bilans energii i miary właściwe dla rodziny
(np. opór radiatora lub stratę ciepła mostka w W/m). Dodatnia moc brzegowa
oznacza odpływ z materiału. `temperature_at(system, x, point)` z
`postprocessing.analysis` umożliwia odczyt temperatury w wybranym punkcie
podanym w metrach. `system.restore(x)` odtwarza pełny wektor temperatur,
wstawiając także zadane wartości Dirichleta.

**Rozbudowa badań.** `solve_system(A, b, solver, ...)` z
`postprocessing.solution` można wywoływać wielokrotnie dla tego samego układu,
bez siatkowania. Do eksperymentu ponownego użycia LU udostępniono
`fem.with_boundary_temperatures(system, {"nazwa_brzegu": temperatura})`.
Funkcja zwraca nowy układ z tym samym A i zmienionym b, dla istniejącego
brzegu Dirichleta albo Robina. Wybór siatek, pętle porównań, powtórzenia,
pomiar pamięci, wykresy B1–D1 i wnioski przygotowujesz samodzielnie.
Kod zawiera wyłącznie rysowanie rozkładu temperatury.

**Dodatkowa metoda i EM.** Dodaj własny plik w `solvers`, zaimportuj funkcję
w `simulate.py` i przypisz ją do `solver`. Nie ma zamkniętego rejestru metod.
Obowiązuje ten sam format wyniku. Dla ścieżki EM ustaw
`electromagnetic_problem = 1` i wybierz swoją metodę iteracyjną.
Program nie tworzy wtedy geometrii cieplnej, siatki ani macierzy FEM.
Flagi mapy temperatury są w tym trybie nieaktywne. Dane nie zawierają
geometrii umożliwiającej rysowanie pola. Wykres residuum wykonujesz
samodzielnie.
Szczegóły odczytu znajdują się w [EM/README.md](EM/README.md).
