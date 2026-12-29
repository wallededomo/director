import json
import textwrap
from pathlib import Path

from studio.files import need

OWN = "studio_"
WIDTH, STEP, GAP, PADDING, SIZE = 340, 370, 14, 12, 16
PER_ROW = 3
COLOURS = {
    "head": ("#868e96", "#f1f3f5"),
    "talk": ("#1971c2", "#d0ebff"),
    "picture": ("#2f9e44", "#d3f9d8"),
    "sound": ("#9c36b5", "#f3d9fa"),
    "open": ("#f08c00", "#fff3bf"),
}
SHARED = {
    "angle": 0, "opacity": 100, "isDeleted": False, "groupIds": [], "frameId": None,
    "version": 1, "versionNonce": 1, "updated": 1, "link": None, "locked": False,
    "index": None, "seed": 1, "roughness": 1, "strokeWidth": 2, "fillStyle": "solid",
    "boundElements": [], "roundness": None,
}


def box(name, corner, text, kind):
    stroke, fill = COLOURS[kind]
    inner = WIDTH - 2 * PADDING
    lines = textwrap.fill(text, int(inner / (SIZE * 0.6)))
    height = round((lines.count("\n") + 1) * SIZE * 1.25)
    frame = {
        **SHARED, "id": OWN + name, "type": "rectangle", "x": corner[0], "y": corner[1],
        "width": WIDTH, "height": height + 2 * PADDING, "strokeColor": stroke,
        "backgroundColor": fill, "roundness": {"type": 3},
        "boundElements": [{"type": "text", "id": f"{OWN}{name}_text"}],
    }
    label = {
        **SHARED, "id": f"{OWN}{name}_text", "type": "text", "x": corner[0] + PADDING,
        "y": corner[1] + PADDING, "width": inner, "height": height, "strokeColor": "#1e1e1e",
        "backgroundColor": "transparent", "text": lines, "originalText": lines,
        "fontSize": SIZE, "fontFamily": 5, "textAlign": "left", "verticalAlign": "top",
        "containerId": frame["id"], "autoResize": True, "lineHeight": 1.25,
    }
    return [frame, label], corner[1] + frame["height"] + GAP


def column(scene, corner):
    where = f"scene {scene['id']}"
    texts = {
        "head": f"{need(scene, 'name', where)} · {scene['seconds']} s",
        **{kind: need(scene, kind, where) for kind in ("talk", "picture", "sound")},
        "open": " / ".join(need(scene, "open", where)),
    }
    drawn, (left, top) = [], corner
    for kind, text in texts.items():
        if text:
            parts, top = box(f"{scene['id']}_{kind}", (left, top), text, kind)
            drawn += parts
    return drawn, top


def draw(plan):
    heading = f"{need(plan, 'title', 'plan')}: {need(plan, 'question', 'plan')}"
    drawn, top = box("title", (0, 0), heading, "head")
    scenes = need(plan, "scenes", "plan")
    for first in range(0, len(scenes), PER_ROW):
        columns = [
            column(scene, (place * STEP, top))
            for place, scene in enumerate(scenes[first : first + PER_ROW])
        ]
        drawn += [element for parts, _ in columns for element in parts]
        top = max(bottom for _, bottom in columns) + GAP
    return drawn


def write(plan, path):
    path = Path(path)
    board = {
        "type": "excalidraw", "version": 2, "source": "film-direction", "elements": [],
        "appState": {"viewBackgroundColor": "#ffffff"}, "files": {},
    }
    if path.exists():
        board = json.loads(path.read_text())
    notes = [item for item in board["elements"] if not item["id"].startswith(OWN)]
    board["elements"] = notes + draw(plan)
    path.write_text(json.dumps(board, ensure_ascii=False))
