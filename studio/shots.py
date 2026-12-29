import hashlib
import json
from pathlib import Path

from studio.files import PlanError, digest, need

TECHNIQUES = ("plain", "still", "loop", "drawn", "3d")


def fingerprint(plan, shot, folder):
    inputs = {name: digest(Path(folder) / name) for name in need(shot, "inputs", "shot")}
    look = {key: value for key, value in shot.items() if key not in ("scene", "seconds")}
    if shot["technique"] not in ("still", "loop"):
        look["seconds"] = shot["seconds"]
    source = json.dumps([need(plan, "picture", "plan"), look, inputs], sort_keys=True)
    return hashlib.sha256(source.encode()).hexdigest()


def frames(plan, shot):
    where = f"shot {need(shot, 'id', 'shot')}"
    if need(shot, "technique", where) not in TECHNIQUES:
        raise PlanError(f"{where}: unknown technique; choose one of {', '.join(TECHNIQUES)}")
    drawn = need(shot, "frames", where)
    shown = shot["seconds"] * need(plan["picture"], "fps", "picture")
    if drawn > shown:
        raise PlanError(f"{where}: draws {drawn} frames but shows {shown}; draw no spare frames")
    return drawn


def todo(plan, folder, kept):
    return [
        (shot["id"], frames(plan, shot))
        for shot in need(plan, "shots", "plan")
        if (shot["id"], fingerprint(plan, shot, folder)) not in kept.items()
    ]


def cost(plan, open_shots, seconds_per_frame):
    shown = sum(shot["seconds"] for shot in plan["shots"]) * plan["picture"]["fps"]
    drawn = sum(count for _, count in open_shots)
    minutes = drawn * seconds_per_frame * 1.2 / 60
    return {"shown": shown, "drawn": drawn, "minutes": round(minutes, 1)}


def read_kept(path):
    path = Path(path)
    return json.loads(path.read_text()) if path.exists() else {}


def keep(plan, folder, path, name):
    found = [shot for shot in plan["shots"] if shot["id"] == name]
    if not found:
        raise PlanError(f"shot {name} is not in the plan; use an id that `todo` prints")
    kept = {**read_kept(path), name: fingerprint(plan, found[0], folder)}
    draft = Path(path).with_suffix(".tmp")
    draft.write_text(json.dumps(kept, indent=2, sort_keys=True))
    draft.replace(path)
