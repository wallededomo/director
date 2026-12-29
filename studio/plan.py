from collections import Counter

from studio.files import need


def scene_ids(plan):
    return [need(scene, "id", "scene") for scene in need(plan, "scenes", "plan")]


def length(plan, form):
    total = sum(need(scene, "seconds", "scene") for scene in plan["scenes"])
    low, high = need(form, "min_seconds", "format"), need(form, "max_seconds", "format")
    if total < low:
        return [f"length: {total} s is below {low} s; ask for more material, never stretch"]
    if total > high:
        return [f"length: {total} s is above {high} s; cut the weakest scene"]
    return []


def speech(plan, form):
    spoken, findings = Counter(), []
    for scene in plan["scenes"]:
        parts = need(scene, "speech", f"scene {scene['id']}")
        spoken.update(parts)
        if sum(parts.values()) > scene["seconds"]:
            findings.append(f"scene {scene['id']}: more speech than time; add room for pauses")
    lead = need(form, "lead", "format")
    louder = [name for name, seconds in spoken.items() if name != lead and seconds >= spoken[lead]]
    if louder:
        findings.append(f"speech: {', '.join(louder)} speaks as much as {lead}; give {lead} more")
    return findings


def story(plan, _form):
    findings = []
    if not need(plan, "question", "plan").strip():
        findings.append("story: no question; write the one question that stays open until the end")
    if need(plan, "question_returns", "plan") != scene_ids(plan)[-1]:
        findings.append("story: the last scene does not come back to the question; let it")
    return findings


def term(entry, plan):
    word = need(entry, "word", "term")
    if need(entry, "scene", f"term {word}") not in scene_ids(plan):
        return [f"term {word}: its scene does not exist; name a scene id of the plan"]
    findings = [
        f"term {word}: '{key}' is empty; explain it with an everyday example and a drawing"
        for key in ("plain", "picture")
        if not need(entry, key, f"term {word}").strip()
    ]
    for scene in plan["scenes"]:
        if scene["id"] == entry["scene"]:
            return findings
        if word.lower() in need(scene, "talk", f"scene {scene['id']}").lower():
            findings.append(f"term {word}: used in {scene['id']} before it is explained; move it")
    return findings


def terms(plan, _form):
    return [line for entry in need(plan, "terms", "plan") for line in term(entry, plan)]


def shot_times(plan, _form):
    planned = Counter()
    for shot in need(plan, "shots", "plan"):
        planned[need(shot, "scene", "shot")] += need(shot, "seconds", "shot")
    return [
        f"scene {scene['id']}: shots last {planned[scene['id']]} s of {scene['seconds']} s; match them"
        for scene in plan["scenes"]
        if planned[scene["id"]] != scene["seconds"]
    ]


def plain_run(plan, form):
    limit = need(form, "max_plain_seconds", "format")
    run, findings = 0, []
    for shot in plan["shots"]:
        run = run + shot["seconds"] if need(shot, "technique", "shot") == "plain" else 0
        if run > limit:
            findings.append(f"shot {shot['id']}: {run} s without illustration; show the thought")
    return findings


CHECKS = (length, speech, story, terms, shot_times, plain_run)


def check(plan, form):
    scene_ids(plan)
    return [line for part in CHECKS for line in part(plan, form)]
