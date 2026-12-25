"""Save gym members to a JSON file, and show them again. See SPEC.md.

FILE is a JSON array with one object per member, in input order. Every value is
a string, exactly as it is written in the text:

    {"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
     "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}

SPEC.md does not fix the layout, so `show` also reads other likely ones, and
stops with an error where it cannot tell what a value means.
"""

import json
import sys
from datetime import datetime, timedelta, timezone
from decimal import Decimal

FIELDS = ["name", "status", "price", "discount", "day", "time", "joined"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]

# Other names a field may have in a file that another program wrote.
ALIASES = {
    "name": ["member", "member_name"],
    "status": ["state"],
    "price": ["monthly_price", "price_monthly", "monthly", "price_cents",
              "monthly_price_cents"],
    "discount": ["discount_percent", "discount_pct", "discount_percentage"],
    "day": ["class_day", "weekday", "day_of_week", "class_weekday"],
    "time": ["class_time", "start_time", "start", "class_start", "starts"],
    "joined": ["joined_at", "join_date", "joined_utc", "joined_on", "join"],
}


def is_number(value):
    return isinstance(value, (int, Decimal)) and not isinstance(value, bool)


def read_price(value, key):
    amount = Decimal(value)
    if key.endswith("cents"):
        amount /= 100
    return f"{amount:.2f}"


def read_discount(value, key):
    if isinstance(value, str):
        value = Decimal(value.strip().removesuffix("%"))
    elif isinstance(value, Decimal) and value <= 1 and key == "discount":
        value *= 100  # a JSON number such as 0.1 is a fraction
    if value != int(value) or not 0 <= value <= 100:
        raise ValueError("not a whole percentage")
    return f"{int(value)}%"


def read_day(value, key):
    if isinstance(value, str) and len(value) >= 3:
        for day in DAYS:
            if day.lower().startswith(value.lower()):
                return day
    # A number could count from Monday or Sunday, and from 0 or 1.
    raise ValueError("not the name of a day")


def read_time(value, key):
    if is_number(value):  # minutes after midnight
        if value != int(value) or not 0 <= value < 24 * 60:
            raise ValueError("not a time of day")
        return "{:02}:{:02}".format(*divmod(int(value), 60))
    return datetime.strptime(value[:5], "%H:%M").strftime("%H:%M")


def read_joined(value, key):
    if is_number(value):  # Unix time, in seconds or milliseconds
        seconds = int(value) // 1000 if abs(value) >= 10**11 else int(value)
        moment = datetime(1970, 1, 1) + timedelta(seconds=seconds)
    else:
        moment = datetime.fromisoformat(value)
        if moment.tzinfo is not None:
            moment = moment.astimezone(timezone.utc).replace(tzinfo=None)
    return moment.isoformat(timespec="minutes")


def read_word(value, key):
    if not isinstance(value, str):
        raise ValueError("not a string")
    return value.lower()


READERS = {"name": read_word, "status": read_word, "price": read_price,
           "discount": read_discount, "day": read_day, "time": read_time,
           "joined": read_joined}


def member_line(member):
    if isinstance(member, str):
        member = member.split()
    if isinstance(member, list):
        if len(member) != len(FIELDS):
            raise ValueError(f"expected {len(FIELDS)} fields: {member!r}")
        member = dict(zip(FIELDS, member))
    if not isinstance(member, dict):
        raise ValueError(f"not a member: {member!r}")
    texts = []
    for field in FIELDS:
        key = next((k for k in [field] + ALIASES[field] if k in member), None)
        if key is None:
            raise ValueError(f"no {field!r} in member with keys {list(member)}")
        try:
            texts.append(READERS[field](member[key], key))
        except (ValueError, TypeError, ArithmeticError) as error:
            raise ValueError(
                f"cannot read {key} {member[key]!r}: {error}") from error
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
    if isinstance(data, dict):  # such as {"version": 1, "members": [...]}
        lists = [value for value in data.values() if isinstance(value, list)]
        if "members" in data:
            data = data["members"]
        elif len(lists) == 1:
            data = lists[0]
    if not isinstance(data, list):
        raise ValueError("no list of members in the file")
    lines = [member_line(member) for member in data]
    sys.stdout.write("".join(line + "\n" for line in lines))


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "show"):
        sys.exit("usage: gym.py save FILE | gym.py show FILE")
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    command = save if sys.argv[1] == "save" else show
    try:
        command(sys.argv[2])
    except (OSError, ValueError) as error:
        sys.exit(f"gym.py: {error}")


if __name__ == "__main__":
    main()
