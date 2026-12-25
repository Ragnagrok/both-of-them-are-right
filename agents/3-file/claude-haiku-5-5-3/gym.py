#!/usr/bin/env python3
"""Gym members: convert between the one-line-per-member text and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encodings chosen for the JSON file (SPEC.md leaves these open; the example
suggests the values below):

- status: active=1, paused=2, cancelled=3
- day: Monday=1 ... Sunday=7 (ISO weekday numbers)
- price: integer cents (the example's 2900 and 5250 read as 29.00 and 52.50)
- discount: the whole percentage (10% -> 10)
- start: minutes since midnight (18:30 -> 1110)
- joined: seconds since the Unix epoch, UTC
"""

import calendar
import json
import sys
import time
from decimal import Decimal

STATUSES = ["active", "paused", "cancelled"]  # codes 1, 2, 3
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]  # codes 1..7


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split(" ")
    hours, minutes = start.split(":")
    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": int((Decimal(price) * 100).to_integral_value()),
        "discount": int(discount.rstrip("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": calendar.timegm(time.strptime(joined, "%Y-%m-%dT%H:%M")),
    }


def format_member(m):
    cents = m["price"]
    hours, minutes = divmod(m["start"], 60)
    joined = time.strftime("%Y-%m-%dT%H:%M", time.gmtime(m["joined"]))
    return "{} {} {}.{:02d} {}% {} {:02d}:{:02d} {}".format(
        m["name"],
        STATUSES[m["status"] - 1],
        cents // 100,
        cents % 100,
        m["discount"],
        DAYS[m["day"] - 1],
        hours,
        minutes,
        joined,
    )


def save(path):
    members = [parse_line(line) for line in sys.stdin.read().splitlines() if line.strip()]
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        members = json.load(f)["members"]
    for m in members:
        print(format_member(m))


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        print("usage: gym.py save FILE | gym.py show FILE", file=sys.stderr)
        return 2
    if argv[1] == "save":
        save(argv[2])
    else:
        show(argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
