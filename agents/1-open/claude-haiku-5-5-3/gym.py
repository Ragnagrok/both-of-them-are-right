#!/usr/bin/env python3
"""Gym members: save text members to a JSON file, and show them again.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

FILE format: a JSON array of strings, one string per member, each string being
the member's line exactly as it appears in the text (seven space-separated
fields). Example:

    ["ana active 45.50 10% Tuesday 18:30 2026-03-02T09:15"]
"""

import json
import sys


def save(path):
    members = [line for line in sys.stdin.read().splitlines() if line.strip()]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(members, f, indent=2, ensure_ascii=False)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        members = json.load(f)
    for member in members:
        sys.stdout.write(member + "\n")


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
