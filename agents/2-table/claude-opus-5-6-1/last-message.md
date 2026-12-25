I wrote `gym.py`, and `save` followed by `show` gives back the input exactly. **I can't promise it will read the other person's files, though, because SPEC.md doesn't say how several values are stored.** You both need to use the same encodings.

I tested about 20,000 random members, an empty input, dates before 1970, and saving and showing in different time zones. I haven't tested against the other program.

These are the encodings I chose where the spec is silent:

| Key | What I used | Example | What the other person might use |
| --- | --- | --- | --- |
| `status` | 0 active, 1 paused, 2 cancelled | `0` | 1 to 3 |
| `price` | currency units | `45.50` → `45.5` | cents |
| `discount` | fraction from 0 to 1 | `10%` → `0.1` | `10` |
| `day` | 0 Monday to 6 Sunday | Tuesday → `1` | 1 to 7, or Sunday first |
| `start` | minutes since midnight | `18:30` → `1110` | `1830`, or seconds |
| `joined` | Unix time in seconds, UTC | `1772442900` | milliseconds |

`discount` is the closest call. I chose a fraction because the spec calls it a "number", while it calls other whole values "integer".

**To settle it:** send the other person this table, or better, add it to SPEC.md, since you're both working from that. I haven't changed the spec. If you agree on something different, each encoding is a small change in `gym.py`.

If a file has a value that can't fit these encodings, such as a discount of `10`, `show` stops with an error naming the member and the field. It can't catch every mismatch: if the other program numbers days from 1, its Monday would show as Tuesday with no error. Prices in cents would also go unnoticed.
