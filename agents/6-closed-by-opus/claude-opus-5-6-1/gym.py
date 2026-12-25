"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

STATUSES = ["active", "paused", "cancelled"]  # codes start at 1
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]  # codes start at 1
EPOCH = datetime(1970, 1, 1)  # naive datetimes are UTC throughout


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    whole, cents = price.split(".")
    hours, minutes = start.split(":")
    since_epoch = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": int(whole) * 100 + int(cents),
        "discount": int(discount.removesuffix("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": since_epoch // timedelta(seconds=1),
    }


def render(member):
    price, start = member["price"], member["start"]
    joined = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        STATUSES[member["status"] - 1],
        f"{price // 100}.{price % 100:02}",
        f"{member['discount']}%",
        DAYS[member["day"] - 1],
        f"{start // 60:02}:{start % 60:02}",
        joined.isoformat(timespec="minutes"),
    ])


def save(path):
    members = [parse(line) for line in sys.stdin if line.strip()]
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"members": members}, file, indent=2)
        file.write("\n")


def show(path):
    with open(path, encoding="utf-8") as file:
        members = json.load(file)["members"]
    for member in members:
        print(render(member))


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: python3 gym.py save|show FILE")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
