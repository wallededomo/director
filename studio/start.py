import json
from pathlib import Path

from studio.files import PlanError, need, read_format

HEAD = """format = {name}
title = ""
language = {language}
question = ""
question_returns = {last}
terms = []

[picture]
width = 1920
height = 1080
fps = 25
"""
SCENE = """
[[scenes]]
id = {id}
name = {name}
purpose = {purpose}
seconds = {seconds}
talk = ""
picture = ""
sound = ""
open = []
speech = {{ {lead} = 0 }}

[[shots]]
id = {shot}
scene = {id}
seconds = {seconds}
technique = "drawn"
frames = 0
inputs = []
"""


def text(name, language):
    form = read_format(name)
    scenes = need(form, "scenes", "format")
    head = HEAD.format(
        name=json.dumps(name), language=json.dumps(language), last=json.dumps(scenes[-1]["id"])
    )
    parts = [
        SCENE.format(
            lead=form["lead"],
            shot=json.dumps(scene["id"] + "-1"),
            seconds=scene["seconds"],
            **{key: json.dumps(scene[key]) for key in ("id", "name", "purpose")},
        )
        for scene in scenes
    ]
    return head + "".join(parts)


def create(name, language, path):
    path = Path(path)
    if path.exists():
        raise PlanError(f"{path} exists already; choose a new name")
    path.write_text(text(name, language))
