I wrote `gym.py` to the spec, and it passed all my checks. I couldn't test it against the other person's program, only against the spec.

- **Round trip:** `save` then `show` gave back the exact input for seven members. They covered every status and weekday, prices from `0.00` to `1200.00`, discounts of `0%` and `100%`, and class times `00:00` and `23:59`. Join dates ranged from year 1 to 9999, including some before 1970.
- **Spec example:** saving the `ana` line gives the same data as the JSON in `SPEC.md`. `show` on that JSON, with its different whitespace, prints the original line.
- **File format:** every value except the name is saved as a plain integer.
- **Empty input:** this saves an empty `members` list, and `show` then prints nothing.

The spec pins down every code and unit, so I didn't have to guess at anything the other program might do differently. The one limit I know of is that a join date in year `0000` won't work, because Python's dates start at year 1.

I removed my temporary test script, so `gym.py` is the only file I added.
