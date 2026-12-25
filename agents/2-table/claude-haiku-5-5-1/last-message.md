I wrote `gym.py` in the project directory. The text round trip works: `save` then `show` returns the sample input byte for byte. Empty input also saves without error.

**The interop risk:** SPEC.md doesn't define the integer encodings in the JSON file, so the other implementation may pick different ones and the two programs won't read each other's files. I chose these:

- `status`: 0 = active, 1 = paused, 2 = cancelled (order in the spec)
- `day`: 0 = Monday through 6 = Sunday
- `start`: minutes since midnight (`18:30` → 1110)
- `joined`: Unix timestamp in seconds, UTC
- `price`: JSON number, printed with two decimals
- `discount`: JSON number, the whole percentage (`10%` → 10)

Send the other implementer this list, or add it to SPEC.md, before they finish. Their program must use exactly these values.

I also tested with the Python 3.15.3 on this machine and did not change SPEC.md. The leftover `gymtest` directory I tried to create sits outside the project; I couldn't remove it without approval, but it should be empty or absent.
