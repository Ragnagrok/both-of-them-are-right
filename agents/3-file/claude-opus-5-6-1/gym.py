"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

# SPEC.md does not spell out these two numberings. Both count from 1 here, in
# the order SPEC.md lists the values (for days, that is ISO 8601: Monday = 1).
STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

EPOCH = datetime(1970, 1, 1)  # naive datetimes, all in UTC


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    units, cents = price.split(".")
    hours, minutes = start.split(":")
    since_epoch = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": int(units) * 100 + int(cents),  # cents
        "discount": int(discount.removesuffix("%")),  # percent
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),  # minutes since midnight
        "joined": since_epoch // timedelta(seconds=1),  # Unix seconds
    }


def whole(member, key):
    """Return a numeric field as an int, accepting 2900.0 for 2900."""
    value = member[key]
    if value != int(value):
        raise ValueError(f"{key} is not a whole number: {value}")
    return int(value)


def decode(member, key, names):
    code = whole(member, key)
    if not 1 <= code <= len(names):
        raise ValueError(f"{key} code {code} is not in 1..{len(names)}")
    return names[code - 1]


def render(member):
    price = whole(member, "price")
    start = whole(member, "start")
    joined = EPOCH + timedelta(seconds=whole(member, "joined"))
    return " ".join([
        member["name"],
        decode(member, "status", STATUSES),
        f"{price // 100}.{price % 100:02}",
        f"{whole(member, 'discount')}%",
        decode(member, "day", DAYS),
        f"{start // 60:02}:{start % 60:02}",
        joined.isoformat(timespec="minutes"),
    ])


def save(path):
    members = [parse(line) for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"members": members}, f, indent=2)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        members = json.load(f)["members"]
    try:
        lines = [render(member) for member in members]
    except ValueError as error:
        sys.exit(f"gym.py: {path}: {error}")
    for line in lines:
        print(line)


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: python3 gym.py save|show FILE")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
