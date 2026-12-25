"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

STATUSES = {"active": 1, "paused": 2, "cancelled": 3}
DAYS = {"Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4,
        "Friday": 5, "Saturday": 6, "Sunday": 7}

# SPEC.md gives no code for "cancelled" or "Sunday". We write 3 and 7, but
# also read 0, the other likely choice, as it can't mean anything else.
STATUS_NAMES = {code: name for name, code in STATUSES.items()} | {0: "cancelled"}
DAY_NAMES = {code: name for name, code in DAYS.items()} | {0: "Sunday"}

EPOCH = datetime(1970, 1, 1)
MINUTE = timedelta(minutes=1)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    return {
        "name": name,
        "status": STATUSES[status],
        "price": int(price.replace(".", "")),  # cents
        "discount": int(discount.rstrip("%")),  # percent
        "day": DAYS[day],
        "start": int(hours) * 60 + int(minutes),  # minutes since midnight
        # seconds since 1970, UTC
        "joined": (datetime.fromisoformat(joined) - EPOCH) // MINUTE * 60,
    }


def render(member):
    cents = round(member["price"])
    discount = round(member["discount"])
    start = member["start"]
    joined = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        f"{cents // 100}.{cents % 100:02}",
        f"{discount}%",
        DAY_NAMES[member["day"]],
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
        sys.exit("usage: gym.py save|show FILE")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
