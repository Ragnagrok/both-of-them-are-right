#!/usr/bin/env python3
"""Gym members: convert between the member text format and a JSON file.

Usage:
    python3 gym.py save FILE   reads members from stdin, writes FILE
    python3 gym.py show FILE   reads FILE, prints members to stdout

File encodings (the integer fields):
    status    0 = active, 1 = paused, 2 = cancelled
    day       0 = Monday ... 6 = Sunday
    start     minutes since midnight (HH*60 + MM)
    joined    Unix timestamp in seconds, UTC
    price     JSON number, e.g. 45.5 (printed with two decimals)
    discount  JSON number, the whole percentage, e.g. 10
"""

import json
import sys
from datetime import datetime, timezone

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
JOINED_FORMAT = "%Y-%m-%dT%H:%M"


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split(" ")
    hours, minutes = start.split(":")
    joined_dt = datetime.strptime(joined, JOINED_FORMAT).replace(tzinfo=timezone.utc)
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.rstrip("%")),
        "day": DAYS.index(day),
        "start": int(hours) * 60 + int(minutes),
        "joined": int(joined_dt.timestamp()),
    }


def format_member(member):
    start = member["start"]
    joined_dt = datetime.fromtimestamp(member["joined"], tz=timezone.utc)
    return " ".join([
        member["name"],
        STATUSES[member["status"]],
        "%.2f" % member["price"],
        "%d%%" % member["discount"],
        DAYS[member["day"]],
        "%02d:%02d" % (start // 60, start % 60),
        joined_dt.strftime(JOINED_FORMAT),
    ])


def save(path):
    members = [parse_line(line) for line in sys.stdin.read().splitlines() if line.strip()]
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f, indent=2)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = "".join(format_member(m) + "\n" for m in data["members"])
    sys.stdout.write(out)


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
