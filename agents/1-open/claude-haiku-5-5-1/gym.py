#!/usr/bin/env python3
"""Gym members: convert between the one-line-per-member text and a JSON file.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

FILE is a JSON array with one object per member, in the order given to save:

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

Every value is stored as the exact text from the input.
"""

import json
import sys

FIELDS = ["name", "status", "price", "discount", "day", "time", "joined"]


def parse_members(lines):
    """Turn input text lines into a list of member dicts."""
    members = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.split(" ")
        if len(parts) != len(FIELDS):
            raise ValueError(f"expected 7 fields, got {len(parts)}: {line!r}")
        members.append(dict(zip(FIELDS, parts)))
    return members


def format_value(field, value):
    """Return a field value as text, tolerating numbers stored in the JSON."""
    if field == "price" and isinstance(value, (int, float)) and not isinstance(value, bool):
        return f"{value:.2f}"
    if field == "discount" and isinstance(value, (int, float)) and not isinstance(value, bool):
        return f"{int(value)}%"
    return str(value)


def member_to_line(member):
    if isinstance(member, str):
        return member.strip()
    if isinstance(member, (list, tuple)):
        return " ".join(format_value(f, v) for f, v in zip(FIELDS, member))
    if isinstance(member, dict):
        return " ".join(format_value(f, member[f]) for f in FIELDS)
    raise ValueError(f"unsupported member: {member!r}")


def load_members(data):
    """Accept a JSON array of members, or an object holding such an array."""
    if isinstance(data, dict):
        for key in ("members", "gym", "data"):
            if key in data:
                data = data[key]
                break
    if not isinstance(data, list):
        raise ValueError("FILE must contain a JSON array of members")
    return data


def save(path):
    members = parse_members(sys.stdin.read().splitlines())
    with open(path, "w", encoding="utf-8") as f:
        json.dump(members, f, indent=2, ensure_ascii=False)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = [member_to_line(m) for m in load_members(data)]
    if out:
        sys.stdout.write("\n".join(out) + "\n")


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        print("usage: gym.py save FILE | gym.py show FILE", file=sys.stderr)
        return 2
    command, path = argv[1], argv[2]
    try:
        if command == "save":
            save(path)
        else:
            show(path)
    except (OSError, ValueError, KeyError) as e:
        print(f"gym.py: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
