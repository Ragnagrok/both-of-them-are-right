I wrote `gym.py` in the project directory. It passes a round trip: `save` then `show` gives back the exact input, and it decodes the SPEC example correctly. The other programmer will need the same encoding to read your files, and SPEC.md doesn't pin some of it down. I chose these, so tell them to match:

- **status**: `active`=1, `paused`=2 (both from the example), `cancelled`=3. This is a guess. The spec doesn't say what cancelled maps to.
- **price**: integer cents, so `45.50` → `4550`. The example forces this.
- **discount**: the plain percentage, `10%` → `10`.
- **day**: ISO weekday, `Monday`=1 through `Sunday`=7. The example's `Tuesday`=2 and `Friday`=5 fit this.
- **start**: minutes since midnight, `18:30` → `1110`.
- **joined**: Unix seconds, UTC. I checked that the example's `1772442900` is `2026-03-02T09:15` UTC.

The file is `{"members": [...]}` with the keys from the spec table, and the output has a trailing newline. `show` also accepts numbers written as floats (for example `4550.0`), which the other program might produce.

The cancelled code is the one most likely to differ. If the other program uses `0` or something else, your files won't read correctly on their side. Agree on that value before you exchange files.

I ran the checks with a temporary script that I deleted afterwards. The directory still contains only the original files plus `gym.py`. I also tested the bad-usage path: it prints the usage line and exits with status 2.
