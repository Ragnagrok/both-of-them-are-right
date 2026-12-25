I found nine places where two programs could both follow `SPEC.md` and still not read each other's files. I've changed `SPEC.md` to close all of them. No `gym.py` has been written or tested; I only checked that the new example's JSON parses and that its start and join times are right.

**The same value could be written differently**

| Field | What was open | Now |
| --- | --- | --- |
| `status` | No codes were given at all | 1 = active, 2 = paused, 3 = cancelled |
| `price` | 45.5 or 4550 | Integer hundredths: 4550 |
| `discount` | 10 or 0.1 | Integer percent: 10 |
| `day` | Starting at 0 or 1, on Monday or Sunday | 1 = Monday to 7 = Sunday |
| `start` | Minutes or seconds after midnight, or 1830 | Minutes after midnight: 1110 |
| `joined` | Seconds, milliseconds, or digits like 202603020915 | Unix time in whole seconds, negative before 1970 |

**One program's file could be rejected or misread by the other**

- **Encoding:** it wasn't stated. It is now UTF-8 without a byte order mark.
- **JSON form:** a program could add extra keys, or write an integer as `1110.0`, and a strict reader could refuse it. Objects now have exactly the listed keys, and integers are plain digits. `show` must accept any whitespace and key order.
- **Names:** "lowercase letters" could include `é` for one author and not the other. It now means `a` to `z`.

I also spelled out the time range as `00:00` to `23:59` and added the example member as it appears in the file, so both authors can check against it.

**Check these two choices:**
- **`price` and `discount` types:** both were "number" and are now "integer". For `price`, this also avoids decimal rounding.
- **Accented names:** `a` to `z` rules them out. If you need them, change that line to say which letters are allowed; the UTF-8 rule already covers storing them.

If either author has already started, give them the new version, because the old one didn't settle any of this.
