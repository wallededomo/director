import hashlib
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PlanError(ValueError):
    """A file of the film that cannot be used as it is."""


def need(table, key, where):
    if key not in table:
        raise PlanError(f"{where}: '{key}' is missing; add it, the example plan shows how")
    return table[key]


def read(path):
    try:
        with Path(path).open("rb") as file:
            return tomllib.load(file)
    except FileNotFoundError as error:
        raise PlanError(f"{path} does not exist; check the path") from error
    except tomllib.TOMLDecodeError as error:
        raise PlanError(f"{path} is not valid TOML, correct it: {error}") from error


def format_names():
    return sorted(path.stem for path in (ROOT / "formats").glob("*.toml"))


def read_format(name):
    if name not in format_names():
        raise PlanError(f"format '{name}' is unknown; choose one of {', '.join(format_names())}")
    return read(ROOT / "formats" / f"{name}.toml")


def digest(path):
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    except FileNotFoundError as error:
        raise PlanError(f"{path} does not exist; deliver it before you render") from error
