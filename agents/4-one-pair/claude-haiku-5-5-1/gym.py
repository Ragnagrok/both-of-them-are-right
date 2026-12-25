#!/usr/bin/env python3
"""Gym members: convert between the one-line text format and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output
"""

import json
import sys
from datetime import datetime, timezone
from decimal import Decimal

# Codes used in the JSON file. active=1 and paused=2 are given by the example
# in SPEC.md; cancelled=3 and Monday=1 ... Sunday=7 follow the same order.
STATUS_CODES = {"active": 1, "paused": 2, "cancelled": 3}
STATUS_NAMES = {code: name for name, code in STATUS_CODES.items()}

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]
DAY_CODES = {name: i + 1 for i, name in enumerate(DAY_NAMES)}
DAY_FROM_CODE = {code: name for name, code in DAY_CODES.items()}

TIME_FORMAT = "%Y-%m-%dT%H:%M"


def parse_line(line):
    """Turn one text line into a member dict for the JSON file."""
    name, status, price, discount, day, start, joined = line.split(" ")

    # Price is stored in cents, as an integer.
    cents = int((Decimal(price) * 100).to_integral_value())

    hours, minutes = start.split(":")
    joined_dt = datetime.strptime(joined, TIME_FORMAT).replace(tzinfo=timezone.utc)

    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": cents,
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": int(hours) * 60 + int(minutes),
        "joined": int(joined_dt.timestamp()),
    }


def format_member(member):
    """Turn one member dict from the JSON file back into a text line."""
    cents = member["price"]
    price = "%d.%02d" % (cents // 100, cents % 100)

    start = member["start"]
    start_text = "%02d:%02d" % (start // 60, start % 60)

    joined = datetime.fromtimestamp(member["joined"], tz=timezone.utc)
    joined_text = joined.strftime(TIME_FORMAT)

    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        price,
        "%d%%" % member["discount"],
        DAY_FROM_CODE[member["day"]],
        start_text,
        joined_text,
    ])


def save(path):
    members = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            members.append(parse_line(line))
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = [format_member(m) for m in data["members"]]
    if out:
        sys.stdout.write("\n".join(out) + "\n")


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.stderr.write("usage: gym.py save FILE | gym.py show FILE\n")
        return 2
    command, path = argv[1], argv[2]
    if command == "save":
        save(path)
    else:
        show(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
