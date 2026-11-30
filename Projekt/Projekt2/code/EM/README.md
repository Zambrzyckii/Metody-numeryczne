# Gotowy układ elektromagnetyczny

W pliku `simulate.py` ustaw `electromagnetic_problem = 1`, aby wczytać układ
elektromagnetyczny zamiast budować model cieplny. W tym trybie program nie
generuje geometrii, siatki ani macierzy FEM. Funkcję rozwiązującą układ
uzupełniasz w katalogu `solvers`, zgodnie z instrukcją projektu.

Domyślne dane znajdują się w `EM/001/data4pro2.npz`. Ścieżka jest wyznaczana
względem modułu czytnika, więc nie zależy od katalogu uruchomienia programu.
Macierz `A` ma format rzadki CSC, kształt `(78780, 78780)` i 2 919 776
zapisanych współczynników. Wektor `b` ma kształt `(78780,)`. Obie tablice
przechowują liczby w precyzji `float64`. Plik `manifest.json` opisuje dane i ich
sumę kontrolną. Zawarte w nim ścieżki źródłowe dokumentują pochodzenie danych,
nie są zależnościami programu.

Sam odczyt można sprawdzić z katalogu `pro2_src`:

```python
from EM import read_EM_data

A, b = read_EM_data()
print(A.shape, A.nnz, b.shape)
```

Funkcja `load_problem()` zwraca obiekt z polami `A`, `b` i `metadata`.
Obie funkcje przyjmują opcjonalną ścieżkę do innego pliku w tym samym
formacie NPZ. Jawnie przekazana ścieżka względna jest liczona względem
bieżącego katalogu roboczego. Czytnik sprawdza format i wymiary, zachowuje
typ danych i nie zamienia macierzy na gęstą. Nie wykonuje faktoryzacji ani
iteracji. Nie wymaga MATLAB-a.

Archiwum zawiera wyłącznie układ algebraiczny. Nie dostarcza geometrii,
siatki, jednostek fizycznych ani interpretacji poszczególnych składowych
wektora rozwiązania. Dlatego ten tryb nie rysuje mapy temperatury ani
innego pola przestrzennego. Analizę zbieżności i wymagany wykres residuum
opracowujesz samodzielnie na podstawie wyników własnych obliczeń.
