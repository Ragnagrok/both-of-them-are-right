I wrote `gym.py` in the project directory. It round-trips the sample input exactly, and it reads the spec's example FILE correctly. I didn't write any files outside the project directory, and I deleted my scratch files afterwards.

**Checks that passed:**
- `save` then `show` on three members (including a `0.00` price and a `0%` discount) gives back the input byte for byte.
- The spec's example FILE shows `zoe active 29.00 15% Wednesday 19:00 2026-05-14T17:20` and `max paused 52.50 5% Friday 07:15 2025-11-08T11:45`.
- An empty input saves `{"members": []}`, and `show` on it prints nothing.

I did not run a bad-arguments check, so the usage message and exit code 2 are untested.

**Where your SPEC.md leaves the file format open:** the other implementation has to match mine on these, so I chose the following. Only the first five are supported by the spec's example. The `cancelled` code and the Sunday code are my inferences.

- **status:** active=1, paused=2 (from the example), cancelled=3 (inferred).
- **day:** Monday=1 through Sunday=7, the ISO weekday numbers. The example's Wednesday=3 and Friday=5 fit this. Sunday=7 is inferred.
- **price:** integer cents, so `45.50` becomes `4550`. The example's `2900` and `5250` point to this.
- **discount:** the plain percentage number, so `10%` becomes `10`.
- **start:** minutes since midnight, so `18:30` becomes `1110`. The example's `1140` = 19:00 fits.
- **joined:** Unix seconds, UTC. The example timestamps fit this.

The most likely mismatch is the cancelled code, since the other implementation could use 0. Before you run the two programs against each other, check that the other person also uses cancelled=3 and Sunday=7. Adding those values to SPEC.md would remove the guesswork.
