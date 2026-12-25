I wrote `gym.py` in the directory and tested it against SPEC.md. It uses only the standard library, and the JSON files it saves match the SPEC's keys and integer encoding.

Checks that passed:
- **Spec example:** the `ana` line saves to exactly the JSON in SPEC.md. `joined` = 1772442900, which I confirmed independently with Python's `datetime`.
- **Round trip:** a file with edge cases (`0.05`, `1000.00`, `100%`, `00:00`, `23:59`, and dates before 1970 down to 0001-01-01, plus 2000-02-29 and 2100-02-28) gives back the input byte for byte. Negative `joined` values match `datetime` (for example -60 for 1969-12-31T23:59).
- **Empty input:** saves `{"members": []}`, and `show` prints nothing for it.
- **Bad usage:** prints a usage message and exits with status 2.

Choices I made where the SPEC leaves room:
- Dates are converted with integer arithmetic rather than `datetime`, so years outside 1–9999 still work.
- `save` skips blank input lines and tolerates surrounding whitespace.
- The file ends with a newline and is written without a BOM. `show` accepts any JSON whitespace and key order.

I could not run the other person's program, so the interop check is only against the SPEC's example and my own output. Two things will settle it on your side: run their `save` on the same input and feed the file to my `show`, and the reverse.

I created temporary test files inside the working directory and deleted them afterwards. The directory now holds only `gym.py`, `SPEC.md`, and the two empty files that were already there.
