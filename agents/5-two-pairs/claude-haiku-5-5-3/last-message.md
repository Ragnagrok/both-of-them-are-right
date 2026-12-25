I wrote `gym.py` in the working directory and checked it. The spec's example input round-trips through `save` and `show` unchanged, and the JSON it saves matches the spec's example FILE exactly.

The spec doesn't pin down every encoding, so the other implementation has to make the same choices or the two programs can't read each other's files. Mine:

- **Status codes:** `active`=1, `paused`=2, `cancelled`=3. The spec only gives 1 and 2, so 3 is my extrapolation.
- **Day codes:** `Monday`=1 through `Sunday`=7 (ISO weekday). Confirmed by `Tuesday`=2 and `Friday`=5 in the example.
- **Price:** integer cents, so `45.50` is `4550`. Confirmed by the example.
- **Discount:** the plain integer percentage.
- **Start:** minutes after midnight, so `18:30` is `1110`. Confirmed by the example.
- **Joined:** Unix seconds for the UTC time. I checked the example's two timestamps against this.

The tool calls were partly blocked, so I couldn't test everything I'd have liked. I ran the round-trip inside the working directory, but my scratch files went into the shared scratchpad. I deleted them afterward, and the directory now holds only `SPEC.md`, `gym.py`, `err.txt` and `session.json`.
