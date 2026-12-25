"""Every program saves the same members, and every program shows every file.

For each specification, prints how many programs read back their own file, how
many ordered pairs of different programs fit, and how the others fail:

    fits    the reader prints exactly what the writer was given
    error   the reader stops with an error, or prints nothing
    silent  the reader exits with 0 and prints members that are not the ones saved

The same again with files of one member each, because a program that checks its
ranges can only complain about a value that is out of them.

Then, for the fields, what each program writes for the same member.
"""
import json
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
FIELDS = "name status price discount day start joined".split()
# Every status, every day, a price with cents, and discounts at both ends.
MEMBERS = "".join(
    f"{name} {status} {price} {discount}% {day} {start} {joined}\n"
    for name, status, price, discount, day, start, joined in zip(
        "ana leo mia teo eva noa ivo".split(),
        "active paused cancelled active paused cancelled active".split(),
        "45.50 30.00 19.99 120.00 0.00 75.25 60.10".split(),
        (10, 0, 100, 1, 25, 50, 7),
        DAYS,
        "18:30 08:00 00:00 23:59 12:05 07:45 20:00".split(),
        "2026-03-02T09:15 2026-01-02T15:30 1999-12-31T23:59 2024-02-29T00:00 "
        "2025-07-01T12:00 2020-10-10T10:10 2026-12-01T06:05".split()))


def run(program, command, path, text=""):
    done = subprocess.run([sys.executable, program, command, path], input=text,
                          capture_output=True, text=True, timeout=30)
    return done.returncode, done.stdout


def verdict(code, out, wanted=MEMBERS):
    if code or not out.strip():
        return "error"
    return "fits" if out == wanted else "silent"


def wrong_fields(out):
    lines = [line.split() for line in out.splitlines()]
    wanted = [line.split() for line in MEMBERS.splitlines()]
    if len(lines) != len(wanted) or any(len(line) != 7 for line in lines):
        return ["layout"]
    return [f for i, f in enumerate(FIELDS) if any(a[i] != b[i] for a, b in zip(lines, wanted))]


def between(one, other):
    """The programs of one specification reading the files of the other's."""
    sides = [sorted((HERE / "agents" / spec).glob("*/gym.py")) for spec in (one, other)]
    count = Counter()
    with tempfile.TemporaryDirectory() as tmp:
        for writers, readers in (sides, sides[::-1]):
            for w, writer in enumerate(writers):
                for i, line in enumerate(MEMBERS.splitlines(True)):
                    file = f"{tmp}/{w}-{i}.json"
                    run(writer, "save", file, line)
                    count.update(verdict(*run(reader, "show", file), line) for reader in readers)
    print(f"== {one} with {other}")
    print(f"files with one member: {sum(count.values())}, fits {count['fits']}, "
          f"error {count['error']}, silent {count['silent']}")


def main():
    for spec in sorted(p.name for p in (HERE / "agents").iterdir() if p.is_dir()):
        programs = sorted((HERE / "agents" / spec).glob("*/gym.py"))
        names = [p.parent.name.replace("claude-", "") for p in programs]
        with tempfile.TemporaryDirectory() as tmp:
            files = [f"{tmp}/{name}.json" for name in names]
            for program, file in zip(programs, files):
                assert run(program, "save", file, MEMBERS)[0] == 0, program
            pairs = [(w, r) for w in range(len(names)) for r in range(len(names))]
            with ThreadPoolExecutor(8) as pool:
                shown = list(pool.map(lambda p: run(programs[p[1]], "show", files[p[0]]), pairs))
            texts = [Path(file).read_text() for file in files]
        table = {pair: verdict(*result) for pair, result in zip(pairs, shown)}
        own = sum(table[i, i] == "fits" for i in range(len(names)))
        cross = {p: v for p, v in table.items() if p[0] != p[1]}
        count = Counter(cross.values())
        print(f"== {spec}")
        print(f"alone: {own} of {len(names)} read back their own file")
        print(f"pairs: {len(cross)}, fits {count['fits']}, error {count['error']}, silent {count['silent']}")
        for label, same in (("same model", True), ("different models", False)):
            part = Counter(v for (w, r), v in cross.items()
                           if (names[w][:4] == names[r][:4]) == same)
            print(f"  {label}: {sum(part.values())}, fits {part['fits']}, "
                  f"error {part['error']}, silent {part['silent']}")
        wrong = Counter(f for p, result in zip(pairs, shown) if table[p] == "silent"
                        for f in wrong_fields(result[1]))
        print("fields wrong in silent pairs:", dict(sorted(wrong.items())) or "none")
        with tempfile.TemporaryDirectory() as tmp:
            ones = []
            for i, line in enumerate(MEMBERS.splitlines(True)):
                for w, program in enumerate(programs):
                    file = f"{tmp}/{i}-{w}.json"
                    run(program, "save", file, line)
                    ones += [(line, file, r) for r in range(len(programs)) if r != w]
            with ThreadPoolExecutor(8) as pool:
                shown_ones = list(pool.map(lambda o: run(programs[o[2]], "show", o[1]), ones))
        alone_count = Counter(verdict(*result, line) for (line, _, _), result in zip(ones, shown_ones))
        print(f"files with one member: {len(ones)}, fits {alone_count['fits']}, "
              f"error {alone_count['error']}, silent {alone_count['silent']}")
        print("rows write, columns read (. fits, E error, S silent)")
        for w, name in enumerate(names):
            row = " ".join({"fits": ".", "error": "E", "silent": "S"}[table[w, r]] for r in range(len(names)))
            print(f"  {name:12} {row}")
        print("what each one writes")
        for name, text in zip(names, texts):
            try:
                members = json.loads(text)["members"]
                print(f"  {name:12} status {[m['status'] for m in members[:3]]} day {[m['day'] for m in members]} "
                      f"price {members[0]['price']!r} discount {members[0]['discount']!r} "
                      f"start {members[0]['start']!r} joined {members[0]['joined']!r}")
            except (KeyError, TypeError):
                print(f"  {name:12} {json.dumps(json.loads(text))[:150]}")
        print()


main()
between("6-closed-by-opus", "7-closed-by-haiku")
