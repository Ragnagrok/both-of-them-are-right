"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

STATUSES = {"active": 1, "paused": 2, "cancelled": 3}
STATUS_NAMES = {code: name for name, code in STATUSES.items()}
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
EPOCH = datetime(1970, 1, 1)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    since_epoch = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES[status],
        "price": int(price.replace(".", "")),  # cents
        "discount": int(discount.rstrip("%")),  # whole percentage
        "day": DAYS.index(day) + 1,  # Monday is 1, Sunday is 7
        "start": int(hours) * 60 + int(minutes),  # minutes after midnight
        "joined": since_epoch // timedelta(seconds=1),  # Unix time, UTC
    }


def whole(value):
    """Return a JSON number as an int, refusing to drop a fraction."""
    if value != int(value):
        raise ValueError(f"expected a whole number, got {value}")
    return int(value)


def day_name(day):
    # SPEC.md doesn't say whether Sunday is 7 or 0, so both are read as Sunday.
    if not 0 <= day <= 7:
        raise ValueError(f"unknown day: {day}")
    return DAYS[(day - 1) % 7]


def render(member):
    price = whole(member["price"])
    joined = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        f"{price // 100}.{price % 100:02}",
        f"{whole(member['discount'])}%",
        day_name(member["day"]),
        f"{member['start'] // 60:02}:{member['start'] % 60:02}",
        joined.isoformat(timespec="minutes"),
    ])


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
