I wrote `gym.py` and it works on its own: `save` then `show` gave back exactly the same text for about 3,000 members, and for empty input. **I can't promise that it and the other program will read each other's files**, because `SPEC.md` only says "FILE is JSON". It doesn't give the key names or how the values are written, and I haven't seen the other program.

My `save` writes a list of objects, with every value as a string exactly as it appears in the text:

```json
[{"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
  "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}]
```

**Reading their files:** my `show` also accepts other likely layouts, which I tested with hand-made examples:
- a `{"members": [...]}` wrapper, or members stored as plain lists or text lines
- some other key names, such as `monthly_price`, `class_day` or `joined_at`
- prices as numbers or in cents, and discounts as `10` or `"10%"`
- join times with a `Z` or a UTC offset

If a value could mean two things, such as day `1` or discount `0.1`, it stops with an error instead of printing a wrong member. Key names I didn't think of also give an error.

**Them reading my files:** this depends entirely on their program. For example, it would fail if it expects different key names or a numeric price.

To fix this properly, add the layout to `SPEC.md` so you both follow it. You could paste this under "The file":

> FILE is a JSON array with one object per member, in input order. Each object has the keys `name`, `status`, `price`, `discount`, `day`, `time` and `joined`. Every value is a string, exactly as in the text.

I haven't changed `SPEC.md`, since the other author is working from it too. If you agree on a different layout, `gym.py` will only need a small change.
