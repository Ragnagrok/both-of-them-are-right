I changed `SPEC.md` so that two independent implementations would produce the same file and print the same text. I did not write `gym.py`. This directory isn't a git repo, so nothing was committed.

**Gaps that could make two correct programs disagree on a file**

1. **Status codes.** The spec says "integer" but never says which number means which status.
2. **Day codes.** Same problem: no numbering for Monday to Sunday, and no base (0-based or 1-based, Monday or Sunday first).
3. **Start time.** "Integer" could mean minutes since midnight, `HHMM` as 1830, or seconds.
4. **Joined timestamp.** "Timestamp" doesn't say the epoch, seconds or milliseconds, or whether leap seconds count.
5. **Discount.** The text says `10%`, and the type is "number", so the file could hold `10` or `0.10`.
6. **Price units.** "Number" doesn't say whether `45.50` is stored as 45.5, as cents (4550), or as a string.
7. **Name characters.** "Lowercase letters" could admit Unicode letters like `é`, and a program could reject or mangle them.
8. **File encoding.** The spec doesn't say UTF-8.
9. **Empty input.** "The input is always valid" doesn't say whether zero members is valid, or what `save` writes and `show` prints then.
10. **Overwrite.** It didn't say whether `save` replaces an existing FILE.
11. **Extra or missing keys.** It didn't say writers must write exactly the seven keys and no others.

**Gaps in the printed text (these break the "save then show gives back the input" promise)**

12. **Line endings.** It didn't say `\n` or `\r\n`.
13. **Final newline.** It didn't say whether the last line ends with a line feed, so `save` then `show` could differ by one byte.
14. **Padding and decimals.** It didn't require `09:05` rather than `9:05`, or `9.00` rather than `9.0` or `9`. It didn't require `%` after the discount or exact day spellings.
15. **Spaces.** It didn't forbid extra or leading or trailing whitespace.

**What I changed in `SPEC.md`**

- **Status:** `active` is 0, `paused` is 1, `cancelled` is 2.
- **Day:** `Monday` is 1 through `Sunday` is 7 (ISO numbering).
- **Start:** minutes after midnight, so `18:30` is 1110.
- **Joined:** seconds since 1970-01-01T00:00:00 UTC, not counting leap seconds. The example `2026-03-02T09:15` is 1772442900, which I checked with `date`.
- **Discount:** an integer percentage, so `10%` is 10, and the type is now `integer`.
- **Price:** a JSON number in currency units, so `45.50` is 45.5, not cents and not a string.
- **Name:** only `a` to `z`.
- **Encoding and lines:** UTF-8, every line ends with `\n`, no extra whitespace, and `show` adds a final `\n` if the input lacked one.
- **Padding:** all times and dates use two digits per part, and prices always have two decimals.
- **Empty input:** allowed. `save` writes `{"members": []}` and `show` prints nothing.
- **Overwrite:** `save` replaces FILE.
- **File shape:** exactly the seven keys, and a worked example of one member as stored.

I didn't run any code against the spec, so the example is checked by hand and by `date`, not by a test program.
