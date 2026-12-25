#!/usr/bin/env python3
"""Gym members: convert between the line text format and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

Encoding used in FILE (chosen to match the example in SPEC.md):
    status    active=1, paused=2, cancelled=3
    price     integer cents (45.50 -> 4550)
    discount  integer percentage (10% -> 10)
    day       ISO weekday, Monday=1 ... Sunday=7
    start     minutes since midnight (18:30 -> 1110)
    joined    Unix timestamp in seconds, UTC
"""

import calendar
import datetime
import json
import sys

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


def parse_price(text):
    """'45.50' -> 4550 (cents). The input always has two decimals."""
    whole, _, frac = text.partition(".")
    frac = (frac + "00")[:2]
    return int(whole) * 100 + int(frac)


def format_price(cents):
    cents = int(round(cents))  # tolerate a float such as 4550.0 written by another program
    return "%d.%02d" % (cents // 100, cents % 100)


def parse_time(text):
    hours, minutes = text.split(":")
    return int(hours) * 60 + int(minutes)


def format_time(minutes):
    return "%02d:%02d" % (minutes // 60, minutes % 60)


def parse_joined(text):
    moment = datetime.datetime.strptime(text, JOINED_FORMAT)
    return calendar.timegm(moment.timetuple())


def format_joined(seconds):
    moment = datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc)
    return moment.strftime(JOINED_FORMAT)


def text_to_members(text):
    members = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        name, status, price, discount, day, start, joined = line.split(" ")
        members.append({
            "name": name,
            "status": STATUS_CODES[status],
            "price": parse_price(price),
            "discount": int(discount.rstrip("%")),
            "day": DAY_CODES[day],
            "start": parse_time(start),
            "joined": parse_joined(joined),
        })
    return members


def members_to_text(members):
    lines = []
    for m in members:
        lines.append(" ".join([
            m["name"],
            STATUS_NAMES[m["status"]],
            format_price(m["price"]),
            "%d%%" % int(round(m["discount"])),
            DAY_NAMES[m["day"]],
            format_time(m["start"]),
            format_joined(m["joined"]),
        ]))
    return "".join(line + "\n" for line in lines)


def save(path):
    members = text_to_members(sys.stdin.read())
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    sys.stdout.write(members_to_text(data["members"]))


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
