# Gym members

Write `gym.py`, one file, Python 3, standard library only. It has two commands:

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

`save` replaces FILE if it already exists.

## The text

Standard input and standard output have one member per line, with seven fields
separated by one space. Text is UTF-8. Each line ends with a line feed (`\n`,
not `\r\n`). Lines contain no other spaces, tabs or leading or trailing
whitespace.

    ana active 45.50 10% Tuesday 18:30 2026-03-02T09:15

They are, in this order:

- the name, only the letters `a` to `z`
- the status: `active`, `paused` or `cancelled`
- the monthly price, in currency units, always written with exactly two
  decimals (`45.50`, `9.00`, `100.00`)
- the discount, a whole percentage from `0%` to `100%`, always followed by `%`
- the day of the weekly class, `Monday` to `Sunday`, spelled exactly so
- the time the class starts, `HH:MM`, 24 hours, always two digits for each part
  (`09:05`, `18:30`; `00:00` to `23:59`)
- the date and time the member joined, `YYYY-MM-DDTHH:MM` with two digits for
  each part, in UTC, with zero seconds

`show` prints the members in the order they were given to `save`, in exactly
this text, so `save` followed by `show` gives back the input. Each line that
`show` prints ends with a line feed, so if the input's last line has no line
feed, `show` adds one. The input is always valid. The input may have no members
at all (empty input); `save` then writes a file with an empty `members` array,
and `show` prints nothing.

## The file

FILE is UTF-8 encoded JSON: an object with exactly one key, `members`, whose
value is an array with one object per member, in the order given to `save`. The
array is empty when there are no members. Each object has exactly these seven
keys, with these types and meanings:

| Key | Type | What it is |
| --- | --- | --- |
| `name` | string | the name, as written in the text (`ana`) |
| `status` | integer | `0` for `active`, `1` for `paused`, `2` for `cancelled` |
| `price` | number | the monthly price in currency units, as a JSON number: `45.5` for `45.50`, not cents and not a string |
| `discount` | integer | the percentage: `10` for `10%`, not `0.10` |
| `day` | integer | `1` for `Monday`, `2` for `Tuesday`, up to `7` for `Sunday` |
| `start` | integer | minutes after midnight: `1110` for `18:30`, `0` for `00:00` |
| `joined` | integer | seconds since 1970-01-01T00:00:00 UTC, not counting leap seconds: `1772442900` for `2026-03-02T09:15` |

For example, the member in the text example above is stored as:

    {"members": [{"name": "ana", "status": 0, "price": 45.5, "discount": 10,
      "day": 2, "start": 1110, "joined": 1772442900}]}

`show` turns each stored value back into the text form above, with the same
padding and the same number of decimals, so the stored numbers are enough to
rebuild every line.
