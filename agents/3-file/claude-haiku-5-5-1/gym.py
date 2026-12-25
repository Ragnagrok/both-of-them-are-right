#!/usr/bin/env python3
"""Gym members: convert between the one-line-per-member text and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Codes used in FILE (the spec gives examples but not these tables, so they are
fixed here):
- status: active=1, paused=2, cancelled=3
- day: Monday=1 ... Sunday=7 (ISO weekday numbers)
- price: integer cents (29.00 -> 2900)
- discount: integer percentage (10% -> 10)
- start: minutes since midnight (19:00 -> 1140)
- joined: Unix timestamp in seconds, UTC
"""

import json
import sys
from datetime import datetime, timezone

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
    name, status, price, discount, day, start, joined = line.split()

    whole, cents = price.split(".")
    price_cents = int(whole) * 100 + int(cents)

    hours, minutes = start.split(":")
    start_minutes = int(hours) * 60 + int(minutes)

    joined_ts = int(
        datetime.strptime(joined, JOINED_FORMAT)
        .replace(tzinfo=timezone.utc)
        .timestamp()
    )

    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": price_cents,
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": start_minutes,
        "joined": joined_ts,
    }


def format_member(member):
    price = member["price"]
    start = member["start"]
    joined = datetime.fromtimestamp(member["joined"], timezone.utc)
    return " ".join(
        [
            member["name"],
            STATUS_NAMES[member["status"]],
            "%d.%02d" % (price // 100, price % 100),
            "%d%%" % member["discount"],
            DAY_NAMES[member["day"]],
            "%02d:%02d" % (start // 60, start % 60),
            joined.strftime(JOINED_FORMAT),
        ]
    )


def save(path):
    members = []
    for line in sys.stdin:
        if line.strip():
            members.append(parse_line(line))
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = sys.stdout
    for member in data["members"]:
        out.write(format_member(member) + "\n")


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.stderr.write(
            "usage: python3 gym.py save FILE\n"
            "       python3 gym.py show FILE\n"
        )
        return 2
    command, path = argv[1], argv[2]
    if command == "save":
        save(path)
    else:
        show(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
