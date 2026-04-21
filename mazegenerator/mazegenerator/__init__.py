"""Package that contain the class for the maze generator."""

from .generator import MazeGenerator
from .solver import BaseSolver, AStarSolver, BFSSolver, DFSSolver

__all__: list[str] = [
    "MazeGenerator",
    "BaseSolver",
    "AStarSolver",
    "BFSSolver",
    "DFSSolver",
]
