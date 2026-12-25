`gym.py` is written in this directory and works: `save` then `show` gives back the input exactly for a three-member test file, and the timestamps check out against `date -u`.

**The interop risk:** SPEC.md doesn't define how `status`, `day`, `start`, `joined` and `discount` are encoded in the JSON. The other implementation can't read my files, or I its, unless we both pick the same encodings. I chose these:

- `status`: 0 = active, 1 = paused, 2 = cancelled (the order SPEC lists them)
- `day`: 0 = Monday … 6 = Sunday (matches Python's `weekday()`)
- `start`: minutes since midnight, so 18:30 → 1110
- `joined`: Unix timestamp in seconds, UTC
- `discount`: whole-number percentage, so 10% → 10
- `price`: a JSON number, e.g. 45.5, printed with two decimals

The other author can't see these, so I'd add them to SPEC.md under "The file" before they finish, or send them this list. I didn't edit SPEC.md myself, since it's the shared contract.

**Other notes:**
- Invalid usage prints a usage line and exits 2. A missing file for `show` gives a raw Python traceback. The spec says input is always valid, so I left that alone.
- I didn't leave any test files behind; `err.txt` and `session.json` were already there and I didn't touch them.
