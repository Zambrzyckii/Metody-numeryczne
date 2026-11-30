"""Startowa konfiguracja do skopiowania i samodzielnej modyfikacji.

Wymiary w metrach, moc w watach, temperatura w stopniach Celsjusza.
Zmień PARAMETERS w kopii pliku. Wspólny generator FEM pozostaje ten sam.

width jest rozstawem rur, a pipe_center_height jest odległością osi
rury od dolnej powierzchni jastrychu. Woda nie jest regionem materiałowym.
Przewodności mają jednostkę W/(m K), współczynniki wymiany W/(m² K).
depth oznacza długość modelowanego obiektu poza płaszczyzną przekroju.
"""

from fem.geometry import GeometrySpec
from .floor_1 import build as build_family

PARAMETERS = {
    "width": 0.15,
    "insulation_height": 0.01,
    "screed_height": 0.07,
    "cover_height": 0.01,
    "pipe_center_height": 0.02,
    "inner_radius": 0.006,
    "outer_radius": 0.008,
    "depth": 1.0,
    "insulation_conductivity": 0.035,
    "screed_conductivity": 1.4,
    "cover_conductivity": 1.0,
    "pipe_conductivity": 0.4,
    "water_coefficient": 500.0,
    "water_temperature": 35.0,
    "top_coefficient": 8.0,
    "room_temperature": 20.0,
    "bottom_coefficient": 5.0,
    "bottom_temperature": 10.0,
}


def build(**overrides) -> GeometrySpec:
    return build_family(**(PARAMETERS | overrides))
