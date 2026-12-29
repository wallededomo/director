from pathlib import Path

from studio.files import ROOT, read, read_format

FOLDER = ROOT / "examples" / "lighthouse"
PLAN = FOLDER / "plan.toml"


def film():
    return read(PLAN)


def form():
    return read_format(film()["format"])


def scratch(name):
    return Path(name) / "plan.toml"
