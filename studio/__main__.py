import argparse
import sys

from studio import board, plan, review, shots, start
from studio.files import PlanError, format_names, need, read, read_format


def arguments():
    parser = argparse.ArgumentParser(prog="studio", description="Plan and check a film.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("formats", help="list the kinds of film")
    new = commands.add_parser("new", help="start a plan from a format")
    new.add_argument("format")
    new.add_argument("language")
    new.add_argument("plan")
    commands.add_parser("check", help="check length, speech, story, terms and shots").add_argument("plan")
    drawn = commands.add_parser("board", help="draw the plan as a whiteboard")
    drawn.add_argument("plan")
    drawn.add_argument("board")
    gate = commands.add_parser("gate", help="tell whether the critics let the plan pass")
    gate.add_argument("plan")
    gate.add_argument("review")
    gate.add_argument("stage", choices=review.STAGES)
    todo = commands.add_parser("todo", help="list the shots that are new or changed")
    todo.add_argument("plan")
    todo.add_argument("folder")
    todo.add_argument("kept")
    todo.add_argument("seconds_per_frame", type=float)
    keep = commands.add_parser("keep", help="note that a shot is drawn and checked")
    keep.add_argument("plan")
    keep.add_argument("folder")
    keep.add_argument("kept")
    keep.add_argument("shot")
    return parser.parse_args()


def report(findings):
    print("\n".join(findings) if findings else "ok")
    return 1 if findings else 0


def show_todo(given, film):
    open_shots = shots.todo(film, given.folder, shots.read_kept(given.kept))
    for name, count in open_shots:
        print(f"{name}\t{count} frames")
    cost = shots.cost(film, open_shots, given.seconds_per_frame)
    print(f"draw {cost['drawn']} of {cost['shown']} frames, about {cost['minutes']} min")
    return 0


def work_on_plan(given):
    film = read(given.plan)
    form = read_format(need(film, "format", "plan"))
    if given.command == "check":
        return report(plan.check(film, form))
    if given.command == "gate":
        return report(review.gate(given.plan, read(given.review), form, given.stage))
    if given.command == "todo":
        return show_todo(given, film)
    if given.command == "board":
        board.write(film, given.board)
    else:
        shots.keep(film, given.folder, given.kept, given.shot)
    return report([])


def main():
    given = arguments()
    try:
        if given.command == "formats":
            print("\n".join(format_names()))
            return 0
        if given.command == "new":
            start.create(given.format, given.language, given.plan)
            return report([])
        return work_on_plan(given)
    except PlanError as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
