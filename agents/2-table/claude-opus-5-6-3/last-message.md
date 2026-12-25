I wrote `gym.py`, and it reads back its own files correctly. **I can't promise it will exchange files with the other program**, because `SPEC.md` leaves five encodings open. The two of you need to agree on them.

| Key | What I chose | What the other author might choose |
| --- | --- | --- |
| `status` | 0 active, 1 paused, 2 cancelled | 1, 2, 3 |
| `discount` | fraction: 10% is `0.1` | `10` |
| `day` | 0 Monday to 6 Sunday | 1 to 7, or Sunday as 0 |
| `start` | minutes since midnight: 18:30 is `1110` | seconds, or `1830` |
| `joined` | Unix timestamp in seconds | milliseconds |

These are my best guesses. For `discount`, the spec gives a small hint: its type is "number", while the whole-number fields are "integer". The other choices are just common conventions.

**To fix this,** add these lines to `SPEC.md` and make sure the other author sees them:

> - `status`: 0 = active, 1 = paused, 2 = cancelled
> - `discount`: a fraction from 0 to 1, so 10% is 0.1
> - `day`: 0 = Monday to 6 = Sunday
> - `start`: minutes since midnight, UTC not implied
> - `joined`: Unix timestamp in seconds, UTC

I haven't changed `SPEC.md`. If you agree on different encodings, `gym.py` will need a small edit to match.

**If the encodings don't match:** `show` stops with an error naming the member and field when a value can't be right, such as a discount of `10` or day `7`. It can't catch everything: if the other program counts Monday as 1, a Monday class would show as Tuesday with no error.

**What I tested:**
- `save` then `show` gave back exactly the same text for 20,001 members. They covered every status, day, discount and start time, with join dates from 1950 to about 2070, under different system time zones.
- Empty input works.
- Five deliberately mismatched values, one for each field above, were all rejected.

I had no file from the other program to test with. Once you have one, run `python3 gym.py show FILE` and compare the output with the original text.
