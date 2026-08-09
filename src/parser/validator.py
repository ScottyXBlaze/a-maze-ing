"""Module that contains the class that load every config for the program."""

from typing import Self

from pydantic import BaseModel, Field, model_validator


class MazeConfig(BaseModel):
    """
    Model for Maze configuration.

    It contains every variable imported from the config file
    and validate them with pydantic features like Field and model_validator.
    """

    WIDTH: int = Field(gt=0, le=200)
    HEIGHT: int = Field(gt=0, le=100)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool
    SEED: int
    ANIMATION: bool
    ALGO: str

    @model_validator(mode="after")
    def validate_coord(self) -> Self:
        """Validate the coordinate value of the maze."""
        if not (
            0 <= self.ENTRY[0] < self.WIDTH
            and 0 <= self.ENTRY[1] < self.HEIGHT
        ):
            raise ValueError(f"Invalid config value for ENTRY: {self.ENTRY}")
        if not (
            0 <= self.EXIT[0] < self.WIDTH and 0 <= self.EXIT[1] < self.HEIGHT
        ):
            raise ValueError(f"Invalid config value for EXIT: {self.EXIT}")
        if self.ENTRY == self.EXIT:
            raise ValueError(
                "Invalid config: ENTRY and EXIT cannot be the same"
            )
        return self

    @model_validator(mode="after")
    def validate_size(self) -> Self:
        """Validate the size of the maze."""
        if self.WIDTH <= 8 or self.HEIGHT <= 6:
            print("      <<< Warning: >>>")
            print(
                "The maze is too small to include the '42' pattern.",
                "ENTRY and EXIT can be anywhere.",
                sep="\n",
            )
            print("------------------------------------")
        for pos in self.get_forty_two_positions(self.WIDTH, self.HEIGHT):
            pos_xy: tuple[int, int] = (pos[1], pos[0])
            if pos_xy == self.ENTRY or pos_xy == self.EXIT:
                raise ValueError(
                    f"Invalid config: ENTRY and EXIT cannot be at position \
    {pos_xy} reserved for '42'"
                )
        return self

    @model_validator(mode="after")
    def validate_others(self) -> Self:
        """Validate other config value like output file and algoritm."""
        if self.OUTPUT_FILE.strip() == "":
            raise ValueError("Empty string with the output file")
        if self.ALGO not in ["DFS", "BFS", "ASTAR", "AUTO"]:
            print(f"Invalid config value for ALGO: {self.ALGO}")
            print("Using ASTAR...")
            print("------------------------------------")

            self.ALGO = "ASTAR"

        return self

    @staticmethod
    def get_forty_two_positions(
        width: int, height: int
    ) -> tuple[tuple[int, int], ...]:
        """Get all the position of the 42 logo in the maze if there is one.

        Args:
            width (int): the width of the maze
            height (int): the height of the maze

        Returns:
            tuple[tuple[int, int], ...]: The list of the position of the 42
            logo in the maze, empty if there is no 42 logo
        """
        center_y: int = width // 2
        center_x: int = height // 2
        positions: set[tuple[int, int]] = set()
        if width <= 8 or height <= 6:
            return tuple(positions)
        for i in range(3, 0, -1):
            positions.update(
                [
                    (center_x - i + 1, center_y - 3),
                    (center_x - i + 1, center_y + 3),
                    (center_x + i - 1, center_y - 1),
                    (center_x + i - 1, center_y + 1),
                    (center_x, center_y - i),
                    (center_x, center_y + i),
                    (center_x + 2, center_y + i),
                    (center_x - 2, center_y + i),
                ]
            )
        return tuple(positions)
