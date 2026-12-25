#!/usr/bin/env python3
"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

# SPEC.md does not list these codes. Both are assumed to count from 0.
STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
EPOCH = datetime(1970, 1, 1)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    since = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": int(price.replace(".", "")),        # cents
        "discount": int(discount.rstrip("%")),       # percent
        "day": DAYS.index(day),
        "start": int(hours) * 60 + int(minutes),     # minutes after midnight
        "joined": since // timedelta(seconds=1),     # Unix time, seconds
    }


def decode(names, code, what):
    if not 0 <= code < len(names):
        raise SystemExit(f"gym.py: unknown {what} code: {code}")
    return names[code]


def render(m):
    # "number" fields may have been written as 2900.0
    price, discount = round(m["price"]), round(m["discount"])
    joined = EPOCH + timedelta(seconds=m["joined"])
    return " ".join([
        m["name"],
        decode(STATUSES, m["status"], "status"),
        f"{price // 100}.{price % 100:02d}",
        f"{discount}%",
        decode(DAYS, m["day"], "day"),
        f"{m['start'] // 60:02d}:{m['start'] % 60:02d}",
        joined.isoformat(timespec="minutes"),
    ])


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        raise SystemExit("usage: gym.py save FILE | gym.py show FILE")
    if argv[1] == "save":
        sys.stdin.reconfigure(encoding="utf-8")
        members = [parse(line) for line in sys.stdin if line.strip()]
        with open(argv[2], "w", encoding="utf-8") as f:
            json.dump({"members": members}, f, indent=2)
            f.write("\n")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        with open(argv[2], encoding="utf-8") as f:
            members = json.load(f)["members"]
        for line in [render(m) for m in members]:
            print(line)


if __name__ == "__main__":
    main(sys.argv)
