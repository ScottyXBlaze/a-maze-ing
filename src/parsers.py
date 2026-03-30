from pathlib import Path

REQUIRED_KEYS = {"WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"}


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

    if key in {"WIDTH", "HEIGHT"}:
        config[key] = int(raw_value)
    elif key in {"ENTRY", "EXIT"}:
        config[key] = parse_point(raw_value)
    elif key == "OUTPUT_FILE":
        config[key] = raw_value
    elif key == "PERFECT":
        config[key] = parse_bool(raw_value)
    elif key == "MAZE_OFFSET":
        config[key] = parse_point(raw_value)
    else:
        raise ValueError(f"Unrecognized config key: {key}")


def validate_config(config: dict) -> None:
    missing = REQUIRED_KEYS - set(config)
    if missing:
        missing_keys = ", ".join(sorted(missing))
        raise ValueError(f"Missing required config keys: {missing_keys}")


def load_config(path: str) -> dict:
    config_path = Path(path)
    config: dict = {}

    with config_path.open("r", encoding="utf-8") as file:
        for line in file:
            print(line)
            parse_line(line, config)

    validate_config(config)
    return config
