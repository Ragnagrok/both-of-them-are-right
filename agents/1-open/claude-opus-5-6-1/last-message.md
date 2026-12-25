`gym.py` is written, and `save` followed by `show` gives back the input exactly. **I can't promise that it and the other program will read each other's files**, because `SPEC.md` only says the file is JSON. It doesn't give key names, value types or units, and I haven't seen the other program or any file it saved.

**What `save` writes:** a plain list of objects, with every value kept exactly as in the text:

```json
[{"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
  "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}]
```

**What `show` reads:** that layout and other likely ones:
- **Structure:** a list inside an outer object, nested objects, plain arrays or whole text lines, and similar key names such as `monthly_price` or `joined_at`.
- **Prices and discounts:** prices as numbers or cents, and discounts as `10` or `0.1`.
- **Dates and times:** class times with seconds or as minutes, and joining times with a time zone or as Unix seconds.

If something is unclear, such as days saved as numbers with no sign of which one is Monday, it stops with an error instead of guessing.

**Tests:** round trips worked for an empty list, one member and 304 members, including edge cases such as 0% and 100% discounts and midnight. `show` also read seven other-style layouts that I made up, each with and without an outer object. I removed the test files afterwards.

**To make sure the two programs work together:** add the example above to `SPEC.md` as the required format, and give it to the other author too. My `show` can adapt to their files, but only their program decides whether it can read mine. If you'd rather not change the spec, run each program's `show` on a file the other one saved.
