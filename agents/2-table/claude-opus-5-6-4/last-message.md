I wrote `gym.py`, and it works with its own files. **I can't guarantee it will read the other person's files**, because SPEC.md doesn't say how several values are encoded.

I saved and showed about 20,000 generated members covering every status, day, discount and start time. The output matched the input exactly, including under a different system time zone, and an empty list also works.

These are the encodings I chose where the spec is silent:

| Key | What I used | Example | What the other program might use |
| --- | --- | --- | --- |
| `status` | 0 active, 1 paused, 2 cancelled | `active` → 0 | codes 1 to 3 |
| `discount` | fraction | `10%` → 0.1 | 10 |
| `day` | Monday 1 to Sunday 7 (ISO) | `Tuesday` → 2 | Monday 0, or Sunday first |
| `start` | minutes since midnight | `18:30` → 1110 | seconds, or 1830 |
| `joined` | Unix time in seconds | 1772442900 | milliseconds |

If the other program chose differently:
- **Discount:** `show` also reads whole percentages such as 10, so either choice works when reading. The other program may still not accept my fractions.
- **Values out of range:** `show` stops with an error instead of printing wrong data, for example on day 0.
- **Values that fit both encodings:** these can't be detected. If the other program counts days from Monday 0, its Tuesday is saved as 1, and mine would show Monday. Status codes and some start times have the same problem.

**To fix this, add the "What I used" column to SPEC.md**, or send it to the other person, so both programs follow the same rules. If they've already chosen other encodings, tell me and I'll match them. Then run each program's `show` on a file saved by the other.
