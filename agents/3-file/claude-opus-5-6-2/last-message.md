`gym.py` is written and works on its own, but **I can't guarantee it will read the other program's files correctly, or the reverse**. `SPEC.md` never says which number stands for which status or day, so I had to guess.

| Key | My numbering | Also fits the spec |
| --- | --- | --- |
| `status` | 1 = active, 2 = paused, 3 = cancelled | 0 = active, 1 = paused, 2 = cancelled |
| `day` | 1 = Monday to 7 = Sunday | 0 = Monday to 6 = Sunday, or 0 = Sunday to 6 = Saturday |

The example only shows statuses 1 and 2 and days 3 and 5, without saying what they mean, so it fits all of these. If the other author chose differently, members could show the wrong status or day without any error. My program stops with an error on a code outside its range, such as day 0, but it can't detect a mismatch within the range.

**To fix this,** add these lines to `SPEC.md` and make sure the other author sees them:

> - `status`: 1 = active, 2 = paused, 3 = cancelled
> - `day`: 1 = Monday to 7 = Sunday

If you prefer another numbering, only the two tables at the top of `gym.py` need to change.

The example's values make the other units fairly clear, though stating them in the spec would help too:
- **`price`:** cents
- **`discount`:** whole percent
- **`start`:** minutes after midnight
- **`joined`:** Unix seconds, UTC

**What I checked:**
- About 5,000 members came back exactly as entered after `save` and `show`, even with the computer set to different time zones. They included 0% and 100% discounts, midnight, a leap day and dates before 1970.
- An empty list works.
- The example in the spec displays with sensible values: zoe is active at 29.00 with a Wednesday 19:00 class, and max is paused at 52.50 with a Friday 07:15 class. The statuses and days there rely on my numbering.

I haven't tested it against the other program, since I don't have it.
