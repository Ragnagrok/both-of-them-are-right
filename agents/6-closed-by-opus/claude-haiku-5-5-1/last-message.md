I wrote `gym.py` in the project directory and checked it against SPEC.md. It works for the spec example and the edge cases I tried.

**What I verified**
- The spec example saves to exactly the JSON in SPEC.md, with `joined` = 1772442900.
- `save` then `show` returns the input byte for byte, including the boundary values (`0.00`, `100.00`, `0%`, `100%`, `00:00`, `23:59`, and dates before 1970 and in year 1).
- Date conversion matches Python's `datetime` across 50,000 random timestamps, including pre-1970 values.
- Empty input saves `{"members": []}` and `show` prints nothing for it.
- A bad command prints usage and exits with status 2.

**Choices I made that the other implementation may not**
- Dates use an integer calendar algorithm rather than `datetime`, so years outside 1–9999 still work.
- Prices and times are parsed with integer arithmetic, not floats.
- `save` skips blank input lines and ignores a trailing `\r`.
- The JSON file ends with a newline and has no BOM. Key order matches the spec's table.

I could not create a test script in the scratchpad, and compound shell commands were blocked, so the checks ran through inline Python. I did not add any test files to the project directory; the sample outputs are in `/tmp/gymcheck*.json`.
