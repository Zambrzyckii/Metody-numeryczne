"""Startowa konfiguracja do skopiowania i samodzielnej modyfikacji.

Wymiary w metrach, moc w watach, temperatura w stopniach Celsjusza.
Zmień PARAMETERS w kopii pliku. Wspólny generator FEM pozostaje ten sam.

centers podaje środki kanałów (x, y). Każde heating_bands to
(x_lewe, x_prawe, moc_W) jednego pasma na górze płyty.
Przewodności mają jednostkę W/(m K), współczynniki wymiany W/(m² K).
depth oznacza długość modelowanego obiektu poza płaszczyzną przekroju.
"""

from fem.geometry import GeometrySpec
from .cold_plate_1 import build as build_family

PARAMETERS = {
    "width": 0.1,
    "height": 0.014,
    "depth": 0.15,
    "radius": 0.003,
    "centers": ((0.085, 0.005),),
    "heating_bands": ((0.01, 0.03, 60.0),),
    "conductivity": 180.0,
    "coefficient": 2000.0,
    "coolant": 20.0,
}


def build(**overrides) -> GeometrySpec:
    return build_family(**(PARAMETERS | overrides))
