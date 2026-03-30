from pathlib import Path

REQUIRED_KEYS = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT",
    "SEED"
}
DEFAULT_CONFIG = {
    "WIDTH": 20,
    "HEIGHT": 20,
    "ENTRY": (0, 0),
    "EXIT": (19, 19),
    "OUTPUT_FILE": "maze_output.txt",
    "PERFECT": True,
    "SEED": 42,
}


def parse_bool(value: str) -> bool:
    """Translate a string into a boolean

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


def parse_point(value: str) -> tuple[int, int]:
    """Take a tuple like string and return its casted value into tuple

    Args:
        value (str): the tuple in string we want to convert

    Raises:
        ValueError: if the format is not like (x, y)

    Returns:
        tuple[int, int]: the tuple in (x, y) form
    """
    cleaned = value.strip()
    if not (cleaned.startswith("(") and cleaned.endswith(")")):
        raise ValueError(
            f"Invalid point format: {value}. Expected format: (x,y)"
        )

    x_str, y_str = cleaned[1:-1].split(",")
    return int(x_str.strip()), int(y_str.strip())


def parse_line(line: str, config: dict) -> None:
    """Take all the string to convert them into key/value with a dictionnary

    Args:
        line (str): the string we want to convert
        config (dict): the dictionary we want to put the config

    Raises:
        ValueError: if the format is invalid (no '=')
        ValueError: if the key is unrecognized
    """
    stripped = line.strip()

    if not stripped or stripped.startswith("#"):
        return

    if "=" not in stripped:
        raise ValueError(f"Invalid config line (missing '='): {stripped}")

    key, raw_value = (part.strip() for part in stripped.split("=", 1))

    if key in {"WIDTH", "HEIGHT", "SEED"}:
        config[key] = int(raw_value)
    elif key in {"ENTRY", "EXIT"}:
        config[key] = parse_point(raw_value)
    elif key == "OUTPUT_FILE":
        config[key] = raw_value
    elif key == "PERFECT":
        config[key] = parse_bool(raw_value)
    else:
        raise ValueError(f"Unrecognized config key: {key}")


def get_forty_two_positions(width, height):
    center_y = width // 2
    center_x = height // 2
    positions = []
    if width <= 8 or height <= 6:
        return tuple(positions)
    for i in range(3, 0, -1):
        positions.extend(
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


def validate_config(config: dict) -> None:
    if not (0 < config["WIDTH"] <= 100):
        raise ValueError(f"Invalid config value for WIDTH: {config['WIDTH']}")
    if not (0 < config["HEIGHT"] <= 100):
        raise ValueError(
            f"Invalid config value for HEIGHT: {config['HEIGHT']}"
            )
    if not (
        0 <= config["ENTRY"][0] < config["WIDTH"]
        and 0 <= config["ENTRY"][1] < config["HEIGHT"]
    ):
        raise ValueError(f"Invalid config value for ENTRY: {config['ENTRY']}")
    if not (
        0 <= config["EXIT"][0] < config["WIDTH"]
        and 0 <= config["EXIT"][1] < config["HEIGHT"]
    ):
        raise ValueError(f"Invalid config value for EXIT: {config['EXIT']}")
    if config["ENTRY"] == config["EXIT"]:
        raise ValueError("Invalid config: ENTRY and EXIT cannot be the same")
    for pos in get_forty_two_positions(config["WIDTH"], config["HEIGHT"]):
        # pos is (row, col), convert to (x, y) for comparison
        pos_xy = (pos[1], pos[0])
        if pos_xy == config["ENTRY"] or pos_xy == config["EXIT"]:
            raise ValueError(
                f"Invalid config: ENTRY and EXIT cannot be at position \
{pos_xy} reserved for '42'"
            )


def check_missing(config: dict) -> None:
    missing = REQUIRED_KEYS - set(config)
    if missing:
        missing_keys = ", ".join(sorted(missing))
        raise ValueError(f"Missing required config keys: {missing_keys}")
    validate_config(config)


def load_config(path: str) -> dict[str, int | tuple[int, int] | str | bool]:
    config_path = Path(path)
    config: dict = {}

    with config_path.open("r") as file:
        for line in file:
            try:
                parse_line(line, config)
            except ValueError as e:
                print(f"Error parsing line: {line.strip()}")
                print(f"Reason: {e}")
                print("Using default value...")
                return DEFAULT_CONFIG
    try:
        check_missing(config)
        return config
    except ValueError as e:
        print(f"Invalid config: {e}")
        print("Using default value...")
        return DEFAULT_CONFIG
