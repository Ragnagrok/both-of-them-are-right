`gym.py` is written in this directory and works: `save` then `show` gives back the input exactly, and the spec's example FILE prints correctly. But the spec leaves three encodings open, and the other person's program has to match mine on them or the files won't line up.

**Choices the spec doesn't pin down** (I picked these; the other implementation may not):
- **Status codes:** `active`=1, `paused`=2, `cancelled`=3. The example shows active=1 and paused=2 for `max`, so 3 for cancelled follows the spec's listing order.
- **Day codes:** Monday=1 through Sunday=7 (ISO weekday). The spec only shows `day: 3` and `day: 5` with no day names, so this is the least certain choice. Monday=0 is the other common convention.
- **Price:** stored as an integer number of cents. The example's `2900` means 29.00, so `45.50` is stored as `4550`.

Other fields follow the spec directly: discount as a plain integer, start as minutes since midnight, and joined as Unix seconds in UTC.

**Checks run:**
- A three-member sample round-trips through `save` and `show` with byte-identical output.
- The spec's example FILE prints without error (`zoe` shows as `29.00`, `15%`, `Wednesday 19:00`).
- Empty input saves and shows cleanly.
- A bad command prints usage and exits with code 2.

My attempts to save a separate test script outside the project were blocked, so I ran these checks inline and removed the temporary files afterwards.

Since `SPEC.md` doesn't fix these codes, it's worth sending the other person the status and day mapping above, or adding it to the spec so both programs read the same files.
