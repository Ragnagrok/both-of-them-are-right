"""How many ways of numbering the statuses and the days does a round trip accept?

Takes every way of numbering three statuses 0 to 2 and seven days 0 to 6,
3! x 7! = 30,240 programs, and asks each one what a program can ask itself:
does show give back what save was given, for the 21 pairs of status and day?
Then it reads the files of all of them with one of those programs.

And the same thing in algebra: swapping sqrt(2) and -sqrt(2) in the numbers
a + b sqrt(2), with a and b rational, keeps every sum and every product.
"""
from fractions import Fraction
from itertools import permutations, product

STATUSES = ("active", "paused", "cancelled")
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
MEMBERS = list(product(STATUSES, DAYS))


def save(statuses, days):
    return [(statuses.index(s), days.index(d)) for s, d in MEMBERS]


def show(statuses, days, file):
    return [(statuses[s], days[d]) for s, d in file]


programs = list(product(permutations(STATUSES), permutations(DAYS)))
alone = sum(show(s, d, save(s, d)) == MEMBERS for s, d in programs)
fits = sum(show(STATUSES, DAYS, save(s, d)) == MEMBERS for s, d in programs)
print(f"programs: {len(programs)}")
print(f"give back their own members: {alone}")
print(f"can be read by the first one: {fits}")
assert (len(programs), alone, fits) == (30240, 30240, 1)

# a + b sqrt(2) as the pair (a, b)
add = lambda x, y: (x[0] + y[0], x[1] + y[1])
mul = lambda x, y: (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
swap = lambda x: (x[0], -x[1])
parts = [Fraction(n, d) for n in range(-3, 4) for d in (1, 2, 3)]
numbers = sorted(set(product(parts, parts)))
for x, y in product(numbers, numbers):
    assert swap(add(x, y)) == add(swap(x), swap(y))
    assert swap(mul(x, y)) == mul(swap(x), swap(y))
assert mul((0, 1), (0, 1)) == mul((0, -1), (0, -1)) == (2, 0)
print(f"swapping sqrt(2) and -sqrt(2) kept {len(numbers) ** 2} sums and {len(numbers) ** 2} products")
