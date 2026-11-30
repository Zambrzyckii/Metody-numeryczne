"""Startowa konfiguracja do skopiowania i samodzielnej modyfikacji.

Wymiary w metrach, moc w watach, temperatura w stopniach Celsjusza.
Zmień PARAMETERS w kopii pliku. Wspólny generator FEM pozostaje ten sam.

fin_centers podaje współrzędne x osi żeber. Każde heating_bands to
(x_lewe, x_prawe, moc_W) jednego pasma na spodzie podstawy.
Przewodności mają jednostkę W/(m K), współczynniki wymiany W/(m² K).
depth oznacza długość modelowanego obiektu poza płaszczyzną przekroju.
"""

from fem.geometry import GeometrySpec
from .heatsink_1 import build as build_family

PARAMETERS = {
    "width": 0.08,
    "base_height": 0.005,
    "fin_height": 0.025,
    "fin_width": 0.001,
    "fin_centers": (0.04,),
    "depth": 0.2,
    "conductivity": 180.0,
    "coefficient": 20.0,
    "ambient": 25.0,
    "heating_bands": ((0.02, 0.06, 30.0),),
}


def build(**overrides) -> GeometrySpec:
    return build_family(**(PARAMETERS | overrides))
