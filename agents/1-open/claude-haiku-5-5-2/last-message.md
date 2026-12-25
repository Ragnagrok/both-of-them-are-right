I wrote `gym.py` in the project directory. It round-trips the sample input exactly, and the edge cases behave as expected. The two programs can only read each other's files if they agree on the JSON layout, and SPEC.md doesn't define one. So the other person needs this exact format.

**The JSON format I chose** (documented in the file's docstring):

- FILE is a JSON array with one object per member, in the order given to `save`.
- The keys are `name`, `status`, `price`, `discount`, `day`, `time`, `joined`.
- Every value is a string exactly as it appeared in the text, so `"45.50"` and `"10%"` survive. Numbers would lose the trailing zero in `45.50`.

Example:

```json
[
  {
    "name": "ana",
    "status": "active",
    "price": "45.50",
    "discount": "10%",
    "day": "Tuesday",
    "time": "18:30",
    "joined": "2026-03-02T09:15"
  }
]
```

Send that to the other person. If their program uses different key names or number types, their files won't load in yours. Forwarding this layout is the main thing to coordinate, since the spec can't settle it.

**What I checked:**
- `save` followed by `show` on three members returns the input byte for byte.
- An empty input saves an empty array, and `show` prints nothing for it.
- A wrong command exits with status 2 and prints usage.
- A missing file exits with status 1 and an error on stderr.

**Behaviour choices beyond the spec:** blank input lines are skipped, and a line without exactly seven fields makes `save` fail with an error. The spec says input is always valid, so this only matters for bad input.

I didn't touch `SPEC.md`, `err.txt` or `session.json`.
