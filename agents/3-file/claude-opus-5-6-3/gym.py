"""Save gym members to a JSON file and show them again. See SPEC.md.

Codes in the file:
  status    1 active, 2 paused, 3 cancelled   (assumed: SPEC.md has no table)
  day       1 Monday ... 7 Sunday, as in ISO 8601   (assumed, likewise)
  price     cents
  discount  whole percent
  start     minutes after midnight
  joined    Unix time in seconds, UTC
"""
import json
import sys
from datetime import datetime, timedelta

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
EPOCH = datetime(1970, 1, 1)


def whole(value, key, low=None, high=None):
    """Return value as an int, refusing anything that would be misprinted."""
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or value != value // 1
            or (low is not None and value < low)
            or (high is not None and value > high)):
        raise ValueError(f"unexpected {key}: {value!r}")
    return int(value)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    units, cents = price.split(".")
    hours, minutes = start.split(":")
    when = datetime.strptime(joined, "%Y-%m-%dT%H:%M")
    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": int(units) * 100 + int(cents),
        "discount": int(discount.removesuffix("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": (when - EPOCH) // timedelta(seconds=1),
    }


def render(member):
    status = STATUSES[whole(member["status"], "status", 1, 3) - 1]
    price = whole(member["price"], "price", 0)
    discount = whole(member["discount"], "discount", 0, 100)
    day = DAYS[whole(member["day"], "day", 1, 7) - 1]
    start = whole(member["start"], "start", 0, 1439)
    joined = EPOCH + timedelta(seconds=whole(member["joined"], "joined"))
    return (f"{member['name']} {status} {price // 100}.{price % 100:02} "
            f"{discount}% {day} {start // 60:02}:{start % 60:02} "
            f"{joined.isoformat(timespec='minutes')}")


def main(args):
    if len(args) != 2 or args[0] not in ("save", "show"):
        sys.exit("usage: python3 gym.py save|show FILE")
    command, path = args
    if command == "save":
        members = [parse(line) for line in sys.stdin if line.strip()]
        with open(path, "w", encoding="utf-8") as file:
            json.dump({"members": members}, file, indent=2)
            file.write("\n")
    else:
        with open(path, encoding="utf-8") as file:
            members = json.load(file)["members"]
        try:
            lines = [render(member) for member in members]
        except ValueError as error:
            sys.exit(f"gym.py: {path}: {error}")
        for line in lines:
            print(line)


if __name__ == "__main__":
    main(sys.argv[1:])
