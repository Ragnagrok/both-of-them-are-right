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
    hours, minutes = start.split(":")
    since_epoch = datetime.fromisoformat(joined) - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": int(price.replace(".", "")),
        "discount": int(discount.rstrip("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": since_epoch // timedelta(seconds=1),
    }


def render(member):
    price = member["price"]
    start = member["start"]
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


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "show"):
        sys.exit("usage: gym.py save|show FILE")
    command, path = sys.argv[1:]
    if command == "save":
        members = [parse(line) for line in sys.stdin if line.strip()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"members": members}, f, indent=2)
            f.write("\n")
    else:
        with open(path, encoding="utf-8") as f:
            members = json.load(f)["members"]
        for member in members:
            print(render(member))


if __name__ == "__main__":
    main()
