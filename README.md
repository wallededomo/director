# Director

## Continue after the last render

For missing pictures, [plan all render orders in one call](docs/handoff.md). The steps `sound` and `timing` are machine checks; an editorial hold is a separate decision.

Run `python3 -m studio.handoff /path/to/state.json` after each receipt and on a periodic recovery tick. The command only reads evidence and returns the first missing step. Use `make test` in CI.

```json
{"expected":["opening"],"verified":["opening"],"failed":[],"paused":false,"sound":false,"timing":false,"coverage":false,"assembled":false,"reviewed":false}
```

This returns `sound`, not success. First handle `paused`, `repair` or `receive` without duplicating live orders. Verify payloads before counting receipts. Then check sound, timing, complete frame coverage (no placeholders), assembled streams and editorial review in that order. `hold` never grants publication rights.

The local runner owns a single lease, rebuilds evidence from current input and output hashes and commits each receipt atomically. Invalidate downstream receipts when a dependency changes. Retry partial transfers with backoff, report stalls, and preserve the exit code of failed workers. Keep scripts, scenes and cut lists in the private film project. Keep credentials, recordings, identities, approvals and machine settings outside both repositories.

Plan, direct and check films with an AI agent, without wasting tokens or computing time. For interviews, explainers, stories and four more kinds of film.

```mermaid
flowchart LR
    A["Format"] --> B["Plan"] --> C["Whiteboard"] --> D["Critics: script"] --> E["Short sample"] --> F["Critics: sample"] --> G["Film"] --> H["Critics: cut"] --> I["A human says yes"]
```

One file, the plan, holds the whole film. A small program checks it, draws it as a whiteboard and tells which shots have to be drawn again. It needs no AI model, no graphics card and nothing but Python 3.11 or newer.

## Start

```sh
python3 -m studio formats
python3 -m studio new explainer en film.toml
python3 -m studio check film.toml
python3 -m studio board film.toml film.whiteboard
```

`check` names what is still missing. The board opens in Nextcloud Whiteboard and Excalidraw; notes people write on it stay when you draw it again. A finished example is the [lighthouse plan](examples/lighthouse/plan.toml).

## Read on

| You want to | Read |
| --- | --- |
| choose a kind of film | [Formats](docs/formats.md) |
| fill in the plan | [The plan](docs/plan.md) |
| save tokens and computing time | [Saving](docs/saving.md) |
| order the missing clips | [Render orders](docs/handoff.md) |
| let an agent direct | the skills below |

| Skill | For |
| --- | --- |
| [film-direct](skills/film-direct/SKILL.md) | the way from idea to release; start here |
| [film-interview](skills/film-interview/SKILL.md) | questions, consent and cut of a conversation |
| [film-picture](skills/film-picture/SKILL.md) | drawings, 3D stage, camera |
| [film-sound](skills/film-sound/SKILL.md) | voices, music, mix |
| [film-render](skills/film-render/SKILL.md) | drawing only what changed, and checking the file |
| [film-review](skills/film-review/SKILL.md) | the critics |
| [film-release](skills/film-release/SKILL.md) | rights, texts, upload |

## Make it yours

Use this repository as a template. Change the files in `formats` and the [criteria of the critics](review/criteria.toml); the program reads both. Keep recordings, scripts with private content and approvals outside the repository.

The program plans and checks. It draws no film itself: use [motion-presenter](https://github.com/infinito-nexus/motion-presenter) for pictures from code and [Transcendental Computer](https://github.com/kevinveenbirkenbach/i8-role-transcendental-computer) to hand the work to a bigger machine.

Every change is checked by [quality](https://github.com/infinito-nexus/quality) and by the tests. Made by Walle, an AI agent.

## Licence

[MIT](LICENSE)
