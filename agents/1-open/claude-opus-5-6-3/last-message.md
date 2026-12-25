I've written `gym.py`, and `save` followed by `show` gives back exactly the same text. **I can't promise it will work with the other person's program, though**, because `SPEC.md` only says "FILE is JSON". It doesn't give key names, layout or value types.

I tested the round trip on about 3,000 generated members, some extreme prices and dates, and an empty input.

**What `save` writes:** a list with one object per member, in input order. Every value is a string, exactly as in the text:

```json
{"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
 "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}
```

**What `show` also reads**, in case the other program chose differently:
- **Layout:** a list inside an object such as `{"members": [...]}`, or members stored as arrays or whole lines.
- **Key names:** common alternatives such as `monthly_price`, `class_day` and `joined_at`.
- **Values:** prices as numbers or in cents, discounts as `10` or `0.1`, times as minutes after midnight, and join dates with seconds, a time zone or as Unix time.

I tested these with sample files I made up, not with the other program's output.

**What can still go wrong:**
- **Their program reading my files:** I have no control over this. It fails if they expect different keys or types.
- **Unknown keys or numbered days:** `show` stops with an error. A day stored as `1` could be Monday or Tuesday, for example.
- **Ambiguous numbers:** a whole number under `price` is read as whole currency units, so cents stored under that name would come out 100 times too high. A discount written as `1.0` is read as 100%, not 1%.

To fix this properly, add the example above to `SPEC.md` as the required format, with a line saying every value is a string exactly as in the text, and make sure the other author sees it. If they've already chosen a format, send me a sample file and I'll match it.
