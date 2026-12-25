"""Gym members: `gym.py save FILE` (stdin -> FILE), `gym.py show FILE` (FILE -> stdout).

Units in FILE, as in SPEC.md's example: price in cents, discount in percent,
start in minutes after midnight, joined in Unix seconds (UTC).
"""
import json
import sys
from datetime import datetime, timedelta

EPOCH = datetime(1970, 1, 1)

# SPEC.md's example only fixes active = 1 and Tuesday = 2. We number both lists
# from 1, in the order the spec gives them.
STATUS_CODES = {"active": 1, "paused": 2, "cancelled": 3}
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_CODES = {day: number for number, day in enumerate(DAYS, 1)}

# When reading, also take 0 for the last item of each list: other programs may
# count days from Sunday = 0, or use 0 for cancelled. We never write 0.
STATUS_NAMES = {code: name for name, code in STATUS_CODES.items()} | {0: "cancelled"}
DAY_NAMES = {code: name for name, code in DAY_CODES.items()} | {0: "Sunday"}


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    units, cents = price.split(".")
    hours, minutes = start.split(":")
    since_epoch = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": int(units) * 100 + int(cents),
        "discount": int(discount.removesuffix("%")),
        "day": DAY_CODES[day],
        "start": int(hours) * 60 + int(minutes),
        "joined": since_epoch // timedelta(seconds=1),
    }


def render(member):
    # price and discount are "number" in the spec, so they may arrive as 4550.0
    units, cents = divmod(round(member["price"]), 100)
    hours, minutes = divmod(member["start"], 60)
    joined = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        f"{units}.{cents:02}",
        f"{round(member['discount'])}%",
        DAY_NAMES[member["day"]],
        f"{hours:02}:{minutes:02}",
        joined.isoformat(timespec="minutes"),
    ])


def save(path):
    members = [parse(line) for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"members": members}, file, indent=2)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8") as file:
        members = json.load(file)["members"]
    for member in members:
        print(render(member))


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: gym.py save FILE | gym.py show FILE")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
