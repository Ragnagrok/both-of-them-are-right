#!/usr/bin/env python3
"""Gym members: convert between the line text and the JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encoding choices (inferred from the example in SPEC.md):
  status    active=1, paused=2, cancelled=3
  price     cents as an integer (45.50 -> 4550)
  discount  integer percentage (10% -> 10)
  day       ISO weekday, Monday=1 ... Sunday=7
  start     minutes since midnight (18:30 -> 1110)
  joined    Unix timestamp, UTC (2026-03-02T09:15 -> 1772442900)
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
    """Turn one text line into a member dict for the JSON file."""
    name, status, price, discount, day, start, joined = line.split()

    whole, _, cents = price.partition(".")
    cents = (cents + "00")[:2]  # "45.5" would also work, though the spec says two decimals
    price_cents = int(whole) * 100 + int(cents)

    hh, mm = start.split(":")
    start_minutes = int(hh) * 60 + int(mm)

    date_part, time_part = joined.split("T")
    year, month, dom = (int(x) for x in date_part.split("-"))
    hour, minute = (int(x) for x in time_part.split(":"))
    timestamp = calendar.timegm((year, month, dom, hour, minute, 0))

    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": price_cents,
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": start_minutes,
        "joined": timestamp,
    }


def format_member(member):
    """Turn one member dict back into a text line."""
    price = "%d.%02d" % divmod(member["price"], 100)

    start_hh, start_mm = divmod(member["start"], 60)
    start = "%02d:%02d" % (start_hh, start_mm)

    tm = time.gmtime(member["joined"])
    joined = time.strftime("%Y-%m-%dT%H:%M", tm)

    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        price,
        "%d%%" % member["discount"],
        DAY_NAMES[member["day"]],
        start,
        joined,
    ])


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
    for member in data["members"]:
        print(format_member(member))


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
