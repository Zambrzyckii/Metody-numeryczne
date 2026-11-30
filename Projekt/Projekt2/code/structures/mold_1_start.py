"""Startowa konfiguracja do skopiowania i samodzielnej modyfikacji.

Wymiary w metrach, moc w watach, temperatura w stopniach Celsjusza.
Zmień PARAMETERS w kopii pliku. Wspólny generator FEM pozostaje ten sam.

centers podaje środki kanałów (x, y), a radius ich promień.
power jest mocą całkowitą doprowadzoną przez górę wkładki.
Przewodności mają jednostkę W/(m K), współczynniki wymiany W/(m² K).
depth oznacza długość modelowanego obiektu poza płaszczyzną przekroju.
"""

from fem.geometry import GeometrySpec
from .mold_1 import build as build_family

PARAMETERS = {
    "width": 0.12,
    "height": 0.05,
    "depth": 0.2,
    "radius": 0.005,
    "centers": ((0.025, 0.012),),
    "conductivity": 25.0,
    "power": 240.0,
    "coefficient": 1500.0,
    "coolant": 25.0,
}


def build(**overrides) -> GeometrySpec:
    return build_family(**(PARAMETERS | overrides))
