"""Builds the linear system for a structure and a target mesh size."""

from __future__ import annotations

from dataclasses import dataclass

from fem import LinearSystem, assemble, generate_mesh
from structures import make_structure


@dataclass
class BuiltSystem:
    """LinearSystem with the real N and nnz (target_nodes is a hint only)."""

    structure_name: str
    target_nodes: int
    system: LinearSystem
    n: int
    nnz: int


def build_system(structure_name: str, target_nodes: int) -> BuiltSystem:
    """Same calls as simulate.py, step 4: structure, mesh, assembly."""
    geometry = make_structure(structure_name)
    mesh = generate_mesh(geometry, target_nodes=target_nodes)
    system = assemble(mesh)
    return BuiltSystem(
        structure_name=structure_name,
        target_nodes=target_nodes,
        system=system,
        n=len(system.b),
        nnz=int(system.A.nnz),
    )
