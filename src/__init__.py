"""Source package for a-maze-ing."""

from .input_validation import InputParser
from .parser import MazeConfig, Parser

__all__: list[str] = [
    "InputParser",
    "MazeConfig",
    "Parser"
]
