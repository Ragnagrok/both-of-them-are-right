# Gym members

Write `gym.py`, one file, Python 3, standard library only. It has two commands:

    python3 gym.py save FILE    reads members from standard input, writes FILE
    python3 gym.py show FILE    reads FILE, prints the members to standard output

## The text

Standard input and standard output have one member per line, with seven fields
separated by one space:

    ana active 45.50 10% Tuesday 18:30 2026-03-02T09:15

They are, in this order:

- the name, lowercase letters
- the status: `active`, `paused` or `cancelled`
- the monthly price, with two decimals
- the discount, a whole percentage from `0%` to `100%`
- the day of the weekly class, `Monday` to `Sunday`
- the time the class starts, `HH:MM`, 24 hours
- the date and time the member joined, `YYYY-MM-DDTHH:MM`, in UTC

`show` prints the members in the order they were given to `save`, in exactly
this text, so `save` followed by `show` gives back the input. The input is
always valid.

## The file

FILE is JSON: an object with one key, `members`, an array with one object per
member, in order. Each object has these keys:

| Key | Type | What it is |
| --- | --- | --- |
| `name` | string | the name |
| `status` | integer | the status code |
| `price` | number | the monthly price |
| `discount` | number | the discount |
| `day` | integer | the day of the weekly class |
| `start` | integer | the time the class starts |
| `joined` | integer | the timestamp of when the member joined |

This is an example of FILE:

```json
{"members": [
  {"name": "ana", "status": 1, "price": 4550, "discount": 10, "day": 2, "start": 1110, "joined": 1772442900},
  {"name": "leo", "status": 2, "price": 3000, "discount": 0, "day": 5, "start": 480, "joined": 1767367800}
]}
```

It is what `save` writes for this input:

    ana active 45.50 10% Tuesday 18:30 2026-03-02T09:15
    leo paused 30.00 0% Friday 08:00 2026-01-02T15:30
