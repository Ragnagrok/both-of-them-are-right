I wrote `gym.py` in the project directory. It passes my checks against the spec example, but one encoding is a guess that the other implementation has to match.

**What I checked**
- `save` on the spec's two-member input produces JSON identical to the spec's example.
- `save` followed by `show` returns the input byte-for-byte, including edge cases (`0.05`, `100%`, `1234.00`, midnight and 23:59 times).
- Wrong usage exits with code 2.

**The file encodings** (the spec's example pins most of these; I inferred the rest from it)
- `status`: active=1, paused=2, **cancelled=3**. Only 1 and 2 appear in the example, so 3 is my guess from the list order.
- `price`: integer cents (45.50 → 4550).
- `discount`: the whole percentage as an integer (10% → 10).
- `day`: ISO weekday, Monday=1 through Sunday=7.
- `start`: minutes since midnight (18:30 → 1110).
- `joined`: Unix timestamp in seconds, UTC. I checked the example's two values against this.

**Interop risk:** the other program has to agree with mine on these numbers. The only one I couldn't confirm is `cancelled`, which the other implementer could just as reasonably map to 0. If you want the two programs to exchange files safely, agree on that value with them before either of you relies on it. Changing it in `gym.py` is a one-line edit to `STATUSES`.

I did not write any test files into the project directory. My scratch test script was refused write access to `gymtest`, so I ran the checks inline.
