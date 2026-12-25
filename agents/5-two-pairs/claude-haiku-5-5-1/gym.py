#!/usr/bin/env python3
"""Gym members: convert between the line text and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output
"""

import datetime
import json
import sys
from decimal import Decimal

STATUS_CODES = {"active": 1, "paused": 2, "cancelled": 3}
STATUS_NAMES = {code: name for name, code in STATUS_CODES.items()}

# ISO weekday numbers: Monday = 1 ... Sunday = 7 (matches Tuesday = 2, Friday = 5).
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

TIMESTAMP_FORMAT = "%Y-%m-%dT%H:%M"


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split(" ")

    hours, minutes = start.split(":")
    joined_dt = datetime.datetime.strptime(joined, TIMESTAMP_FORMAT).replace(
        tzinfo=datetime.timezone.utc
    )

    return {
        "name": name,
        "status": STATUS_CODES[status],
        # Price in cents, so it is an exact integer.
        "price": int((Decimal(price) * 100).to_integral_value()),
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": int(hours) * 60 + int(minutes),
        "joined": int(joined_dt.timestamp()),
    }


def format_line(member):
    cents = member["price"]
    hours, minutes = divmod(member["start"], 60)
    joined = datetime.datetime.fromtimestamp(member["joined"], tz=datetime.timezone.utc)
    return " ".join(
        [
            member["name"],
            STATUS_NAMES[member["status"]],
            "%d.%02d" % (cents // 100, cents % 100),
            "%d%%" % member["discount"],
            DAY_NAMES[member["day"]],
            "%02d:%02d" % (hours, minutes),
            joined.strftime(TIMESTAMP_FORMAT),
        ]
    )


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
    out = sys.stdout
    for member in data["members"]:
        out.write(format_line(member) + "\n")


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.stderr.write("usage: gym.py save FILE | gym.py show FILE\n")
        return 2
    if argv[1] == "save":
        save(argv[2])
    else:
        show(argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
