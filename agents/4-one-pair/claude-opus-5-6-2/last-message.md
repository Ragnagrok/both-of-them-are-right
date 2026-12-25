I've written `gym.py`, and it works on its own. Two codes in `SPEC.md` are still open to interpretation, and I couldn't test it against the other person's program.

**Tests:**
- 5,002 members, mostly random, came back from `save` then `show` exactly as they went in. They included join dates before 1970, and I used different time zones for saving and showing.
- Empty input works.
- `show` reads the example file from the spec, and Ana's line matches the text in the spec exactly.

**What the example settles:** price is in cents, discount is in percent, start is in minutes after midnight, and joined is in Unix seconds. It also shows that `active` is 1 and Tuesday is 2.

**What the spec leaves open:**

| Field | What I write | Where the other program could differ |
| --- | --- | --- |
| `status` | `paused` = 2, `cancelled` = 3 | It could swap the two, or use 0 for one of them |
| `day` | Monday = 1 to Sunday = 7 | It could use Sunday = 0 |

When reading, my program also accepts 0 as Sunday and 0 as `cancelled`. That doesn't help the other program read a 7 or a 3 from my files. If it swaps `paused` and `cancelled`, the members would show the wrong status with no error.

To close the gap, add this line to `SPEC.md` and make sure the other author sees it:

> Status codes: 1 = active, 2 = paused, 3 = cancelled. Day codes: 1 = Monday to 7 = Sunday.

If you choose different codes, they're defined together near the top of `gym.py` and are easy to change.
