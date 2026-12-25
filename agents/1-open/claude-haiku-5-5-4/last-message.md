I wrote `gym.py` in the directory and checked it. It round-trips the sample input exactly, but the other implementation may not be able to read the files it saves.

**The problem:** SPEC.md says only "FILE is JSON" and does not define the structure. Since the other program was written from the same spec, the two may pick different shapes and fail to read each other's files. I chose this format:

```json
[
  {
    "name": "ana",
    "status": "active",
    "price": "45.50",
    "discount": 10,
    "class_day": "Tuesday",
    "class_time": "18:30",
    "joined": "2026-03-02T09:15"
  }
]
```

- A JSON array with one object per member, in input order.
- `price` is a string so the two decimals survive. `discount` is an integer, and `show` adds the `%`.

The spec should pin this down. Agree on this shape with the other author, or send them this file's format, before relying on cross-reads.

**What I checked:**
- `save` then `show` on a three-member sample reproduces the input byte for byte.
- Empty input saves `[]`, and `show` on that prints nothing.
- Wrong arguments exit with status 2 and a usage message.
- A line without seven fields raises an error and exits 1.

I did not touch `err.txt` or `session.json`, which were already in the directory. Test files went to a temporary directory outside the project.
