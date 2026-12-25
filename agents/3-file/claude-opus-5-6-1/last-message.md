I wrote `gym.py` and it works by itself, but **SPEC.md doesn't fully define the file format, so it may not read the other program's files correctly**. The spec never says which numbers stand for which status or day, and its example fits more than one numbering.

| Field | What I chose | Other numbering that fits the example |
| --- | --- | --- |
| `status` | 1 = active, 2 = paused, 3 = cancelled | 0 = active, 1 = paused, 2 = cancelled |
| `day` | 1 = Monday to 7 = Sunday | 0 = Monday to 6 = Sunday, or 0 = Sunday to 6 = Saturday |

If the other author chose differently, a member could show the wrong status or day with no error. `show` stops with an error on codes outside my ranges, such as 0, but it can't detect a mismatch when all the codes are in range.

To fix this, agree the numbering with the other author, ideally by adding these lines to SPEC.md:

> `status`: 1 = active, 2 = paused, 3 = cancelled
> `day`: 1 = Monday to 7 = Sunday

If you settle on something else, it's a small change in `gym.py`. I haven't edited SPEC.md.

The example does settle the other units:
- **Price:** cents
- **Discount:** whole percent
- **Start time:** minutes since midnight
- **Joined:** Unix seconds in UTC

**Checks**
- `save` followed by `show` gave back exactly the same text for about 20,000 random members plus some edge cases, and changing the computer's time zone made no difference.
- An empty member list works too.
- The spec's example file displays as:

```
zoe active 29.00 15% Wednesday 19:00 2026-05-14T17:20
max paused 52.50 5% Friday 07:15 2025-11-08T11:45
```

I haven't tested it against the other person's program. Once both exist, save a file with each one that covers all three statuses and all seven days, then show it with the other.
