I wrote `gym.py` and it works on its own, but **SPEC.md doesn't fully define the status and day codes**. The other program may number them differently, so agree on them with the other author before relying on the files.

| Field | What I used | What the spec's example shows |
| --- | --- | --- |
| `status` | active=0, paused=1, cancelled=2 | Only 1 and 2 appear, so active=1, paused=2, cancelled=3 fits equally well |
| `day` | Monday=0 to Sunday=6 | Only 3 and 5 appear, so Monday=1 or Sunday=0 is also possible |

- **Status:** this is a guess, and I counted from 0 to match the days.
- **Day:** there is a weak hint for Monday=0. With that numbering, both example members' class day is the weekday they joined, but that could be coincidence.
- **If the programs differ:** most mismatches would go unnoticed, for example a paused member showing as active. `show` only stops with an error if a code is out of range.

To settle it, you could add this to SPEC.md and send it to the other author:

> `status`: 0 = active, 1 = paused, 2 = cancelled. `day`: 0 = Monday to 6 = Sunday.

If they've already chosen other codes, it's a small change to `STATUSES`, `DAYS` and how they're looked up in `gym.py`.

The spec doesn't state the other units either, but the example makes them fairly clear:
- **`price`:** cents
- **`discount`:** whole percent
- **`start`:** minutes after midnight
- **`joined`:** Unix seconds in UTC

**Checks:** about 20,000 members, mostly random, came back exactly the same after `save` then `show`, including with different time zones for each. Empty input works, and the spec's example file reads without errors. I couldn't test against the other program.

I also left the test script, `check_gym.py`, in this directory; you can delete it.
