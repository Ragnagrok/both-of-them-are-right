"""Save gym members to a JSON file and show them again. See SPEC.md.

SPEC.md leaves these encodings open; this program uses:
  status    0 = active, 1 = paused, 2 = cancelled
  price     in whole currency units: 45.50 -> 45.5
  discount  in percent: 10% -> 10
  day       0 = Monday ... 6 = Sunday
  start     minutes since midnight: 18:30 -> 1110
  joined    Unix time in seconds, UTC
"""
import json
import sys
from datetime import datetime, timedelta

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
EPOCH = datetime(1970, 1, 1)


def parse(line):
    name, status, price, discount, day, start, joined = line.split(" ")
    hours, minutes = start.split(":")
    since_epoch = datetime.fromisoformat(joined) - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.removesuffix("%")),
        "day": DAYS.index(day),
        "start": int(hours) * 60 + int(minutes),
        "joined": since_epoch // timedelta(seconds=1),
    }


def whole(member, key, top):
    """Return member[key] as an int, insisting that it is one in 0..top."""
    value = member[key]
    if value != int(value) or not 0 <= value <= top:
        raise ValueError(f"{key} is {value}, expected an integer 0 to {top}")
    return int(value)


def render(member):
    status = STATUSES[whole(member, "status", len(STATUSES) - 1)]
    discount = whole(member, "discount", 100)
    day = DAYS[whole(member, "day", len(DAYS) - 1)]
    hours, minutes = divmod(whole(member, "start", 24 * 60 - 1), 60)
    joined = EPOCH + timedelta(seconds=member["joined"])
    return (f"{member['name']} {status} {member['price']:.2f} {discount}% "
            f"{day} {hours:02}:{minutes:02} "
            f"{joined.isoformat(timespec='minutes')}")


def save(path):
    members = [parse(line.rstrip("\n")) for line in sys.stdin]
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"members": members}, file, indent=2)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8") as file:
        members = json.load(file)["members"]
    try:
        lines = [render(member) for member in members]
    except (ValueError, OverflowError) as error:
        sys.exit(f"gym.py: {path}: {error}")
    for line in lines:
        print(line)


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: gym.py save|show FILE")
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
