#!/usr/bin/env python3
"""Gym members: convert between the text format and the JSON file format.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output
"""

import calendar
import datetime
import json
import sys

STATUSES = ["active", "paused", "cancelled"]          # codes 1, 2, 3
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]               # codes 1..7 (ISO weekday)
FIELDS = ["name", "status", "price", "discount", "day", "start", "joined"]


def parse_line(line):
    """Text line -> member dict (the JSON object for one member)."""
    name, status, price, discount, day, start, joined = line.split(" ")

    # price: "45.50" -> 4550 (integer cents)
    whole, _, frac = price.partition(".")
    frac = (frac + "00")[:2]
    cents = int(whole) * 100 + int(frac)

    # discount: "10%" -> 10
    discount_value = int(discount.rstrip("%"))

    # start: "18:30" -> 1110 (minutes after midnight)
    hours, minutes = start.split(":")
    start_minutes = int(hours) * 60 + int(minutes)

    # joined: "2026-03-02T09:15" in UTC -> Unix timestamp in seconds
    when = datetime.datetime.strptime(joined, "%Y-%m-%dT%H:%M")
    timestamp = calendar.timegm(when.timetuple())

    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": cents,
        "discount": discount_value,
        "day": DAYS.index(day) + 1,
        "start": start_minutes,
        "joined": timestamp,
    }


def format_member(member):
    """Member dict -> text line."""
    status = STATUSES[member["status"] - 1]
    cents = member["price"]
    price = "%d.%02d" % (cents // 100, cents % 100)
    day = DAYS[member["day"] - 1]
    start = "%02d:%02d" % divmod(member["start"], 60)
    when = datetime.datetime.fromtimestamp(member["joined"], datetime.timezone.utc)
    joined = when.strftime("%Y-%m-%dT%H:%M")
    return " ".join([
        member["name"], status, price, "%d%%" % member["discount"],
        day, start, joined,
    ])


def save(path):
    members = []
    for line in sys.stdin:
        line = line.rstrip("\r\n")
        if line.strip() == "":
            continue
        members.append(parse_line(line))
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = []
    for member in data["members"]:
        out.append(format_member(member))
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
