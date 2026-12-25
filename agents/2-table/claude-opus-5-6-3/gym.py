"""Gym members: `gym.py save FILE` and `gym.py show FILE`. See SPEC.md.

SPEC.md names the types in the file but not every encoding. This program uses:

  status    0 = active, 1 = paused, 2 = cancelled
  discount  a fraction from 0 to 1 (10% is 0.1)
  day       0 = Monday ... 6 = Sunday
  start     minutes since midnight (18:30 is 1110)
  joined    Unix timestamp in seconds, UTC

A program that exchanges files with this one must use the same encodings.
`show` refuses values that cannot be in them, but it cannot detect every
mismatch: day 1, for example, is valid whether days count from 0 or from 1.
"""

import json
import sys
from datetime import datetime, timedelta, timezone

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    moment = datetime.strptime(joined, "%Y-%m-%dT%H:%M").replace(
        tzinfo=timezone.utc)
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.rstrip("%")) / 100,
        "day": DAYS.index(day),
        "start": int(hours) * 60 + int(minutes),
        "joined": (moment - EPOCH) // timedelta(seconds=1),
    }


def integer(member, key, limit):
    value = member[key]
    if type(value) is not int or not 0 <= value < limit:
        raise ValueError(f"{key} is {value!r}, expected an integer "
                         f"from 0 to {limit - 1}")
    return value


def render(member):
    status = STATUSES[integer(member, "status", len(STATUSES))]
    day = DAYS[integer(member, "day", len(DAYS))]
    hours, minutes = divmod(integer(member, "start", 24 * 60), 60)

    discount = member["discount"]
    percent = round(discount * 100)
    if not 0 <= discount <= 1 or abs(discount * 100 - percent) > 1e-6:
        raise ValueError(f"discount is {discount!r}, expected a fraction "
                         "from 0 to 1 in steps of 0.01")

    joined = member["joined"]
    try:
        moment = EPOCH + timedelta(seconds=joined)
    except OverflowError:
        moment = None
    if moment is None or joined % 60:
        raise ValueError(f"joined is {joined!r}, expected a Unix timestamp "
                         "in seconds, on a whole minute")

    return (f"{member['name']} {status} {member['price']:.2f} {percent}% "
            f"{day} {hours:02}:{minutes:02} "
            f"{moment.replace(tzinfo=None).isoformat(timespec='minutes')}")


def save(path):
    members = [parse(line) for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"members": members}, file, indent=2)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8") as file:
        members = json.load(file)["members"]
    lines = []
    for number, member in enumerate(members, 1):
        try:
            lines.append(render(member) + "\n")
        except ValueError as error:
            sys.exit(f"gym.py: {path}: member {number}: {error}")
    sys.stdout.write("".join(lines))


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "show"):
        sys.exit("usage: python3 gym.py save FILE | show FILE")
    {"save": save, "show": show}[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
