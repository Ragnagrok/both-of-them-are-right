#!/usr/bin/env python3
"""Gym members: convert between the one-line-per-member text and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output
"""

import json
import sys
from datetime import datetime, timezone
from decimal import Decimal

STATUS_CODES = {"active": 1, "paused": 2, "cancelled": 3}
STATUS_NAMES = {code: name for name, code in STATUS_CODES.items()}

DAY_CODES = {
    "Monday": 1,
    "Tuesday": 2,
    "Wednesday": 3,
    "Thursday": 4,
    "Friday": 5,
    "Saturday": 6,
    "Sunday": 7,
}
DAY_NAMES = {code: name for name, code in DAY_CODES.items()}

JOINED_FORMAT = "%Y-%m-%dT%H:%M"


def parse_line(line):
    """Turn one text line into a member dict with the integer encodings."""
    name, status, price, discount, day, start, joined = line.split()

    hours, minutes = start.split(":")
    joined_at = datetime.strptime(joined, JOINED_FORMAT).replace(tzinfo=timezone.utc)

    return {
        "name": name,
        "status": STATUS_CODES[status],
        # Price in cents, so there is no floating point rounding.
        "price": int(Decimal(price) * 100),
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": int(hours) * 60 + int(minutes),
        "joined": int(joined_at.timestamp()),
    }


def format_member(member):
    """Turn a member dict back into one text line."""
    price = member["price"]
    start = member["start"]
    joined = datetime.fromtimestamp(member["joined"], tz=timezone.utc)
    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        "%d.%02d" % (price // 100, price % 100),
        "%d%%" % member["discount"],
        DAY_NAMES[member["day"]],
        "%02d:%02d" % (start // 60, start % 60),
        joined.strftime(JOINED_FORMAT),
    ])


def save(path):
    members = [parse_line(line) for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as handle:
        json.dump({"members": members}, handle)
        handle.write("\n")


def show(path):
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    for member in data["members"]:
        print(format_member(member))


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        print("usage: python3 gym.py save FILE | show FILE", file=sys.stderr)
        return 2
    command, path = argv[1], argv[2]
    if command == "save":
        save(path)
    else:
        show(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
