"""Save gym members to a JSON file and show them again. See SPEC.md.

SPEC.md does not say how some values are encoded. This program uses:

    status    0 active, 1 paused, 2 cancelled
    price     currency units, 45.50 -> 45.5
    discount  a fraction from 0 to 1, 10% -> 0.1
    day       0 Monday ... 6 Sunday
    start     minutes since midnight, 18:30 -> 1110
    joined    Unix time in seconds, UTC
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
    hour, minute = start.split(":")
    since_epoch = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.rstrip("%")) / 100,
        "day": DAYS.index(day),
        "start": int(hour) * 60 + int(minute),
        "joined": since_epoch // timedelta(seconds=1),
    }


def integer(member, key, low, high):
    value = member[key]
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{key} {value!r} is not an integer "
                         f"from {low} to {high}")
    return value


def format_member(member):
    status = STATUSES[integer(member, "status", 0, len(STATUSES) - 1)]
    day = DAYS[integer(member, "day", 0, len(DAYS) - 1)]
    hour, minute = divmod(integer(member, "start", 0, 24 * 60 - 1), 60)

    discount = member["discount"]
    percent = round(discount * 100)
    if not 0 <= discount <= 1 or abs(discount * 100 - percent) > 1e-6:
        raise ValueError(f"discount {discount!r} is not a whole percentage "
                         "written as a fraction from 0 to 1")

    try:
        joined = EPOCH + timedelta(seconds=member["joined"])
    except OverflowError:
        raise ValueError(f"joined {member['joined']!r} is not a Unix time "
                         "in seconds") from None

    return (f"{member['name']} {status} {member['price']:.2f} {percent}% "
            f"{day} {hour:02}:{minute:02} "
            f"{joined.isoformat(timespec='minutes')}")


def save(path):
    members = [parse(line) for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"members": members}, file, indent=2)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8") as file:
        members = json.load(file)["members"]
    lines = []
    for number, member in enumerate(members, 1):
        try:
            lines.append(format_member(member))
        except ValueError as error:
            sys.exit(f"gym.py: {path}: member {number}: {error}")
    for line in lines:
        print(line)


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: python3 gym.py save|show FILE")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
