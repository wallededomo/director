# Render orders

After sound and timing, one call plans every missing clip of a film. It reads two private files, starts nothing and writes nothing.

```sh
python3 -m studio.handoff STATE --plan PLAN
```

## Plan

```json
{"frames": 120, "timeline": "<sha>", "sound": "<sha>",
 "ranges": [{"beat": "opening", "first": 1, "last": 120, "kind": "station", "key": "<sha>", "sha256": null}]}
```

Every `<sha>` is 64 lowercase hexadecimal characters. `ranges` are in film order and cover the frames 1 to `frames` without gap or overlap; `first` and `last` are both inside the clip. `key` is unique and changes with every input of the clip, the timing included. `sha256` is `null` until the received file is verified.

| `kind` | Clip |
| --- | --- |
| `station` | for the render station |
| `local` | public material that is still missing |
| `private` | stays on the small machine at home, never send it away |

## State

```json
{"paused": false, "editorial_hold": false, "sound": "<sha>", "timing": "<sha>", "claims": []}
```

`sound` and `timing` name what a machine has verified, or are `null`. They count only while they equal `sound` and `timeline` of the plan, so an edit asks for new evidence. They say nothing about taste: `editorial_hold` is the decision of a human. It never stops rendering and is handed back so that nothing gets published while it is true.

`claims` holds the `key` of every clip that is ordered and not yet given up.

## Answer

| `action` | Meaning |
| --- | --- |
| `paused` | do nothing |
| `sound`, `timing` | verify this first |
| `dispatch` | send all `orders` |
| `receive` | everything missing is claimed; `missing` lists the keys |
| `assemble` | every clip is verified |

An order holds neighbouring missing and unclaimed clips of one beat and one kind: `id`, `beat`, `kind`, `first`, `last` and `ranges` with `first`, `last`, `key`. The same input gives the same output. Unusable input ends with exit code 2.

## Your adapter

1. Hold one lease, so that only one runner plans and claims.
2. Add the keys of an order to `claims` in one atomic write, then send it.
3. Verify what comes back and put its checksum into `sha256`, clip by clip.
4. Remove a claim only when the worker surely stopped or failed. The next call orders that clip again.
