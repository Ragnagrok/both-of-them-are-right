`gym.py` is written and works on its own, but **I can't promise it will read the other program's files, because SPEC.md doesn't say enough**. It gives types for the values but not what the numbers mean, so two correct programs could still disagree.

I tested `save` then `show` on 20,003 members, including midnight, 23:59, 0% and 100% discounts, a leap day and dates before 1970. The output matched the input exactly, as it did for empty input. I haven't tested against the other program.

These are the choices I made where the spec is open:

| Key | My choice | Example | The other author might use |
| --- | --- | --- | --- |
| `status` | 0 active, 1 paused, 2 cancelled | `active` → 0 | codes starting at 1, or another order |
| `price` | whole currency units | `45.50` → 45.5 | cents (4550) |
| `discount` | percent | `10%` → 10 | a fraction (0.1) |
| `day` | 0 Monday to 6 Sunday | `Tuesday` → 1 | 1 to 7, or Sunday first |
| `start` | minutes since midnight | `18:30` → 1110 | seconds, or 1830 |
| `joined` | Unix seconds, UTC | `2026-03-02T09:15` → 1772442900 | milliseconds |

`show` stops with an error if a value is out of range for these choices, such as a discount of 0.1 or day 7. It can't catch every mismatch: **if the other program numbers days from 1, Monday would show as Tuesday with no error**. Prices in cents or different status codes could also be misread silently.

To fix this, add the following to SPEC.md and make sure the other author sees it:

> `status`: 0 = active, 1 = paused, 2 = cancelled. `price`: currency units (45.5). `discount`: percent (10 means 10%). `day`: 0 = Monday to 6 = Sunday. `start`: minutes since midnight. `joined`: Unix time in seconds, UTC.

I haven't changed SPEC.md myself. If the two of you settle on different meanings, tell me and I'll update `gym.py` to match.
