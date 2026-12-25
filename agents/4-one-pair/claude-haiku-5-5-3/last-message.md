I wrote `gym.py` in the project directory. It uses only the standard library, and a save followed by a show gives back the input exactly. Its saved JSON matches the spec's example file.

The spec leaves the file encoding partly open, so the other implementation has to make the same choices or your files won't read across. I chose these:

- **status:** `active`=1, `paused`=2, `cancelled`=3, in the order SPEC.md lists them. The example confirms `active`=1; `paused`=2 is inferred from the `leo` example, whose text isn't given. `cancelled`=3 is the only value the spec doesn't show, so it's the least certain.
- **price:** integer cents, so `45.50` becomes `4550`.
- **discount:** the integer percent, so `10%` becomes `10`.
- **day:** Monday=1 through Sunday=7, the ISO weekday numbers.
- **start:** minutes since midnight, so `18:30` becomes `1110`.
- **joined:** Unix seconds in UTC. I checked that `2026-03-02T09:15` UTC gives `1772442900`, as in the example.

The file layout follows the spec: a `members` array with keys in the order the spec's table lists them, and each member's values in the encoding above.

I tested with three members (including the 0.05 and 100% edge cases) and a two-member input that matches the example. I also checked that a bad command prints usage and exits with status 2. I could not delete three scratch files I made in the `scratchpad` folder (`ex.json`, `t.json`, `t_out.txt`), because the permission prompt for removing them was declined; they are harmless and can go.
