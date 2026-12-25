#!/usr/bin/env python3
"""Gym members: convert between the line text and the JSON file, per SPEC.md."""

import json
import sys

STATUS_CODES = {"active": 1, "paused": 2, "cancelled": 3}
STATUS_NAMES = {code: name for name, code in STATUS_CODES.items()}

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_CODES = {name: i + 1 for i, name in enumerate(DAY_NAMES)}
DAY_NAME_OF = {i + 1: name for i, name in enumerate(DAY_NAMES)}


def days_from_civil(y, m, d):
    """Days since 1970-01-01 for a proleptic Gregorian date (Hinnant's algorithm)."""
    y -= m <= 2
    era = (y if y >= 0 else y - 399) // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468


def civil_from_days(z):
    """Inverse of days_from_civil: (year, month, day) for a day count since 1970-01-01."""
    z += 719468
    era = (z if z >= 0 else z - 146096) // 146097
    doe = z - era * 146097
    yoe = (doe - doe // 1460 + doe // 36524 - doe // 146096) // 365
    y = yoe + era * 400
    doy = doe - (365 * yoe + yoe // 4 - yoe // 100)
    mp = (5 * doy + 2) // 153
    d = doy - (153 * mp + 2) // 5 + 1
    m = mp + (3 if mp < 10 else -9)
    return y + (m <= 2), m, d


def parse_joined(text):
    """'YYYY-MM-DDTHH:MM' (UTC) -> Unix seconds."""
    date, time = text.split("T")
    y, mo, d = (int(part) for part in date.split("-"))
    hh, mm = (int(part) for part in time.split(":"))
    return days_from_civil(y, mo, d) * 86400 + hh * 3600 + mm * 60


def format_joined(seconds):
    """Unix seconds -> 'YYYY-MM-DDTHH:MM' (UTC), seconds within the minute dropped."""
    days, rest = divmod(seconds, 86400)
    y, m, d = civil_from_days(days)
    hh, rest = divmod(rest, 3600)
    mm = rest // 60
    return f"{y:04d}-{m:02d}-{d:02d}T{hh:02d}:{mm:02d}"


def parse_line(line):
    name, status, price, discount, day, start, joined = line.split(" ")
    whole, cents = price.split(".")
    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": int(whole) * 100 + int(cents),
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": int(start[:2]) * 60 + int(start[3:5]),
        "joined": parse_joined(joined),
    }


def format_line(member):
    price = member["price"]
    start = member["start"]
    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        f"{price // 100}.{price % 100:02d}",
        f"{member['discount']}%",
        DAY_NAME_OF[member["day"]],
        f"{start // 60:02d}:{start % 60:02d}",
        format_joined(member["joined"]),
    ])


def save(path):
    members = []
    for line in sys.stdin.read().splitlines():
        line = line.rstrip("\r")
        if line.strip():
            members.append(parse_line(line.strip()))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"members": members}, f, ensure_ascii=False)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = [format_line(m) for m in data["members"]]
    if out:
        sys.stdout.write("\n".join(out) + "\n")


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
