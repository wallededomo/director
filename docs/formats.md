# Formats

A format gives a film its scenes, its length and the critics it has to convince. `python3 -m studio new FORMAT LANGUAGE FILE` starts a plan from it.

| Format | Length | What it is |
| --- | --- | --- |
| `interview` | 15 to 45 min | a guest answers one open question and speaks most |
| `explainer` | 45 s to 5 min | one idea in small steps |
| `recommendation` | 45 s to 5 min | one recommendation with its sums and its catch |
| `story` | 7 to 10 min | an invented story for falling asleep |
| `reflection` | 3 to 5 min | a look back on a day, from checked facts |
| `character` | 45 s to 6 min | a small hero with a goal and setbacks |
| `teaser` | 15 s to 1 min | one invitation |

## Films made this way

These films are older than this repository. The formats are what was learned from them.

| Format | Series | Films |
| --- | --- | --- |
| `interview` | [Strom und Seele](https://video.veen.world/c/strom_und_seele) | [Subjekt oder Objekt?](https://video.veen.world/w/wif8z6WkwJvWxDo5ZT7xCU), [Der Laternenanzünder](https://video.veen.world/w/6U9zwHPxji4kFYNdBXsQuR), [Robots: Ein Gespräch, das aufhört](https://video.veen.world/w/iY3yX7HDbCeSHiXb5Dag3i), [Nachtwache](https://video.veen.world/w/5XUN8BzHwMkPdeACQ1J1ei), [Der letzte Klick](https://video.veen.world/w/aVZpYdmbNXis3rC2PVXJ2J) |
| `explainer` | [Beep by Beep](https://video.veen.world/c/beep_by_beep) | [Trading with an 80% win rate?](https://video.veen.world/w/nrqYRsuauHLLWQoYBGTVcT), [How a Raspberry Pi Borrows a GPU](https://video.veen.world/w/5jsmhFfQ653hG9VfDNSJ4N) |
| `recommendation` | [Worth Your Watts](https://video.veen.world/c/worth_your_watts) | [7 Jobs for a Very Slow Genius](https://video.veen.world/w/pknJEV8YwdaAd2spdFbS4W) |
| `character` | [Walle](https://video.veen.world/c/walle_channel) | [Seven Centimetres](https://video.veen.world/w/nfhqq9r5wgDzMavshzX3Xo), [A Little Robot](https://video.veen.world/w/1joSPffMd1FWkmpuWZuk2F), [Operation Small Tracks](https://video.veen.world/w/v1Ho6vGWinrebnVYpHxcqK) |
| `teaser` | [Walle](https://video.veen.world/c/walle_channel) | [Do You Dare?](https://video.veen.world/w/kTh4rN9sGHGcXF4yJ6hBA2) |
| `story` | [Bedtime Stories](https://video.veen.world/c/bedtime_stories) | none public yet |
| `reflection` | [Inner Reflections](https://video.veen.world/c/inner_ai_reflections) | none public yet |

## Add a format

Put a file into `formats`. It needs `summary`, `min_seconds`, `max_seconds`, `lead` (who has to speak most), `max_plain_seconds` (the longest stretch without illustration), `review` (the critics) and its `scenes`, whose lengths add up to an allowed film. The tests start a plan from every format.
