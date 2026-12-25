"""Save gym members to a JSON file and show them again (see SPEC.md).

SPEC.md does not fix the JSON layout. `save` writes a list of objects whose
values are the strings from the text, unchanged:

    [{"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
      "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}]

`show` also reads other plausible layouts, because another program writes files
from the same spec. Where a value has two possible meanings it stops with an
error instead of guessing.
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from decimal import Decimal

FIELDS = ["name", "status", "price", "discount", "day", "time", "joined"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
# Words that identify a field in a key, tried in this order, so that
# "joined_time" is the joining time and not the class time.
KEY_WORDS = [
    ("joined", ("join", "since", "created", "registered", "signup")),
    ("discount", ("discount",)),
    ("price", ("price", "fee", "cost", "amount")),
    ("status", ("status", "state")),
    ("day", ("day",)),
    ("time", ("time", "start", "hour")),
    ("name", ("name",)),
]


def is_number(value):
    return isinstance(value, (int, Decimal)) and not isinstance(value, bool)


def flatten(obj, prefix=""):
    for key, value in obj.items():
        path = prefix + key.lower()
        if isinstance(value, dict):
            yield from flatten(value, path + ".")
        else:
            yield path, value


def field_for(key):
    # The last part of a nested key says most: "class.day", "class.time".
    for text in (key.rsplit(".", 1)[-1], key):
        for field, words in KEY_WORDS:
            if any(word in text for word in words):
                return field
    return None  # extra information such as an id or a currency


def fields_of(item):
    """Return {field: (key, raw value)} for one member in any layout."""
    if isinstance(item, str):
        item = item.split()
    if isinstance(item, list):
        if len(item) != len(FIELDS):
            raise ValueError(f"expected {len(FIELDS)} values: {item!r}")
        return {field: (field, value) for field, value in zip(FIELDS, item)}
    if not isinstance(item, dict):
        raise ValueError(f"not a member: {item!r}")
    found = {}
    for key, value in flatten(item):
        field = field_for(key)
        if field is None:
            continue
        # An exact key wins over one that only contains the word.
        if field in found and key != field:
            if found[field][0] == field:
                continue
            raise ValueError(f"both {found[field][0]!r} and {key!r} "
                             f"look like the {field}")
        found[field] = (key, value)
    missing = [f for f in FIELDS if f not in found]
    if missing:
        raise ValueError(f"no {', '.join(missing)} in member: {item!r}")
    return found


def members_in(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        if isinstance(data.get("members"), list):
            return data["members"]
        lists = [v for v in data.values() if isinstance(v, list)]
        if len(lists) == 1:
            return lists[0]
    raise ValueError("cannot find the list of members")


def show_price(key, value, _column):
    amount = Decimal(value) if isinstance(value, str) else value
    if not is_number(amount):
        raise ValueError(f"bad price: {value!r}")
    if any(word in key for word in ("cent", "pence", "minor")):
        amount = Decimal(amount) / 100
    return f"{Decimal(amount):.2f}"


def show_discount(key, value, column):
    if isinstance(value, str) and value.endswith("%"):
        return f"{int(value[:-1])}%"
    numbers = [Decimal(v) for v in column
               if is_number(v) or isinstance(v, str) and "%" not in v]
    if isinstance(value, str):
        value = Decimal(value) if "." in value else int(value)
    if not is_number(value):
        raise ValueError(f"bad discount: {value!r}")
    # Whole percentages are written as integers, so decimals that never go
    # over 1 are fractions: 0.1 is 10%, 1.0 is 100%.
    if ("fraction" in key or any(n % 1 for n in numbers)
            or isinstance(value, Decimal) and max(numbers) <= 1):
        value = Decimal(value) * 100
    return f"{round(value)}%"


def show_day(key, value, column):
    if isinstance(value, str) and not value.isdigit():
        for day in DAYS:
            if len(value) >= 3 and day.lower().startswith(value.lower()):
                return day
        raise ValueError(f"bad day: {value!r}")
    if "iso" in key or 7 in [int(v) for v in column]:
        return DAYS[int(value) - 1]
    raise ValueError("days are saved as numbers, and the file does not say "
                     "which number is Monday")


def show_time(key, value, _column):
    if isinstance(value, str) and ":" in value:
        hour, minute = value.split(":")[:2]
        return f"{int(hour):02}:{int(minute):02}"
    if is_number(value) and "minute" in key:
        return f"{int(value) // 60:02}:{int(value) % 60:02}"
    raise ValueError(f"bad class time: {value!r}")


def show_joined(key, value, _column):
    if is_number(value):
        seconds = int(value)
        if key.endswith(("ms", "millis", "milliseconds")):
            seconds //= 1000
        moment = datetime(1970, 1, 1) + timedelta(seconds=seconds)
    elif isinstance(value, str):
        moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if moment.tzinfo:
            moment = moment.astimezone(timezone.utc).replace(tzinfo=None)
    else:
        raise ValueError(f"bad joining time: {value!r}")
    return moment.isoformat(timespec="minutes")


def show_name(_key, value, _column):
    return str(value)


def show_status(_key, value, _column):
    status = str(value).lower()
    if status == "canceled":
        status = "cancelled"
    if status not in ("active", "paused", "cancelled"):
        raise ValueError(f"bad status: {value!r}")
    return status


SHOW = {"name": show_name, "status": show_status, "price": show_price,
        "discount": show_discount, "day": show_day, "time": show_time,
        "joined": show_joined}


def save(path):
    members = [dict(zip(FIELDS, line.split())) for line in sys.stdin
               if line.strip()]
    with open(path, "w", encoding="utf-8") as file:
        json.dump(members, file, indent=2, ensure_ascii=False)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8-sig") as file:
        data = json.load(file, parse_float=Decimal)
    members = [fields_of(item) for item in members_in(data)]
    columns = {f: [m[f][1] for m in members] for f in FIELDS}
    lines = [" ".join(SHOW[f](*m[f], columns[f]) for f in FIELDS)
             for m in members]
    sys.stdout.write("".join(line + "\n" for line in lines))


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "show"):
        sys.exit("usage: gym.py save FILE | gym.py show FILE")
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        (save if sys.argv[1] == "save" else show)(sys.argv[2])
    except (OSError, ValueError, ArithmeticError) as error:
        sys.exit(f"gym.py: {error}")


if __name__ == "__main__":
    main()
