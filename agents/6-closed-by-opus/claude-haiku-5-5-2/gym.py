#!/usr/bin/env python3
"""Gym members: convert between the text format and the JSON file format.

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

See SPEC.md for the formats.
"""

import json
import sys

STATUS_CODES = {"active": 1, "paused": 2, "cancelled": 3}
STATUS_NAMES = {code: name for name, code in STATUS_CODES.items()}

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]
DAY_CODES = {name: i + 1 for i, name in enumerate(DAY_NAMES)}

SECONDS_PER_DAY = 86400


def days_from_civil(year, month, day):
    """Days since 1970-01-01 for a proleptic Gregorian date (integer math only)."""
    if month <= 2:
        year -= 1
    era = year // 400                      # floor division works for negative years
    yoe = year - era * 400
    mp = month + 9 if month <= 2 else month - 3
    doy = (153 * mp + 2) // 5 + day - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468


def civil_from_days(days):
    """Inverse of days_from_civil: returns (year, month, day)."""
    z = days + 719468
    era = z // 146097
    doe = z - era * 146097
    yoe = (doe - doe // 1460 + doe // 36524 - doe // 146096) // 365
    year = yoe + era * 400
    doy = doe - (365 * yoe + yoe // 4 - yoe // 100)
    mp = (5 * doy + 2) // 153
    day = doy - (153 * mp + 2) // 5 + 1
    month = mp + 3 if mp < 10 else mp - 9
    if month <= 2:
        year += 1
    return year, month, day


def parse_price(text):
    """'45.50' -> 4550 (hundredths)."""
    if "." in text:
        whole, frac = text.split(".", 1)
    else:
        whole, frac = text, ""
    frac = (frac + "00")[:2]
    sign = -1 if whole.startswith("-") else 1
    return sign * (abs(int(whole or "0")) * 100 + int(frac))


def format_price(cents):
    """4550 -> '45.50'."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}{cents // 100}.{cents % 100:02d}"


def parse_joined(text):
    """'2026-03-02T09:15' (UTC) -> Unix seconds."""
    date, clock = text.split("T", 1)
    year, month, day = (int(p) for p in date.split("-"))
    hour, minute = (int(p) for p in clock.split(":"))
    return (days_from_civil(year, month, day) * SECONDS_PER_DAY
            + hour * 3600 + minute * 60)


def format_joined(seconds):
    """Unix seconds -> '2026-03-02T09:15' (UTC)."""
    days, rest = divmod(seconds, SECONDS_PER_DAY)
    year, month, day = civil_from_days(days)
    hour, rest = divmod(rest, 3600)
    minute = rest // 60
    return f"{year:04d}-{month:02d}-{day:02d}T{hour:02d}:{minute:02d}"


def text_to_member(line):
    name, status, price, discount, day, start, joined = line.split()
    hh, mm = start.split(":")
    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": parse_price(price),
        "discount": int(discount.rstrip("%")),
        "day": DAY_CODES[day],
        "start": int(hh) * 60 + int(mm),
        "joined": parse_joined(joined),
    }


def member_to_text(member):
    hh, mm = divmod(member["start"], 60)
    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        format_price(member["price"]),
        f"{member['discount']}%",
        DAY_NAMES[member["day"] - 1],
        f"{hh:02d}:{mm:02d}",
        format_joined(member["joined"]),
    ])


def save(path):
    members = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            members.append(text_to_member(line))
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f)
        f.write("\n")


def show(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    out = [member_to_text(m) for m in data["members"]]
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
