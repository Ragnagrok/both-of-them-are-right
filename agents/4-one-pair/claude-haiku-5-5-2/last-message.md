I wrote `gym.py` in the directory and tested it. A save-then-show round trip gives back the input exactly, and the SPEC.md example file shows the expected lines. The file uses only the standard library.

**The risk for your interop:** SPEC.md doesn't define several mappings, so I inferred them from the example. The other implementation has to make the same choices, or the files won't match:

- **status:** `active=1`, `paused=2`, `cancelled=3`. Only `active=1` and `paused=2` (leo's record) are backed by the example. `cancelled=3` is my guess.
- **price:** integer cents (`45.50` → `4550`).
- **discount:** integer percentage (`10%` → `10`).
- **day:** ISO weekday, `Monday=1` … `Sunday=7`. The example's `Tuesday=2` and `Friday=5` confirm this.
- **start:** minutes since midnight (`18:30` → `1110`).
- **joined:** Unix timestamp in UTC. I checked that `2026-03-02T09:15` gives `1772442900`, as in the example.

The most likely mismatch is `cancelled`. Sending the other author these choices would keep both programs in step.

**Checks run:** round trip of three members (including a `0.05` price, `100%` discount, and a Sunday midnight class), save of empty input, and the usage error. The temporary test files are deleted. Bad input and bad JSON raise a traceback rather than a friendly message.

I didn't touch `SPEC.md`, `err.txt` or `session.json`.
