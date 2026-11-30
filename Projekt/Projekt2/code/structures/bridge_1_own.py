"""Startowa konfiguracja do skopiowania i samodzielnej modyfikacji.

Wymiary w metrach, moc w watach, temperatura w stopniach Celsjusza.
Zmień PARAMETERS w kopii pliku. Wspólny generator FEM pozostaje ten sam.

beam_insulation_width określa lokalną grubość ocieplenia przed
wieńcem, a insulation_width grubość ocieplenia poza wieńcem.
Przewodności mają jednostkę W/(m K), współczynniki wymiany W/(m² K).
depth oznacza długość modelowanego obiektu poza płaszczyzną przekroju.
"""

from fem.geometry import GeometrySpec
from .bridge_1 import build as build_family

PARAMETERS = {
    "height": 1.0,
    "wall_width": 0.24,
    "insulation_width": 0.12,
    "beam_insulation_width": 0.12,
    "beam_height": 0.2,
    "depth": 1.0,
    "masonry_conductivity": 0.6,
    "concrete_conductivity": 1.8,
    "insulation_conductivity": 0.04,
    "inside_coefficient": 8.0,
    "outside_coefficient": 25.0,
    "inside_temperature": 20.0,
    "outside_temperature": 0.0,
}


def build(**overrides) -> GeometrySpec:
    return build_family(**(PARAMETERS | overrides))
