"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

# SPEC.md's example fixes active = 1 and Tuesday = 2. The rest follow the order
# in which the spec lists them, so cancelled = 3 and Sunday = 7.
STATUSES = {"active": 1, "paused": 2, "cancelled": 3}
DAYS = {"Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4,
        "Friday": 5, "Saturday": 6, "Sunday": 7}

# The spec doesn't state the codes for cancelled and Sunday. Another program
# could reasonably write 0 for either, and 0 has no other meaning, so accept it.
STATUS_NAMES = {code: name for name, code in STATUSES.items()} | {0: "cancelled"}
DAY_NAMES = {code: name for name, code in DAYS.items()} | {0: "Sunday"}

EPOCH = datetime(1970, 1, 1)  # naive, and always UTC


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    since_epoch = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES[status],
        "price": int(price.replace(".", "")),  # cents
        "discount": int(discount.rstrip("%")),  # percent
        "day": DAYS[day],
        "start": int(hours) * 60 + int(minutes),  # minutes after midnight
        "joined": since_epoch // timedelta(seconds=1),  # Unix seconds
    }


def render(member):
    # price and discount are "number" in the spec, so they may arrive as 4550.0
    cents = round(member["price"])
    joined = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        STATUS_NAMES[member["status"]],
        f"{cents // 100}.{cents % 100:02d}",
        f"{round(member['discount'])}%",
        DAY_NAMES[member["day"]],
        f"{member['start'] // 60:02d}:{member['start'] % 60:02d}",
        joined.isoformat(timespec="minutes"),
    ])


def main(args):
    if len(args) != 2 or args[0] not in ("save", "show"):
        sys.exit("usage: gym.py save FILE | gym.py show FILE")
    command, path = args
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
    main(sys.argv[1:])
