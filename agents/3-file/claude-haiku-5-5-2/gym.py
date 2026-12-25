#!/usr/bin/env python3
"""Gym members: convert the one-line-per-member text to and from a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encodings in FILE (fixed by SPEC.md's example):
    status    active=1, paused=2, cancelled=3
    price     monthly price as a number, e.g. 45.50 -> 45.5
    discount  whole percentage as a number, e.g. 10% -> 10
    day       ISO weekday, Monday=1 ... Sunday=7
    start     minutes since midnight, e.g. 19:00 -> 1140
    joined    Unix timestamp in seconds, UTC
"""

import calendar
import json
import sys
import time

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


def parse_line(line):
    """Turn one text line into a member dict."""
    name, status, price, discount, day, start, joined = line.split()

    hours, minutes = start.split(":")
    joined_dt = time.strptime(joined, "%Y-%m-%dT%H:%M")

    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": float(price),
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": int(hours) * 60 + int(minutes),
        "joined": calendar.timegm(joined_dt),
    }


def format_member(member):
    """Turn one member dict back into a text line."""
    hours, minutes = divmod(member["start"], 60)
    joined = time.strftime("%Y-%m-%dT%H:%M", time.gmtime(member["joined"]))
    return "{} {} {:.2f} {}% {} {:02d}:{:02d} {}".format(
        member["name"],
        STATUS_NAMES[member["status"]],
        member["price"],
        member["discount"],
        DAY_NAMES[member["day"]],
        hours,
        minutes,
        joined,
    )


def save(path):
    members = []
    for line in sys.stdin:
        if line.strip():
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
