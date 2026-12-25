I wrote `gym.py`, and it works on its own. But `SPEC.md` leaves two codes open, so agree on them with the other author.

**What I checked**
- `save` then `show` gave back the exact input for 5,001 members, most of them random, with a different time zone set for each command.
- Ana's line from the spec saves as exactly the object in the example file.
- `show` reads the example file, and an empty list also works.
- I haven't tested against the other program, since I don't have it.

**What the spec doesn't say**

The example shows most of the encoding: price in cents, start in minutes after midnight, joined in Unix seconds, `active` = 1 and `Tuesday` = 2. It implies `paused` = 2, though the spec never says which text Leo's record stands for. These two codes appear nowhere:

| Value | I write | The other program might write |
| --- | --- | --- |
| `cancelled` | 3, following the order in the spec | 0 |
| `Sunday` | 7, with Monday = 1 | 0, if it counts from Sunday |

My `show` accepts either code for both values. The risk is in the other direction: if the other program only knows 0 for `cancelled` or `Sunday`, it will fail or show the wrong value on my files. I can't fix that from my side.

**Suggested fix:** add this to `SPEC.md` and make sure the other author sees it:

> Status codes: 1 `active`, 2 `paused`, 3 `cancelled`. Days: 1 `Monday` to 7 `Sunday`. Price is in cents, discount in whole percent, `start` in minutes after midnight, `joined` in Unix seconds, UTC.

I left `SPEC.md` unchanged because you're both working from it.
