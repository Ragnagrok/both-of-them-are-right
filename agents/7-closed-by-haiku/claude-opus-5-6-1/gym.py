"""Save gym members from text to JSON, and show them again. See SPEC.md."""

import json
import sys
from datetime import datetime, timedelta
from decimal import Decimal

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
EPOCH = datetime(1970, 1, 1)


def parse_member(line):
    name, status, price, discount, day, start, joined = line.split(" ")
    hours, minutes = start.split(":")
    since_epoch = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.removesuffix("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": since_epoch // timedelta(seconds=1),
    }


def format_member(member):
    hours, minutes = divmod(member["start"], 60)
    joined = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        STATUSES[member["status"]],
        # The price may also be stored as a JSON integer, such as 9.
        f"{Decimal(member['price']):.2f}",
        f"{member['discount']}%",
        DAYS[member["day"] - 1],
        f"{hours:02d}:{minutes:02d}",
        joined.isoformat(timespec="minutes"),
    ])


def save(path):
    text = sys.stdin.buffer.read().decode("utf-8")
    members = [parse_member(line) for line in text.splitlines()]
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        json.dump({"members": members}, file, indent=2)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8") as file:
        members = json.load(file, parse_float=Decimal)["members"]
    text = "".join(format_member(member) + "\n" for member in members)
    sys.stdout.buffer.write(text.encode("utf-8"))


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: python3 gym.py save|show FILE")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
