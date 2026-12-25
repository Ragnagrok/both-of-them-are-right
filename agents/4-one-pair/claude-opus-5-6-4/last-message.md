I wrote `gym.py` and it works on its own, but `SPEC.md` leaves two codes open that the other program could choose differently. I haven't tested against that program.

**What I checked**
- `show` reads the example file in `SPEC.md`, and saving that output again gives the same data.
- 20,000 random members came back exactly the same after `save` and `show`, and so did empty input.

**What the example settles:** `price` is in cents, `discount` is a whole percentage, `start` is minutes after midnight, and `joined` is Unix time in seconds (UTC).

**What the spec doesn't settle:** please check these with the other author.

| Question | What I write | What I read | Risk |
| --- | --- | --- | --- |
| Status codes | `active` 1, `paused` 2, `cancelled` 3 | the same | The example shows only codes 1 and 2, without saying what they mean. I followed the order the spec lists them in. If the other program numbers them differently, members could show the **wrong status with no error**. |
| Sunday | 7 (Monday is 1) | 7 or 0 | Tuesday is 2 in the example, which fits Sunday being either 7 or 0. I can read both, but a program that expects 0 may not read my 7. |

Adding this line to `SPEC.md` would settle both:

> `status`: 1 = active, 2 = paused, 3 = cancelled. `day`: 1 = Monday to 7 = Sunday.

I haven't changed `SPEC.md`.
