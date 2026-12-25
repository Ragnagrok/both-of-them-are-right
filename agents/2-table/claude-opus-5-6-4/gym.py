"""Gym members: `gym.py save FILE` and `gym.py show FILE`. See SPEC.md.

SPEC.md does not fix every encoding. The ones used here are:

    status    0 active, 1 paused, 2 cancelled
    discount  a fraction: 10% is 0.1 (show also reads percentages, 10)
    day       ISO 8601: Monday is 1, Sunday is 7
    start     minutes since midnight: 18:30 is 1110
    joined    Unix timestamp in seconds, UTC
"""

import json
import sys
from datetime import datetime, timedelta

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
EPOCH = datetime(1970, 1, 1)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    since = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.rstrip("%")) / 100,
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": since // timedelta(seconds=1),
    }


def check(member, key, low, high):
    value = member[key]
    if not low <= value <= high:
        raise ValueError(f"{member['name']}: {key} is {value}, "
                         f"expected {low} to {high}")
    return value


def percent(member):
    value = check(member, "discount", 0, 100)
    # A fraction is at most 1 and is saved as a float (100% is 1.0), so an
    # integer, or anything above 1, is already a percentage.
    if isinstance(value, float) and value <= 1:
        value *= 100
    return round(value)


def render(member):
    status = STATUSES[check(member, "status", 0, 2)]
    day = DAYS[check(member, "day", 1, 7) - 1]
    hours, minutes = divmod(check(member, "start", 0, 24 * 60 - 1), 60)
    joined = EPOCH + timedelta(seconds=member["joined"])
    return (f"{member['name']} {status} {member['price']:.2f} "
            f"{percent(member)}% {day} {hours:02}:{minutes:02} "
            f"{joined.isoformat(timespec='minutes')}")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "show"):
        sys.exit("usage: gym.py save|show FILE")
    command, path = sys.argv[1:]
    if command == "save":
        members = [parse(line) for line in sys.stdin if line.strip()]
        with open(path, "w", encoding="utf-8") as file:
            json.dump({"members": members}, file, indent=2)
            file.write("\n")
    else:
        with open(path, encoding="utf-8") as file:
            members = json.load(file)["members"]
        try:
            lines = [render(member) for member in members]
        except (ValueError, OverflowError) as error:
            sys.exit(f"gym.py: cannot read {path}: {error}")
        for line in lines:
            print(line)


if __name__ == "__main__":
    main()
