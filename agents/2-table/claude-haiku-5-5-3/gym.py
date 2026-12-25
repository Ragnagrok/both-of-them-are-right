#!/usr/bin/env python3
"""Gym members: convert the one-line-per-member text to and from a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encodings chosen where SPEC.md leaves the integer codes open:
    status:   active=0, paused=1, cancelled=2 (order listed in SPEC.md)
    day:      Monday=0 ... Sunday=6 (Python's datetime.weekday())
    start:    minutes since midnight, 0..1439
    joined:   Unix timestamp in seconds, UTC
    price:    number (float), printed with two decimals
    discount: number (int), printed as a whole percentage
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
    joined = datetime.fromtimestamp(member["joined"], tz=timezone.utc)
    return " ".join([
        member["name"],
        STATUSES[member["status"]],
        f"{member['price']:.2f}",
        f"{member['discount']}%",
        DAYS[member["day"]],
        f"{start // 60:02d}:{start % 60:02d}",
        joined.strftime(JOINED_FORMAT),
    ])


def save(path):
    members = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            members.append(parse_line(line))
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f, indent=2)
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
