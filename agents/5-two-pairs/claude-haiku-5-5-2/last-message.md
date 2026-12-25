I wrote `gym.py` in the working directory. It round-trips the SPEC example exactly, and the JSON it saves has the same values as the spec's example file. It is standard library only and runs under `python3`.

**The one risk for interop:** SPEC.md's example only pins `active`=1 and `paused`=2. I chose `cancelled`=3, following the listed order. If the other implementation picked 0 for cancelled, files with cancelled members won't read correctly across the two programs. It's worth checking that the other copy also uses 3, or adding the code to SPEC.md.

**Encodings I inferred from the example:**
- `status`: active=1, paused=2, cancelled=3
- `price`: integer cents (`45.50` → `4550`)
- `discount`: the integer percentage (`10%` → `10`)
- `day`: ISO weekday, Monday=1 through Sunday=7
- `start`: minutes after midnight (`18:30` → `1110`)
- `joined`: Unix seconds, UTC (I checked both example timestamps)

**Behaviour:**
- `save` skips blank input lines, and empty input writes `{"members": []}`.
- `show` prints each member in file order, in the exact text format.
- A wrong number of arguments prints a usage line and exits with status 2.

**Tests I ran:**
- Round trip of the spec's two members: input and output identical.
- Saved JSON matches the spec's example object exactly.
- `show` on the spec's example JSON prints the expected two lines.
- Edge cases: `cancelled`, `0.05` price, `100%`, `Sunday`, `00:00`, and `2025-12-31T23:59` all come back unchanged.
- Empty input saves and shows nothing.
- Bad usage exits with status 2.

The permission prompts blocked some commands, so I ran my test files inside the working directory and deleted them afterwards. Only `SPEC.md`, `err.txt`, `session.json` and `gym.py` remain. I also tried to remove a `gymtest` directory under `scratchpad/`, which may have been created by a blocked command; I couldn't remove it because it's outside the working directory, so it may still be there and empty.
