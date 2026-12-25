#!/usr/bin/env python3
"""Gym members: save text from stdin to a JSON file, show a JSON file as text.

Usage:
    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

JSON file format (FILE):
    A JSON array, one object per member, in the order given to save.
    Every value is a string, exactly as it appeared in the text, so prices
    like "45.50" and discounts like "10%" are kept verbatim:

    [
      {
        "name": "ana",
        "status": "active",
        "price": "45.50",
        "discount": "10%",
        "day": "Tuesday",
        "time": "18:30",
        "joined": "2026-03-02T09:15"
      }
    ]
"""

import json
import sys

FIELDS = ("name", "status", "price", "discount", "day", "time", "joined")


def read_members_text(stream):
    members = []
    for line in stream:
        line = line.rstrip("\r\n")
        if not line.strip():
            continue
        parts = line.split(" ")
        if len(parts) != len(FIELDS):
            raise ValueError(f"expected {len(FIELDS)} fields, got {len(parts)}: {line!r}")
        members.append(dict(zip(FIELDS, parts)))
    return members


def save(path):
    members = read_members_text(sys.stdin)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(members, f, indent=2)
        f.write("\n")


def show(path):
    with open(path, "r", encoding="utf-8") as f:
        members = json.load(f)
    out = sys.stdout
    for m in members:
        out.write(" ".join(m[field] for field in FIELDS) + "\n")


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.stderr.write(__doc__)
        return 2
    command, path = argv[1], argv[2]
    try:
        if command == "save":
            save(path)
        else:
            show(path)
    except (OSError, ValueError) as e:
        sys.stderr.write(f"gym.py: {e}\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
