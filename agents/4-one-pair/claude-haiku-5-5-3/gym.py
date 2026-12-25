#!/usr/bin/env python3
"""Gym members: convert between the member text format and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encoding in FILE (fixed by SPEC.md's example):
    status    active=1, paused=2, cancelled=3
    price     integer cents (45.50 -> 4550)
    discount  integer percent (10% -> 10)
    day       Monday=1 ... Sunday=7
    start     minutes since midnight (18:30 -> 1110)
    joined    Unix timestamp in seconds, UTC
"""

import calendar
import datetime
import json
import sys
import time

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
JOINED_FORMAT = "%Y-%m-%dT%H:%M"


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split()

    price_whole, price_frac = price.split(".")
    cents = int(price_whole) * 100 + int(price_frac)

    hours, minutes = start.split(":")

    when = datetime.datetime.strptime(joined, JOINED_FORMAT)
    timestamp = calendar.timegm(when.timetuple())

    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": cents,
        "discount": int(discount.rstrip("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": timestamp,
    }


def format_member(member):
    cents = member["price"]
    price = "%d.%02d" % (cents // 100, cents % 100)

    start = member["start"]
    hours, minutes = divmod(start, 60)

    joined = time.strftime(
        JOINED_FORMAT, time.gmtime(member["joined"])
    )

    return " ".join([
        member["name"],
        STATUSES[member["status"] - 1],
        price,
        "%d%%" % member["discount"],
        DAYS[member["day"] - 1],
        "%02d:%02d" % (hours, minutes),
        joined,
    ])


def save(path):
    members = [parse_line(line) for line in sys.stdin if line.strip()]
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
        sys.stderr.write("usage: python3 gym.py save FILE | show FILE\n")
        return 2
    command, path = argv[1], argv[2]
    if command == "save":
        save(path)
    else:
        show(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
