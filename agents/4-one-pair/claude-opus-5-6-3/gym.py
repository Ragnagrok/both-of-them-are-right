"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

# Codes count from 1, in the order SPEC.md lists the values.
STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
EPOCH = datetime(1970, 1, 1)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    since = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": int(price.replace(".", "")),  # cents
        "discount": int(discount.rstrip("%")),  # percent
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),  # minutes after midnight
        "joined": since // timedelta(seconds=1),  # Unix seconds, UTC
    }


def decode(values, code, what):
    if not 1 <= code <= len(values):
        raise ValueError(f"unknown {what} code: {code}")
    return values[code - 1]


def render(member):
    status = decode(STATUSES, member["status"], "status")
    # Sunday is written as 7; 0, its other common number, is also accepted.
    day = decode(DAYS, member["day"] or 7, "day")
    # price and discount are "number" in the spec, so 4550.0 is possible.
    units, cents = divmod(round(member["price"]), 100)
    discount = round(member["discount"])
    hours, minutes = divmod(member["start"], 60)
    joined = EPOCH + timedelta(seconds=member["joined"])
    return (f"{member['name']} {status} {units}.{cents:02} {discount}% {day} "
            f"{hours:02}:{minutes:02} {joined.isoformat(timespec='minutes')}")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "show"):
        sys.exit("usage: python3 gym.py save|show FILE")
    command, path = sys.argv[1:]
    if command == "save":
        members = [parse(line) for line in sys.stdin if line.strip()]
        with open(path, "w", encoding="utf-8") as file:
            json.dump({"members": members}, file, indent=2)
            file.write("\n")
    else:
        with open(path, encoding="utf-8") as file:
            members = json.load(file)["members"]
        for member in members:
            print(render(member))


if __name__ == "__main__":
    main()
