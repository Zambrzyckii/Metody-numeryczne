"""Wspólny generator układu FEM. Import nie uruchamia obliczeń."""

from .assembly import LinearSystem, assemble, with_boundary_temperatures
from .data import BoundaryCondition, Material, MeshData
from .geometry import Circle, GeometrySpec
from .mesh import generate_mesh

__all__ = [
    "BoundaryCondition",
    "Material",
    "MeshData",
    "Circle",
    "GeometrySpec",
    "LinearSystem",
    "generate_mesh",
    "assemble",
    "with_boundary_temperatures",
]
