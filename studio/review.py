from studio.files import ROOT, PlanError, digest, need, read

STAGES = ("script", "sample", "cut")
PASS = 4


def wanted(form, stage):
    reached = STAGES[: STAGES.index(stage) + 1]
    roles = need(form, "review", "format")
    return [
        item
        for item in read(ROOT / "review" / "criteria.toml")["criteria"]
        if item["role"] in roles and item["stage"] in reached
    ]


def judge(item, scores):
    name = f"{item['role']}/{item['id']}"
    if item["id"] not in scores:
        return [f"{name}: not judged; let the {item['role']} critic answer: {item['question']}"]
    entry = scores[item["id"]]
    score = need(entry, "score", name)
    if score not in range(1, 6):
        raise PlanError(f"{name}: score {score} is no whole number from 1 to 5; correct it")
    if score >= PASS:
        return []
    return [f"{name}: {score} of 5 at {need(entry, 'place', name)}; {need(entry, 'change', name)}"]


def gate(plan_path, review, form, stage):
    if need(review, "plan_sha256", "review") != digest(plan_path):
        return ["review: it judges another version of the plan; let the critics read this one"]
    scores = {need(entry, "criterion", "score"): entry for entry in need(review, "scores", "review")}
    return [line for item in wanted(form, stage) for line in judge(item, scores)]
