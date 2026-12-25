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

FILE is JSON.
