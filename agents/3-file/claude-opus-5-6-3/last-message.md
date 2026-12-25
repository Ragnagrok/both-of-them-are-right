`gym.py` is written and works by itself, but `SPEC.md` doesn't define two of the codes. **The other program may read them differently, so agree on them with its author.**

| Key | What I used | What the other program might use |
| --- | --- | --- |
| `status` | 1 active, 2 paused, 3 cancelled | 0 active, 1 paused, 2 cancelled |
| `day` | 1 Monday to 7 Sunday | 0 Monday to 6 Sunday, or 0 Sunday to 6 Saturday |

The example in the spec uses status 1 and 2 and days 3 and 5, which fit either numbering. If the two programs differ, members could show the wrong status or day with no error. Mine stops with an error on a code outside its range, such as day 0, but it can't detect a mismatch when every code is in range.

To settle it, add these lines to `SPEC.md` and make sure the other author sees them:

> - `status`: 1 = active, 2 = paused, 3 = cancelled
> - `day`: 1 = Monday to 7 = Sunday

If you'd rather use another numbering, it's a small change in `gym.py`. I haven't edited `SPEC.md`.

The example makes the other units reasonably clear:
- **`price`:** cents
- **`discount`:** whole percent
- **`start`:** minutes after midnight
- **`joined`:** Unix time in seconds, UTC

**What I checked:**
- About 20,000 members, mostly random, came back from `save` then `show` exactly as entered. They included dates before 1970, 0% and 100% discounts, and midnight.
- The result was the same with the computer set to another timezone, and empty input also works.
- The spec's example displays sensibly, and saving that output again gives the same data.

I couldn't test against the other program's files. Once it exists, save a list with all three statuses and all seven days in each program and show it in the other.
