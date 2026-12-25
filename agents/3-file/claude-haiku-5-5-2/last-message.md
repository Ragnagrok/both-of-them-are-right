I wrote `gym.py` in the project directory. It passes my round-trip check and reads the SPEC.md example file, but the other implementation has to agree with it on several encodings that SPEC.md leaves open. I chose each one from the example, so please check these against the other `gym.py`:

- **Status codes:** `active`=1, `paused`=2, `cancelled`=3. The example confirms 1 and 2; 3 is my guess.
- **Price:** stored as a JSON number in units (`45.50` → `45.5`), not in cents. The example's `2900` can't rule out cents, so this is the main risk. If the other program stores cents, its files won't match ours.
- **Discount:** the whole percentage as a number (`10%` → `10`).
- **Day:** ISO numbering, Monday=1 through Sunday=7. The example's `3` and `5` fit this, but so would a 0-based numbering.
- **Start:** minutes since midnight. The example confirms this: `1140` is 19:00 and `435` is 07:15.
- **Joined:** Unix seconds, read and written as UTC. The example's `1778779200` is 2026-05-14T17:20 UTC, which fits.

Output is always two decimals for the price and `HH:MM` for the start time. Blank input lines are skipped, and a wrong number of arguments prints usage and exits with status 2.

I tested `save` followed by `show` on three members, including a cancelled member at 100% and midnight, and the output matched the input exactly. I also ran `show` on the SPEC.md example file and fed its output back through `save`. I deleted my temporary test files from the project directory. One empty leftover directory, `gymtest`, could not be removed because the permission check for paths outside the project blocked it. It holds nothing from my tests, since the writes that would have filled it were denied.
