"""Package that contain the class for the maze generator."""

from .mazegen import (
    MazeGenerator,
    DFSSolver,
    BFSSolver,
    AStarSolver,
    BaseSolver,
)

__all__ = [
    "MazeGenerator",
    "DFSSolver",
    "BFSSolver",
    "AStarSolver",
    "BaseSolver",
]
