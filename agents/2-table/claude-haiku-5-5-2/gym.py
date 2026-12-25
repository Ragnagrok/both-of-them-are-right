#!/usr/bin/env python3
"""Convert gym members between the line text format and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

JSON encoding of each field (chosen here, since SPEC.md leaves them open):
    status    0 = active, 1 = paused, 2 = cancelled
    price     number, e.g. 45.5
    discount  integer percentage, e.g. 10 for "10%"
    day       0 = Monday ... 6 = Sunday (same as Python's weekday())
    start     minutes since midnight, e.g. 18:30 -> 1110
    joined    Unix timestamp in seconds, UTC
"""

import calendar
import json
import sys
import time

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split(" ")
    hh, mm = start.split(":")
    tm = time.strptime(joined, "%Y-%m-%dT%H:%M")
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.rstrip("%")),
        "day": DAYS.index(day),
        "start": int(hh) * 60 + int(mm),
        "joined": calendar.timegm(tm),
    }


def format_member(m):
    start = m["start"]
    tm = time.gmtime(m["joined"])
    joined = time.strftime("%Y-%m-%dT%H:%M", tm)
    return "{} {} {:.2f} {}% {} {:02d}:{:02d} {}".format(
        m["name"],
        STATUSES[m["status"]],
        m["price"],
        m["discount"],
        DAYS[m["day"]],
        start // 60,
        start % 60,
        joined,
    )


def save(path):
    members = []
    for line in sys.stdin.read().splitlines():
        if line.strip():
            members.append(parse_line(line.strip()))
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
    if argv[1] == "save":
        save(argv[2])
    else:
        show(argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
