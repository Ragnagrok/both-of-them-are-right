`gym.py` is written and works. However, `SPEC.md` leaves two codes open, so the other author could choose different ones.

**What I checked**
- `save` on the spec's sample input gives the same data as the example file, and `show` turns that file back into the exact text.
- About 20,000 generated members came back unchanged. They covered every status and day, 0% and 100% discounts, prices under 1.00, and join dates before 1970.
- Empty input also works.

I haven't tested it against the other person's program. I removed my temporary test script afterwards.

**What to agree with the other author**

| Value | What the example shows | What I write | If the other program differs |
| --- | --- | --- | --- |
| Sunday | Tuesday is 2, Friday is 5 | 7 | I also read 0 as Sunday, but their program might not read my 7. |
| `cancelled` | `active` is 1, `paused` is 2 | 3 | `show` stops with an error on any other code, rather than guessing. |

The example settles the other fields:
- **Price:** in cents.
- **Discount:** a whole percentage.
- **Start time:** minutes after midnight.
- **Joined:** Unix seconds in UTC.

I'd add this line to `SPEC.md` so both programs use the same codes: "status: 1 active, 2 paused, 3 cancelled; day: 1 Monday to 7 Sunday".
