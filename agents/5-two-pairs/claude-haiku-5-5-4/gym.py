#!/usr/bin/env python3
"""Gym members: convert between the line text and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encodings used in FILE (as in the example in SPEC.md):
    status    active=1, paused=2, cancelled=3
    price     cents (45.50 -> 4550)
    discount  whole percentage (10% -> 10)
    day       ISO weekday, Monday=1 ... Sunday=7
    start     minutes since midnight (18:30 -> 1110)
    joined    Unix timestamp in seconds, UTC
"""

import calendar
import datetime
import json
import sys

STATUSES = ["active", "paused", "cancelled"]  # codes 1, 2, 3
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]  # 1..7


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split()

    hh, mm = start.split(":")
    when = datetime.datetime.strptime(joined, "%Y-%m-%dT%H:%M")

    whole, frac = price.split(".")
    cents = int(whole) * 100 + int(frac)

    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": cents,
        "discount": int(discount.rstrip("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hh) * 60 + int(mm),
        "joined": calendar.timegm(when.timetuple()),
    }


def format_member(m):
    whole, frac = divmod(m["price"], 100)
    hours, minutes = divmod(m["start"], 60)
    when = datetime.datetime.fromtimestamp(m["joined"], datetime.timezone.utc)
    return "{} {} {}.{:02d} {}% {} {:02d}:{:02d} {}".format(
        m["name"],
        STATUSES[m["status"] - 1],
        whole,
        frac,
        m["discount"],
        DAYS[m["day"] - 1],
        hours,
        minutes,
        when.strftime("%Y-%m-%dT%H:%M"),
    )


def save(path):
    members = [parse_line(line) for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for m in data["members"]:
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
