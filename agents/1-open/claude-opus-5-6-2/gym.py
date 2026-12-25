#!/usr/bin/env python3
"""Save gym members to a JSON file and show them again (see SPEC.md).

The file is a JSON array with one object per member, in input order. Every
value is a string, exactly as it is in the text:

    [{"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
      "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}]

SPEC.md does not fix that layout, so `show` also accepts other reasonable
ones: other key names, numbers for price and discount, and so on. A value that
could mean two things (is 4550 a price or cents?) is an error, not a guess.
"""
import json
import re
import sys
from datetime import datetime, timezone
from decimal import Decimal

FIELDS = ("name", "status", "price", "discount", "day", "time", "joined")
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday")

# Other key names to accept, compared in lowercase with only letters kept.
ALIASES = {
    "name": ("name", "membername"),
    "status": ("status", "state", "membershipstatus"),
    "price": ("price", "monthlyprice", "pricemonthly", "monthlyfee"),
    "cents": ("pricecents", "monthlypricecents", "priceincents", "cents"),
    "discount": ("discount", "discountpercent", "discountpct",
                 "discountpercentage"),
    "day": ("day", "classday", "weekday", "dayofweek", "weeklyclassday",
            "classweekday"),
    "time": ("time", "classtime", "starttime", "classstart", "start",
             "classstarttime", "weeklyclasstime"),
    "joined": ("joined", "joinedat", "joinedutc", "joinedatutc", "joindate",
               "joineddate", "joindatetime", "joineddatetime", "datejoined"),
}
CANONICAL = {alias: key for key, names in ALIASES.items() for alias in names}

PATTERNS = {
    "name": r"[^\W\d_]+",
    "status": r"active|paused|cancelled",
    "price": r"\d+\.\d\d",
    "discount": r"(\d|[1-9]\d|100)%",
    "day": "|".join(DAYS),
    "time": r"([01]\d|2[0-3]):[0-5]\d",
    "joined": r"\d{4}-\d\d-\d\dT([01]\d|2[0-3]):[0-5]\d",
}


def is_number(value):
    return isinstance(value, (int, Decimal)) and not isinstance(value, bool)


def price_text(value):
    if isinstance(value, Decimal):  # a JSON number with a decimal point
        return format(value, ".2f")
    return value  # a bare integer may be cents, so it fails the check


def discount_text(value):
    if isinstance(value, str) and re.fullmatch(r"\d+", value):
        return value + "%"
    if isinstance(value, Decimal):
        if 0 < value < 1:
            value *= 100  # a fraction, such as 0.1
        elif value == 1:
            return value  # 1.0 is either 1% or 100%
        value = round(value)
    return f"{value}%" if is_number(value) else value


def day_text(value):
    if isinstance(value, str):
        for day in DAYS:
            if value.lower() in (day.lower(), day[:3].lower()):
                return day
    return value  # numbers fail the check: weeks start at 0, 1 or Sunday


def time_text(value):
    if isinstance(value, str):
        return re.sub(r"^(\d\d:\d\d):00$", r"\1", value)
    return value


def joined_text(value):
    try:
        if is_number(value):  # Unix time in seconds
            moment = datetime.fromtimestamp(int(value), timezone.utc)
        else:
            moment = datetime.fromisoformat(value)
            if moment.tzinfo:
                moment = moment.astimezone(timezone.utc)
    except (TypeError, ValueError, OverflowError, OSError):
        return value
    return moment.replace(tzinfo=None).isoformat(timespec="minutes")


CONVERT = {"price": price_text, "discount": discount_text, "day": day_text,
           "time": time_text, "joined": joined_text}


def named_fields(record):
    """Map an object's keys to our field names, looking in nested objects."""
    found = {}
    for key, value in record.items():
        if isinstance(value, dict):  # such as a "class" with a day and a time
            found.update(named_fields(value))
            continue
        plain = "".join(c for c in key.lower() if c.isalpha())
        if plain in CANONICAL:
            found[CANONICAL[plain]] = value
    if is_number(found.get("cents")):
        found["price"] = Decimal(found["cents"]) / 100
    return found


def member_line(record, number):
    if isinstance(record, str):
        record = record.split()
    if isinstance(record, list) and len(record) == len(FIELDS):
        record = dict(zip(FIELDS, record))
    if not isinstance(record, dict):
        raise ValueError(f"member {number}: not a member: {record!r}")
    found = named_fields(record)
    texts = []
    for field in FIELDS:
        if field not in found:
            raise ValueError(f"member {number}: no {field}")
        text = CONVERT.get(field, lambda value: value)(found[field])
        if not (isinstance(text, str) and re.fullmatch(PATTERNS[field], text)):
            raise ValueError(
                f"member {number}: cannot tell the {field} from {text!s}")
        texts.append(text)
    return " ".join(texts)


def save(path):
    members = [dict(zip(FIELDS, line.split(), strict=True))
               for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as file:
        json.dump(members, file, indent=2)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8-sig") as file:
        data = json.load(file, parse_float=Decimal)
    if isinstance(data, dict):  # such as an object with a "members" list
        lists = [value for value in data.values() if isinstance(value, list)]
        if len(lists) != 1:
            raise ValueError("cannot find the list of members")
        data = lists[0]
    if not isinstance(data, list):
        raise ValueError("cannot find the list of members")
    lines = [member_line(record, i) for i, record in enumerate(data, 1)]
    sys.stdout.write("".join(line + "\n" for line in lines))


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: gym.py save FILE | gym.py show FILE")
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        commands[sys.argv[1]](sys.argv[2])
    except (OSError, ValueError) as error:
        sys.exit(f"gym.py: {error}")


if __name__ == "__main__":
    main()
