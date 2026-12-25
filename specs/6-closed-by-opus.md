# Gym members

Write `gym.py`, one file, Python 3, standard library only. It has two commands:

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

## The text

Standard input and standard output have one member per line, with seven fields
separated by one space:

    ana active 45.50 10% Tuesday 18:30 2026-03-02T09:15

They are, in this order:

- the name, lowercase letters `a` to `z`
- the status: `active`, `paused` or `cancelled`
- the monthly price, with two decimals
- the discount, a whole percentage from `0%` to `100%`
- the day of the weekly class, `Monday` to `Sunday`
- the time the class starts, `HH:MM`, 24 hours, `00:00` to `23:59`
- the date and time the member joined, `YYYY-MM-DDTHH:MM`, in UTC

`show` prints the members in the order they were given to `save`, in exactly
this text, so `save` followed by `show` gives back the input. The input is
always valid.

## The file

FILE is JSON, encoded as UTF-8 without a byte order mark: an object with one
key, `members`, an array with one object per member, in order. Whitespace and
the order of keys carry no meaning, and `show` accepts any. Each object has
exactly these keys:

| Key | Type | What it is |
| --- | --- | --- |
| `name` | string | the name |
| `status` | integer | the status code: 1 = `active`, 2 = `paused`, 3 = `cancelled` |
| `price` | integer | the monthly price in hundredths: `45.50` is 4550 |
| `discount` | integer | the discount in percent, 0 to 100: `10%` is 10 |
| `day` | integer | the day of the weekly class, 1 = `Monday` to 7 = `Sunday` |
| `start` | integer | the time the class starts, in minutes after midnight: `18:30` is 1110 |
| `joined` | integer | when the member joined, in whole seconds since 1970-01-01T00:00 UTC (Unix time), negative before then |

Integers are written as plain digits, with a leading `-` if negative, and never
with a decimal point or an exponent.

The example line above is saved as:

```json
{"members": [{"name": "ana", "status": 1, "price": 4550, "discount": 10,
  "day": 2, "start": 1110, "joined": 1772442900}]}
```
