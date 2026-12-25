#!/usr/bin/env python3
"""Gym members: save text members to a JSON file, show them back as text.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

FILE is a JSON array with one object per member, in input order:

    [
      {
        "name": "ana",
        "status": "active",
        "price": "45.50",
        "discount": 10,
        "class_day": "Tuesday",
        "class_time": "18:30",
        "joined": "2026-03-02T09:15"
      }
    ]

"price" is kept as a string so the two decimals survive; "discount" is the
whole number of percent (0 to 100).
"""

import json
import sys

FIELDS = ("name", "status", "price", "discount", "class_day", "class_time", "joined")


def parse_line(line):
    parts = line.split(" ")
    if len(parts) != len(FIELDS):
        raise ValueError(f"expected 7 fields, got {len(parts)}: {line!r}")
    member = dict(zip(FIELDS, parts))
    member["discount"] = int(member["discount"].rstrip("%"))
    return member


def format_member(member):
    return " ".join([
        member["name"],
        member["status"],
        member["price"],
        f"{member['discount']}%",
        member["class_day"],
        member["class_time"],
        member["joined"],
    ])


def save(path):
    members = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            members.append(parse_line(line))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(members, f, indent=2)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        members = json.load(f)
    out = []
    for member in members:
        out.append(format_member(member))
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
