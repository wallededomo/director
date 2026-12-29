# The plan

The plan is a [TOML](https://toml.io) file. The [lighthouse example](../examples/lighthouse/plan.toml) shows every field.

| Field | Meaning |
| --- | --- |
| `question` | the one question that stays open until the end |
| `question_returns` | the scene that comes back to it; it has to be the last |
| `picture` | width, height and pictures per second |
| `terms` | each technical word, the scene that explains it, the plain words and the drawing |
| `scenes` | length, talk, picture, sound, open points, and the seconds each person speaks |
| `shots` | what is seen: scene, length, technique, number of drawn frames, input files |

## Techniques

| `technique` | What it is | What `frames` counts |
| --- | --- | --- |
| `plain` | a standing picture without illustration | 1 |
| `still` | a drawing or photo, moved slowly by the cutting program | 1 |
| `loop` | a short piece that repeats without a visible seam | the frames of one round |
| `drawn` | a drawing that grows with the words | the frames that differ |
| `3d` | a scene from a 3D stage | the frames that differ |

## Commands

| Command | What it does |
| --- | --- |
| `check PLAN` | checks length, speaking time, story, terms and shots |
| `board PLAN BOARD` | draws the plan as a whiteboard |
| `gate PLAN REVIEW STAGE` | tells whether the critics let the `script`, `sample` or `cut` pass |
| `todo PLAN FOLDER KEPT SECONDS_PER_FRAME` | lists the shots to draw and estimates the time |
| `keep PLAN FOLDER KEPT SHOT` | notes that a shot is drawn and looked at |

Put `python3 -m studio` before each of them. They end with 0 when all is well, with 1 when something is left to do and with 2 when a file cannot be used.
