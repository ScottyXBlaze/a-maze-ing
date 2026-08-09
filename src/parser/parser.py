"""
Module that contain a converter parser.

It converts string into value.
"""

from pathlib import Path
from typing import Any

from pydantic import ValidationError

from .validator import MazeConfig


class Converter:
    """Basic parsers that use to convert string into an appropriated type.

    Raises:
        ValueError: If the string cannot be converted into the expected type
    """

    @staticmethod
    def parse_bool(value: str) -> bool:
        """Translate a string into a boolean.

        Args:
            value (str): string like TRUE, 1, YES, Y

        Raises:
            ValueError: if the string cannot be translated into a boolean

        Returns:
            bool: the translated value of the string
        """
        lowered = value.strip().lower()
        if lowered in {"true", "1", "yes", "y"}:
            return True
        if lowered in {"false", "0", "no", "n"}:
            return False
        raise ValueError(f"Invalid boolean value: {value}")

    @staticmethod
    def parse_point(value: str) -> tuple[int, int]:
        """Take a tuple like string and return its cast value into tuple.

        Args:
            value (str): the tuple in string we want to convert

        Raises:
            ValueError: if the format is not like (x, y)

        Returns:
            tuple[int, int]: the tuple in (x, y) form
        """
        cleaned = value.strip()
        if not (cleaned.startswith("(") and cleaned.endswith(")")):
            x_str, y_str = cleaned.split(",")
        else:
            x_str, y_str = cleaned[1:-1].split(",")
        return int(x_str.strip()), int(y_str.strip())


class Parser:
    """Parser class for The maze Config."""

    def __init__(self) -> None:
        """Everything starts here."""
        self.converter = Converter()
        self.default_config = {
            "WIDTH": 20,
            "HEIGHT": 20,
            "ENTRY": (0, 0),
            "EXIT": (19, 19),
            "OUTPUT_FILE": "maze_output.txt",
            "PERFECT": True,
            "SEED": 42,
            "ANIMATION": True,
            "ALGO": "AUTO",
        }

    def load_config(self, path: str) -> MazeConfig:
        """Load the configuration in the path.

        Args:
            path (str): The path of the file we want to load the config from

        Returns:
            MazeConfig: The complete maze configuration, set as default
              if there is an error
        """
        config_path = Path(path)
        config: dict[str, Any] = {}
        try:
            with config_path.open("r") as file:
                for line in file:
                    self.parse_line(line, config)
        except (FileNotFoundError, PermissionError, IsADirectoryError) as e:
            print("------------------------------------")
            print(f"Error loading file: {e}")
            print("------------------------------------")
        try:
            return MazeConfig.model_validate(config)
        except ValidationError as e:
            for error in e.errors():
                print("------------------------------------")
                print(f"Error validating config: {error["msg"]}")
                print("------------------------------------")
            print("Using default value...")
            return MazeConfig.model_validate(self.default_config)

    def parse_line(self, line: str, config: dict[str, Any]) -> None:
        """
        Parse a line and add it into the configuration file.

        Args:
            line (str): The line to parse.
            config (dict[str, Any]): The dictionnary to add the config.
        """
        if line.strip().startswith("#") or line.strip() == "":
            return
        key, value = [a.strip() for a in line.split("=", 1)]
        if key in ["ENTRY", "EXIT"]:
            config[key] = self.converter.parse_point(value)
        elif key in ["PERFECT", "ANIMATION"]:
            config[key] = self.converter.parse_bool(value)
        else:
            config[key] = value
