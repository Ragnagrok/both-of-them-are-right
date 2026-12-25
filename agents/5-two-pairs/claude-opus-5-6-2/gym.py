"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

STATUSES = {"active": 1, "paused": 2, "cancelled": 3}
DAYS = {"Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4,
        "Friday": 5, "Saturday": 6, "Sunday": 7}
STATUS_NAMES = {code: name for name, code in STATUSES.items()}
DAY_NAMES = {code: name for name, code in DAYS.items()}
# SPEC.md does not say whether Sunday is 7 or 0; we write 7 and read both.
DAY_NAMES[0] = "Sunday"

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
        "start": int(hours) * 60 + int(minutes),  # minutes after midnight
        # Unix time in seconds, UTC
        "joined": (datetime.fromisoformat(joined) - EPOCH) // MINUTE * 60,
    }


def render(m):
    cents = round(m["price"])
    joined = EPOCH + timedelta(seconds=m["joined"])
    return " ".join([
        m["name"],
        STATUS_NAMES[m["status"]],
        f"{cents // 100}.{cents % 100:02d}",
        f"{round(m['discount'])}%",
        DAY_NAMES[m["day"]],
        f"{m['start'] // 60:02d}:{m['start'] % 60:02d}",
        joined.isoformat(timespec="minutes"),
    ])


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.exit("usage: gym.py save FILE | gym.py show FILE")
    path = argv[2]
    if argv[1] == "save":
        members = [parse(line) for line in sys.stdin if line.strip()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"members": members}, f, indent=2)
            f.write("\n")
    else:
        with open(path, encoding="utf-8") as f:
            for member in json.load(f)["members"]:
                print(render(member))


if __name__ == "__main__":
    main(sys.argv)
