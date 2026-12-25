"""Save and show gym members. See SPEC.md.

SPEC.md does not fix the JSON layout. `save` writes an array of objects with
the keys in FIELDS, every value being the string exactly as in the text:

    [{"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
      "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}]

`show` also accepts some other plausible layouts, and stops with an error,
rather than guess, when a value could mean more than one thing.
"""
import json
import re
import sys
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation

FIELDS = ("name", "status", "price", "discount", "day", "time", "joined")

# Other key names accepted by `show`, compared in lowercase without "_" or "-".
ALIASES = {
    "name": ("name", "member", "membername"),
    "status": ("status", "state"),
    "price": ("price", "monthlyprice", "pricemonthly"),
    "discount": ("discount", "discountpercent", "discountpercentage", "discountpct"),
    "day": ("day", "classday", "weekday", "dayofweek", "weeklyclassday"),
    "time": ("time", "classtime", "starttime", "start", "classstart", "classstarttime"),
    "joined": ("joined", "joinedat", "joindate", "joinedutc", "joinedatutc", "joineddate"),
}
CENTS = ("pricecents", "monthlypricecents", "priceincents")
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


def name(value):
    if not re.fullmatch(r"[^\W\d_]+", value):
        raise ValueError
    return value


def status(value):
    if value.lower() not in ("active", "paused", "cancelled"):
        raise ValueError
    return value.lower()


def price(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, Decimal)):
        raise ValueError
    text = str(value)
    if not re.fullmatch(r"\d+(\.\d+)?", text):
        raise ValueError
    whole, _, fraction = text.partition(".")
    if fraction[2:].strip("0"):
        raise ValueError
    return f"{whole}.{fraction[:2]:0<2}"


def cents(value):
    if type(value) is not int or value < 0:
        raise ValueError
    return f"{value // 100}.{value % 100:02d}"


def discount(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, Decimal)):
        raise ValueError
    # A JSON 0.1 could be a fraction (10%), and so could 1.0: do not guess.
    if isinstance(value, Decimal) and 0 < value <= 1:
        raise ValueError
    number = Decimal(value.removesuffix("%") if isinstance(value, str) else value)
    if not 0 <= number <= 100 or number != int(number):
        raise ValueError
    return f"{int(number)}%"


def day(value):
    # Numbers are refused: 1 may be Monday or Tuesday.
    if value.capitalize() not in DAYS:
        raise ValueError
    return value.capitalize()


def time(value):
    if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d(:00)?", value):
        raise ValueError
    return value[:5]


def joined(value):
    moment = datetime.fromisoformat(value)
    if moment.tzinfo:
        moment = moment.astimezone(timezone.utc)
    if moment.second or moment.microsecond:
        raise ValueError
    return moment.replace(tzinfo=None).isoformat(timespec="minutes")


READERS = dict(zip(FIELDS, (name, status, price, discount, day, time, joined)))


def convert(field, reader, value):
    try:
        return reader(value)
    except (ValueError, TypeError, AttributeError, InvalidOperation, OverflowError):
        raise ValueError(f"cannot interpret {field} {value!r}") from None


def member_line(member):
    if isinstance(member, str):
        member = member.split()
    if isinstance(member, list):
        if len(member) != len(FIELDS):
            raise ValueError(f"expected {len(FIELDS)} values, got {len(member)}")
        return " ".join(convert(f, READERS[f], v) for f, v in zip(FIELDS, member))
    if not isinstance(member, dict):
        raise ValueError("a member must be an object")
    keys = {re.sub(r"[_-]", "", key).lower(): value for key, value in member.items()}
    values = []
    for field in FIELDS:
        options = [(key, READERS[field]) for key in ALIASES[field]]
        if field == "price":
            options += [(key, cents) for key in CENTS]
        for key, reader in options:
            if key in keys:
                values.append(convert(field, reader, keys[key]))
                break
        else:
            raise ValueError(f"no {field} among the keys {list(member)}")
    return " ".join(values)


def save(path):
    text = sys.stdin.buffer.read().decode("utf-8")
    members = [dict(zip(FIELDS, line.split(), strict=True))
               for line in text.splitlines() if line.strip()]
    with open(path, "w", encoding="utf-8") as file:
        json.dump(members, file, indent=2, ensure_ascii=False)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8-sig") as file:
        data = json.load(file, parse_float=Decimal)
    if isinstance(data, dict) and isinstance(data.get("members"), list):
        data = data["members"]
    if not isinstance(data, list):
        raise ValueError("expected a JSON array of members")
    lines = []
    for number, member in enumerate(data, 1):
        try:
            lines.append(member_line(member) + "\n")
        except ValueError as error:
            raise ValueError(f"member {number}: {error}") from None
    sys.stdout.buffer.write("".join(lines).encode("utf-8"))


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "show"):
        sys.exit("usage: gym.py save FILE | gym.py show FILE")
    try:
        {"save": save, "show": show}[sys.argv[1]](sys.argv[2])
    except (OSError, ValueError) as error:
        sys.exit(f"gym.py: {error}")


if __name__ == "__main__":
    main()
