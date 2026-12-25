#!/usr/bin/env python3
"""Gym members: convert between the line text format and a JSON file.

    python3 gym.py save FILE   reads members from standard input, writes FILE
    python3 gym.py show FILE   reads FILE, prints the members to standard output

See SPEC.md for the text and file formats.
"""

import calendar
import json
import os
import sys
import tempfile
import time

STATUSES = ["active", "paused", "cancelled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
JOINED_FORMAT = "%Y-%m-%dT%H:%M"


def parse_line(line):
    """Turn one text line into a member object."""
    name, status, price, discount, day, start, joined = line.split(" ")
    hours, minutes = start.split(":")
    joined_struct = time.strptime(joined, JOINED_FORMAT)
    return {
        "name": name,
        "status": STATUSES.index(status),
        "price": float(price),
        "discount": int(discount[:-1]),
        "day": DAYS.index(day) + 1,
        "start": int(hours) * 60 + int(minutes),
        "joined": calendar.timegm(joined_struct),
    }


def format_member(member):
    """Turn one member object back into a text line (without the line feed)."""
    start = member["start"]
    joined = time.strftime(JOINED_FORMAT, time.gmtime(member["joined"]))
    return " ".join([
        member["name"],
        STATUSES[member["status"]],
        "%.2f" % member["price"],
        "%d%%" % member["discount"],
        DAYS[member["day"] - 1],
        "%02d:%02d" % (start // 60, start % 60),
        joined,
    ])


def save(path):
    data = sys.stdin.buffer.read().decode("utf-8")
    members = [parse_line(line) for line in data.split("\n") if line != ""]
    text = json.dumps({"members": members}) + "\n"
    write_atomic(path, text.encode("utf-8"))


def show(path):
    with open(path, "rb") as f:
        document = json.loads(f.read().decode("utf-8"))
    out = "".join(format_member(m) + "\n" for m in document["members"])
    sys.stdout.buffer.write(out.encode("utf-8"))
    sys.stdout.buffer.flush()


def write_atomic(path, content):
    """Replace path with content, so a failure never leaves a half-written file."""
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".gym-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(content)
        # mkstemp makes the file private (0600); give it the usual permissions.
        umask = os.umask(0)
        os.umask(umask)
        os.chmod(tmp, 0o666 & ~umask)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main(argv):
    if len(argv) != 3 or argv[1] not in ("save", "show"):
        sys.stderr.write("usage: gym.py save FILE | gym.py show FILE\n")
        return 2
    command, path = argv[1], argv[2]
    if command == "save":
        save(path)
    else:
        show(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
