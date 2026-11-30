"""Startowa konfiguracja do skopiowania i samodzielnej modyfikacji.

Wymiary w metrach, moc w watach, temperatura w stopniach Celsjusza.
Zmień PARAMETERS w kopii pliku. Wspólny generator FEM pozostaje ten sam.

centers podaje środki pełnych ogniw (x, y). cell_power to moc jednego
ogniwa, a filler_conductivity opisuje materiał pomiędzy ogniwami.
Przewodności mają jednostkę W/(m K), współczynniki wymiany W/(m² K).
depth oznacza długość modelowanego obiektu poza płaszczyzną przekroju.
"""

from fem.geometry import GeometrySpec
from .battery_1 import build as build_family

PARAMETERS = {
    "width": 0.1,
    "height": 0.05,
    "depth": 0.065,
    "radius": 0.009,
    "centers": ((0.045, 0.025), (0.07, 0.025)),
    "cell_power": 0.5,
    "cell_conductivity": 1.0,
    "filler_conductivity": 0.2,
    "coefficient": 100.0,
    "coolant": 25.0,
}


def build(**overrides) -> GeometrySpec:
    return build_family(**(PARAMETERS | overrides))
