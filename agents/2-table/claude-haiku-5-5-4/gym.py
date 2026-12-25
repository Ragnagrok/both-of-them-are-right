#!/usr/bin/env python3
"""Gym members: convert between the one-line-per-member text and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encodings chosen for the JSON fields (SPEC.md does not fix them):
    status    0 = active, 1 = paused, 2 = cancelled   (order listed in SPEC)
    price     number, e.g. 45.5 (printed with two decimals)
    discount  whole percent, e.g. 10 for "10%"
    day       0 = Monday ... 6 = Sunday               (datetime weekday())
    start     minutes after midnight, e.g. 18:30 -> 1110
    joined    Unix timestamp in seconds, UTC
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


def format_line(member):
    hours, minutes = divmod(member["start"], 60)
    joined = datetime.fromtimestamp(member["joined"], timezone.utc)
    return " ".join([
        member["name"],
        STATUSES[member["status"]],
        f"{member['price']:.2f}",
        f"{member['discount']}%",
        DAYS[member["day"]],
        f"{hours:02d}:{minutes:02d}",
        joined.strftime(JOINED_FORMAT),
    ])


def save(path):
    members = []
    for line in sys.stdin.read().splitlines():
        line = line.strip()
        if line:
            members.append(parse_line(line))
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f, indent=2)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = [format_line(m) for m in data["members"]]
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
