"""Save gym members from text to JSON, and show them as text again (see SPEC.md)."""
import json
import sys
from datetime import datetime, timedelta

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
EPOCH = datetime(1970, 1, 1)  # naive datetimes are all UTC here


def parse(line):
    name, status, price, discount, day, start, joined = line.split(" ")
    hours, minutes = start.split(":")
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount.removesuffix("%")),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": (datetime.fromisoformat(joined) - EPOCH) // timedelta(seconds=1),
    }


def render(m):
    hours, minutes = divmod(m["start"], 60)
    joined = EPOCH + timedelta(seconds=m["joined"])
    return " ".join([
        m["name"],
        STATUSES[m["status"]],
        f"{m['price']:.2f}",
        f"{m['discount']}%",
        DAYS[m["day"] - 1],
        f"{hours:02d}:{minutes:02d}",
        joined.isoformat(timespec="minutes"),
    ])


def save(path):
    text = sys.stdin.buffer.read().decode("utf-8")
    members = [parse(line) for line in text.split("\n") if line]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"members": members}, f, indent=2)
        f.write("\n")


def show(path):
    with open(path, encoding="utf-8") as f:
        members = json.load(f)["members"]
    sys.stdout.buffer.write("".join(render(m) + "\n" for m in members).encode("utf-8"))


def main():
    commands = {"save": save, "show": show}
    if len(sys.argv) != 3 or sys.argv[1] not in commands:
        sys.exit("usage: python3 gym.py save|show FILE")
    commands[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
