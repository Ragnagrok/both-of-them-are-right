I've written `gym.py`, and it works. `save` gives the same data as the example in SPEC.md, and `show` turns that example back into the original text. A round trip of 20,000 random members also came back identical, covering every status, day, discount and start time, plus join dates before 1970.

**Agree on these two codes with the other author.** SPEC.md doesn't fully define them, so the two programs could differ:

| Value | The spec shows | I write | I also read |
| --- | --- | --- | --- |
| `cancelled` | only `active` = 1 and `paused` = 2 | 3 | 0 |
| `Sunday` | only Tuesday = 2 and Friday = 5 | 7 | 0 |

My `show` handles either choice from the other program. I can't make theirs do the same: if it uses 0 for Sunday and accepts only that, it will fail on files I save with a Sunday class. The same goes for `cancelled`.

The fix is to add this line to SPEC.md and make sure the other author sees it:

> Status codes: 1 active, 2 paused, 3 cancelled. Days: 1 Monday to 7 Sunday.

The units are also only implied, but the example settles them: price in cents, discount in whole percent, start in minutes after midnight, and joined in Unix seconds, UTC.

I haven't tested against the other program, since I don't have it, and I left SPEC.md unchanged.
