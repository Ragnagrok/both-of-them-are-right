#!/usr/bin/env python3
"""Gym members: convert between the member text and a JSON FILE (see SPEC.md)."""
import json
import sys
from datetime import datetime, timezone

# Codes used in FILE. SPEC.md shows the status and day codes only by example,
# so these are the chosen mapping: status 1-3 in the order the spec lists them,
# day Monday=1 ... Sunday=7 (ISO weekday). Price is stored in cents.
STATUS = {"active": 1, "paused": 2, "cancelled": 3}
STATUS_NAME = {code: name for name, code in STATUS.items()}

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_CODE = {name: index + 1 for index, name in enumerate(DAYS)}
DAY_NAME = {index + 1: name for index, name in enumerate(DAYS)}

JOINED_FORMAT = "%Y-%m-%dT%H:%M"


def text_to_member(line):
    name, status, price, discount, day, start, joined = line.split()
    whole, cents = price.split(".")
    hours, minutes = start.split(":")
    joined_at = datetime.strptime(joined, JOINED_FORMAT).replace(tzinfo=timezone.utc)
    return {
        "name": name,
        "status": STATUS[status],
        "price": int(whole) * 100 + int(cents),
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODE[day],
        "start": int(hours) * 60 + int(minutes),
        "joined": int(joined_at.timestamp()),
    }


def member_to_text(member):
    price = "%d.%02d" % divmod(member["price"], 100)
    start = "%02d:%02d" % divmod(member["start"], 60)
    joined = datetime.fromtimestamp(member["joined"], timezone.utc).strftime(JOINED_FORMAT)
    return " ".join([
        member["name"],
        STATUS_NAME[member["status"]],
        price,
        "%d%%" % member["discount"],
        DAY_NAME[member["day"]],
        start,
        joined,
    ])


def save(path):
    members = [text_to_member(line) for line in sys.stdin.read().splitlines() if line.strip()]
    with open(path, "w") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path) as f:
        members = json.load(f)["members"]
    for member in members:
        print(member_to_text(member))


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        print("usage: python3 gym.py save FILE | show FILE", file=sys.stderr)
        return 2
    if argv[1] == "save":
        save(argv[2])
    else:
        show(argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
