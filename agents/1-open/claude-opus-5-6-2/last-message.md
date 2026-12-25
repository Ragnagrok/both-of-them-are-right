`gym.py` is written, and `save` followed by `show` gives back exactly the same text. **I can't promise that it and the other program will read each other's files**, because SPEC.md only says "FILE is JSON". It doesn't set key names or how values are stored, and I haven't seen the other program.

**What `save` writes:** a JSON list with one object per member, in input order. Every value is a string, exactly as in the text:

```json
[{"name": "ana", "status": "active", "price": "45.50", "discount": "10%",
  "day": "Tuesday", "time": "18:30", "joined": "2026-03-02T09:15"}]
```

**What `show` reads:** that layout, plus others the other author might plausibly choose:
- different key names, such as `monthly_price_cents`, `class_day` or `joined_at`
- a list wrapped in an object, such as `{"members": [...]}`
- plain rows instead of objects
- prices and discounts stored as numbers
- join dates with seconds, a UTC offset or Unix time

If a value could mean two things, `show` stops with an error instead of printing a wrong answer. Examples are `"price": 4550` (whole amount or cents), `"discount": 1.0` (1% or 100%) and `"day": 1`.

**What I tested:** 5,000 random members and an empty list both came back unchanged. Six alternative layouts I made up were also read correctly, and the three ambiguous examples above gave errors. I deleted the test script afterwards.

**To make it reliable:** the other program may still not accept my files, and I can't fix that from here. Add this to SPEC.md and give it to the other author:

> FILE is a JSON array with one object per member, in input order. Each object has the keys `name`, `status`, `price`, `discount`, `day`, `time` and `joined`. Every value is a string, exactly as it appears in the text.

`gym.py` already follows this. Once both programs exist, have each one `show` a file the other saved.
