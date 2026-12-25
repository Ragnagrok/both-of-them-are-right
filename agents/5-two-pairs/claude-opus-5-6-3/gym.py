"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta

STATUSES = ["active", "paused", "cancelled"]  # codes 1, 2, 3
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
        "Saturday", "Sunday"]  # codes 1 to 7
EPOCH = datetime(1970, 1, 1)


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    since = datetime.strptime(joined, "%Y-%m-%dT%H:%M") - EPOCH
    return {
        "name": name,
        "status": STATUSES.index(status) + 1,
        "price": int(price.replace(".", "")),  # cents
        "discount": int(discount.rstrip("%")),  # whole percent
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),  # minutes after midnight
        "joined": since // timedelta(seconds=1),  # Unix seconds, UTC
    }


def render(member):
    price = round(member["price"])
    hours, minutes = divmod(member["start"], 60)
    joined = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        dict(enumerate(STATUSES, 1))[member["status"]],
        f"{price // 100}.{price % 100:02d}",
        f"{round(member['discount'])}%",
        # The spec doesn't settle Sunday's code: we write 7, but also read 0,
        # which another program may use.
        DAYS[(member["day"] - 1) % 7],
        f"{hours:02d}:{minutes:02d}",
        joined.isoformat(timespec="minutes"),
    ])


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.exit("usage: gym.py save|show FILE")
    if argv[1] == "save":
        members = [parse(line) for line in sys.stdin if line.strip()]
        with open(argv[2], "w", encoding="utf-8") as f:
            json.dump({"members": members}, f, indent=2)
            f.write("\n")
    else:
        with open(argv[2], encoding="utf-8") as f:
            members = json.load(f)["members"]
        for member in members:
            print(render(member))


if __name__ == "__main__":
    main(sys.argv)
