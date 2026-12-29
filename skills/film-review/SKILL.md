---
name: film-review
description: Let independent critics judge a script, a sample or a finished cut. Use before anything is spoken, rendered or released, and again after each change.
---

# Review

Weak films are cheap to mend on paper. So critics read the plan before anything is made.

## Critics

The format names the roles. The questions of each role stand in `review/criteria.toml` under the stages `script`, `sample` and `cut`; a later stage includes the earlier ones.

- **drama**: tension, humour, feeling, ending.
- **audience**: a newcomer without technical knowledge.
- **fairness**: facts, power, charged words, consent.
- **direction**: pace, camera, drawings, voices.
- **retelling**: gets only the spoken text, without title, aim or questions, and tells it again in its own words. The director compares that with the aim.

## Procedure

1. Give each critic the same version of the plan, its checksum and only its own questions. Critics do not see each other's verdicts and get no private recordings.
2. A critic gives 1 to 5 for each question: 1 missing, 2 misleading, 3 patchy, 4 convincing, 5 excellent. Below 4 it names the place, the effect on the viewer and a better version. What cannot be judged yet stays without a score.
3. Write the scores into a review file:

   ```toml
   plan_sha256 = "checksum of the plan"

   [[scores]]
   criterion = "tension"
   score = 3
   place = "scene model"
   change = "ask who loses the ship before you explain the lamp"
   ```

4. Run `python3 -m studio gate PLAN REVIEW STAGE`. There is no average: one weak point stops the film.
5. Change the plan. The old review is void then. The critic who objected reads the place again, with the scenes before and after it.

Critics that run on a model are no test audience and no source. Do not call them viewers, and check facts yourself. A passed gate is no permission to publish.
