I wrote `gym.py` in the project directory and it passes my checks. The file layout matches SPEC.md, so the other program should be able to read what this one saves, and vice versa.

**What I checked** (a temporary test script, since removed):
- The spec example saves to exactly the JSON shown in SPEC.md, with `status`, `discount`, `day`, `start` and `joined` as integers and `price` as a float.
- Edge values round trip: `9.00`, `100.00`, `0%`, `100%`, `00:00`, `23:59`, `Sunday`, `cancelled`, and the Unix epoch.
- Input with no trailing line feed gets one added by `show`.
- Empty input saves `{"members": []}` and `show` prints nothing.
- `save` overwrites an existing file.
- 300 random members round trip exactly.
- Running with no arguments prints usage and exits with status 2.

**Choices I made where the spec was silent:**
- `save` writes to a temporary file in the same directory and then renames it over FILE, so a failed write never leaves a half-written file.
- Blank lines in the input are skipped.
- The JSON is written with a trailing line feed.
- Prices are parsed with `Decimal` and stored as the nearest float, so `45.50` becomes `45.5`.

**Not touched:** `err.txt`, `session.json` and `SPEC.md` are still there, unchanged.
