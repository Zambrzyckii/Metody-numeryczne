# Funkcje solverów do uzupełnienia

Pliki `lu.py`, `jacobi.py` i `gauss_seidel.py` zawierają puste funkcje. Każda
zgłasza `NotImplementedError`, dopóki nie uzupełnisz jej własnym kodem lub
wywołaniem biblioteki. Możesz zacząć od LU. Samodzielna implementacja algorytmu
nie jest wymagana.

## Wspólne wywołanie

Każda funkcja przyjmuje te same argumenty i zwraca `SolverResult` z `common.py`.

| Argument | Znaczenie |
|---|---|
| `A` | Macierz rzadka SciPy w formacie CSR albo CSC, o wymiarach `(N, N)`. |
| `b` | Wektor NumPy o kształcie `(N,)`. |
| `rtol` | Względna tolerancja kryterium zakończenia, domyślnie `1e-8`. |
| `atol` | Bezwzględna tolerancja kryterium zakończenia, domyślnie `1e-12`. |
| `maxiter` | Maksymalna liczba pełnych iteracji, domyślnie `20000`. |
| `x0` | Początkowe przybliżenie albo `None`, oznaczające wektor zerowy. |
| `record_history` | Czy zbierać historię residuum, domyślnie `False`. |

Kod uruchamiający zachowuje oryginalne `A,b` w `float64`, a funkcji solvera
przekazuje kopie w wybranej precyzji `float64` albo `float32`. Zachowaj tę
precyzję obliczeń. Nie zmieniaj wejściowych `A`, `b` ani `x0`. Macierz powinna
pozostać rzadka. Nie obliczaj jawnie jej odwrotności.

W projekcie ocenę dokładności rozwiązania opieramy na normie residuum.
Za osiągnięcie wymaganej dokładności przyjmujemy spełnienie warunku

```text
||b - A @ x||₂ <= max(atol, rtol * ||b||₂).
```

W metodach iteracyjnych jest to kryterium zakończenia obliczeń, a `rtol` i
`atol` są jego tolerancjami. Warunek określa, jak dobrze przybliżenie spełnia
układ równań. Nie jest bezpośrednim oszacowaniem błędu wektora rozwiązania.
Małe względne residuum nie gwarantuje równie małego względnego błędu tego
wektora, szczególnie dla źle uwarunkowanej macierzy.

Przy `b=0` działa kryterium absolutne. Dla LU argumenty `maxiter`, `x0` i
`record_history` mogą pozostać niewykorzystane. Nie trzeba dopisywać iteracji
ani sztucznej historii do metody bezpośredniej. Kod uruchamiający sam oblicza
końcowe residuum, więc funkcja LU nie musi powtarzać tej kontroli.

## Wynik i przyczyna zakończenia

`SolverResult` ma tylko cztery pola.

- **Pole:** `x`.

  **Znaczenie:** Wektor NumPy `(N,)` z rozwiązaniem albo ostatnim przybliżeniem.

- **Pole:** `status`.

  **Znaczenie:** Przyczyna zakończenia, zgodnie z opisami poniżej.
  Pole wymagane.

- **Pole:** `iterations`.

  **Znaczenie:** Liczba wykonanych pełnych iteracji. Domyślnie `None`,
  odpowiednie dla LU.

- **Pole:** `history`.

  **Znaczenie:** Lista par `(numer_iteracji, bezwzględna_norma_residuum)`.
  Domyślnie pusta.

Po obliczeniu `x` funkcja LU może zakończyć się instrukcją `return
SolverResult(x=x, status="converged")`. Metoda iteracyjna powinna dodatkowo
podać rzeczywistą liczbę wykonanych iteracji oraz historię, jeżeli zażądano jej
zbierania.

- **Status:** `converged`.

  **Znaczenie:** Metoda zgłasza poprawne zakończenie. Kod uruchamiający
  niezależnie sprawdzi końcowe residuum.

- **Status:** `max_iter`.

  **Znaczenie:** Wyczerpano limit iteracji bez spełnienia kryterium.

- **Status:** `stagnated`.

  **Znaczenie:** Postęp ustał przed osiągnięciem wymaganej dokładności
  rozwiązania, według jawnie przyjętego kryterium stagnacji.

- **Status:** `diverged`.

  **Znaczenie:** Wykryto rozbieżność, według jawnie przyjętego kryterium.

- **Status:** `breakdown`.

  **Znaczenie:** Obliczenia przerwała przeszkoda numeryczna, np. zerowy wymagany
  dzielnik lub błąd przy wyznaczeniu faktoryzacji.

Status opisuje zakończenie metody. Niezależna kontrola sprawdza, czy otrzymane
rozwiązanie spełnia przyjęte kryterium dokładności, obliczając residuum
względem oryginalnego układu zapisanego w `float64`. Program nie wyznacza
rozwiązania referencyjnego. Szczególnie w eksperymencie `float32` status
solvera i wynik tej kontroli mogą się różnić. Nie zastępuj statusu `max_iter`
deklaracją zbieżności tylko dlatego, że program zakończył pracę.

## Iteracje i historia

Jedna iteracja Jacobiego lub Gaussa–Seidla oznacza aktualizację wszystkich `N`
niewiadomych. Jeśli przybliżenie początkowe już spełnia kryterium zakończenia,
liczba wykonanych iteracji wynosi zero.

Przy `record_history=True` zapisuj rzeczywistą normę `||b-A@x||₂` po każdej
pełnej iteracji. Możesz także zapisać punkt o numerze `0` dla przybliżenia
początkowego. Historię należy interpretować razem z precyzją przekazanych
danych. Do późniejszego wykresu względnego residuum podziel zapisane normy przez
normę tego samego `b`, a przy `b=0` pozostaw wartości absolutne.

Przy `record_history=False` pozostaw pustą listę. Historię do analizy zbieraj w
osobnym wywołaniu od pomiaru czasu. Kod uruchamiający mierzy cały czas wywołania
funkcji solvera i kontroluje końcowe residuum poza tym pomiarem. Nie musisz
dodawać do `SolverResult` pól czasu, pamięci ani końcowej normy.

## Własna dodatkowa metoda

W części eksperymentalnej możesz dodać osobny plik i funkcję o własnej nazwie.
Zachowaj opisane argumenty i format `SolverResult`, a następnie zaimportuj i
wybierz swoją funkcję w `simulate.py`. Nie trzeba zmieniać wspólnego kodu FEM
ani tworzyć wpisu w rejestrze metod.
