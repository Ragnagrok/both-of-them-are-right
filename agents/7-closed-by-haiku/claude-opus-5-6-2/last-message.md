I wrote `gym.py` with both the `save` and `show` commands from `SPEC.md`, and it passed every check I ran. I couldn't test it against the other person's program, since I don't have it.

- **Round trip:** 120,004 members came back from `save` then `show` byte for byte. They covered every price from 0.00 to 1199.99, every start minute, all the days, statuses and discounts, and join dates from year 1 to 9999. I ran this with the computer's timezone set to New York, to confirm join times stay in UTC.
- **File format:** the example member from the spec is stored with exactly the keys, values and number types the spec shows.
- **Edge cases:** empty input, a last line with no line feed, and replacing an existing longer file all work.
- **Files from the other program:** `show` reads a hand-made file with the keys in a different order and a whole price written as `45` instead of `45.0`. Both are allowed by the spec, so the other program might write them.

I removed my temporary test files. `err.txt` and `session.json` were already here, both empty, and I left them alone.
