I wrote `gym.py` in the working directory. Its save and show round trip gives back the input exactly, and it handles empty input and bad arguments.

**The interop risk:** SPEC.md says only "FILE is JSON" and does not define the structure. Your copy and the other person's copy will only read each other's files if they choose the same layout. I chose a JSON array with one string per member, holding that member's exact text line:

```json
[
  "ana active 45.50 10% Tuesday 18:30 2026-03-02T09:15",
  "bo paused 30.00 0% Monday 07:00 2025-12-31T23:59"
]
```

I picked this because it keeps values like `45.50` and `10%` exactly as written. A per-field object, or numeric prices, would change them. The other implementation is not visible to me, so I can't confirm they match. Before relying on cross-reading, send them this layout, or tell me theirs and I'll adapt `gym.py`.

**Checks run:**
- A three-member sample saved, shown, and compared with the input: identical.
- Empty input saves an empty array and shows nothing.
- An unknown command prints a usage line and exits with status 2.

I did not test against the other program, since I don't have it.
