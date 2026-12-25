I wrote `gym.py` in the working directory and checked that `save` followed by `show` gives back the input exactly. The other implementation may not match mine, though, because SPEC.md says only "FILE is JSON" and doesn't give the structure.

**The JSON format I chose** is an array of objects, in the order given to `save`. The keys are the spec's field names, and every value is stored as its exact text, so `"45.50"` keeps its trailing zero:

```json
[
  {"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
   "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}
]
```

To improve the odds of interoperating, `show` also accepts an object wrapping the array under `members`, `gym` or `data`, numeric price and discount values, and arrays of plain strings or of 7-element arrays. I'd still give the other author this format explicitly, or add it to SPEC.md, since the spec doesn't pin it down.

**Checks I ran:**
- A three-member sample went through `save` then `show`, and the output matched the input byte for byte.
- Malformed input (a line with 2 fields) exits with status 1 and writes no file.
- A missing file exits with status 1, and no arguments prints usage and exits with status 2.

The test files are deleted. I left `SPEC.md`, `err.txt` and `session.json` untouched.
