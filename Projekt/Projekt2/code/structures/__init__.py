"""Wybór konfiguracji startowej albo własnej kopii pliku structures/*.py."""

from importlib import import_module
from keyword import iskeyword
from pathlib import Path

from fem.geometry import GeometrySpec

STRUCTURE_NAMES = (
    "mold_1",
    "cold_plate_1",
    "heatsink_1",
    "battery_1",
    "floor_1",
    "bridge_1",
)
START_CONFIGURATIONS = tuple(f"{name}_start" for name in STRUCTURE_NAMES)


def make_structure(name: str = "mold_1_start", **overrides) -> GeometrySpec:
    """Wczytuje build() z lokalnego pliku i sprawdza wynik jego konfiguracji.

    Nazwa rodziny, np. mold_1, jest skrótem mold_1_start. Własna kopia
    my_mold.py jest wybierana przez my_mold, bez rozszerzenia i ścieżki.
    Jawne overrides mają pierwszeństwo przed PARAMETERS z wybranego pliku.
    """
    if (
        not isinstance(name, str)
        or not name.isidentifier()
        or iskeyword(name)
        or name.startswith("_")
    ):
        raise ValueError(
            "Nazwa konfiguracji musi być poprawną nazwą modułu Python bez"
            " ścieżki."
        )
    module_name = f"{name}_start" if name in STRUCTURE_NAMES else name
    directory = Path(__file__).resolve().parent
    source = directory / f"{module_name}.py"
    if not source.is_file() or source.resolve().parent != directory:
        raise ValueError(f"Nieznana lokalna konfiguracja struktury {name!r}.")
    module = import_module(f"structures.{module_name}")
    factory = getattr(module, "build", None)
    if not callable(factory):
        raise ValueError(f"Konfiguracja {name!r} wymaga funkcji build().")
    spec = factory(**overrides)
    if not isinstance(spec, GeometrySpec):
        raise ValueError(
            f"Funkcja build() konfiguracji {name!r} musi zwracać GeometrySpec."
        )
    spec.variant = "start" if module_name in START_CONFIGURATIONS else "custom"
    spec.metadata.update(structure=spec.name, configuration=module_name)
    spec.validate()
    return spec
