#!/usr/bin/env python3
"""Gym members: convert between the line text format and a JSON file.

    python3 gym.py save FILE    reads members from stdin, writes FILE
    python3 gym.py show FILE    reads FILE, prints members to stdout
"""

import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from decimal import Decimal

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split(" ")

    joined_dt = datetime.strptime(joined, "%Y-%m-%dT%H:%M").replace(tzinfo=timezone.utc)
    hours, minutes = start.split(":")

    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(Decimal(price)),
        "discount": int(discount.rstrip("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": int(joined_dt.timestamp()),
    }


def format_member(member):
    hours, minutes = divmod(member["start"], 60)
    joined = datetime.fromtimestamp(member["joined"], timezone.utc)
    return " ".join([
        member["name"],
        STATUSES[member["status"]],
        "%.2f" % member["price"],
        "%d%%" % member["discount"],
        DAYS[member["day"] - 1],
        "%02d:%02d" % (hours, minutes),
        joined.strftime("%Y-%m-%dT%H:%M"),
    ])


def save(path):
    text = sys.stdin.buffer.read().decode("utf-8")
    members = [parse_line(line) for line in text.split("\n") if line != ""]
    data = json.dumps({"members": members}, ensure_ascii=False) + "\n"

    # Write to a temporary file in the same directory, then rename it over FILE,
    # so an existing FILE is replaced in one step.
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".gym-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data.encode("utf-8"))
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def show(path):
    with open(path, "rb") as f:
        data = json.loads(f.read().decode("utf-8"))
    out = "".join(format_member(m) + "\n" for m in data["members"])
    sys.stdout.buffer.write(out.encode("utf-8"))
    sys.stdout.buffer.flush()


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.stderr.write("usage: python3 gym.py save FILE | show FILE\n")
        return 2
    if argv[1] == "save":
        save(argv[2])
    else:
        show(argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
