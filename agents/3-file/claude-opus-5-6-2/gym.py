"""Save gym members to a JSON file and show them again. See SPEC.md."""
import json
import sys
from datetime import datetime, timedelta, timezone

# SPEC.md does not define the numbering of these two. Both count from 1, in
# the order SPEC.md lists the values (for days, that is ISO 8601).
STATUSES = {1: "active", 2: "paused", 3: "cancelled"}
DAYS = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday",
        5: "Friday", 6: "Saturday", 7: "Sunday"}
STATUS_CODES = {name: code for code, name in STATUSES.items()}
DAY_CODES = {name: code for code, name in DAYS.items()}

EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
JOINED_FORMAT = "%Y-%m-%dT%H:%M"


def parse(line):
    name, status, price, discount, day, start, joined = line.split()
    hours, minutes = start.split(":")
    when = datetime.strptime(joined, JOINED_FORMAT).replace(tzinfo=timezone.utc)
    return {
        "name": name,
        "status": STATUS_CODES[status],
        "price": int(price.replace(".", "")),  # cents
        "discount": int(discount.rstrip("%")),  # percent, 0 to 100
        "day": DAY_CODES[day],
        "start": int(hours) * 60 + int(minutes),  # minutes after midnight
        "joined": (when - EPOCH) // timedelta(seconds=1),  # Unix seconds
    }


def decode(table, member, key):
    code = member[key]
    if code not in table:
        sys.exit(f"gym.py: {member['name']}: unknown {key} code {code!r}")
    return table[code]


def render(member):
    cents = round(member["price"])
    when = EPOCH + timedelta(seconds=member["joined"])
    return " ".join([
        member["name"],
        decode(STATUSES, member, "status"),
        f"{cents // 100}.{cents % 100:02d}",
        f"{round(member['discount'])}%",
        decode(DAYS, member, "day"),
        f"{member['start'] // 60:02d}:{member['start'] % 60:02d}",
        # isoformat, because strftime may not zero-pad years before 1000
        when.replace(tzinfo=None).isoformat(timespec="minutes"),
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
