`gym.py` is written, and it passed every check I ran against `SPEC.md`. I couldn't test it against the other person's program, so compatibility rests on both of us following the spec.

- **Spec example:** `save` produces exactly the JSON values shown in the spec. `show` turns them back into the original line, even with the keys in a different order.
- **Round trip:** 20,005 members came back from `save` then `show` exactly as they went in. They include `0.00` and `0.05` prices, 0% and 100% discounts, midnight and 23:59 classes, a leap day, and join dates before 1970 and from year 1 to 9999.
- **File format:** every field except `name` is saved as a plain integer.
- **Time zone:** I ran the checks with the computer set to New York time, and join times still came out in UTC.
- **No members:** empty input saves an empty list, and `show` then prints nothing.

The one limit I know of is a join date in year `0000`, which would fail because Python's dates start at year 1.

I deleted my temporary check script, so `gym.py` is the only file I added.
