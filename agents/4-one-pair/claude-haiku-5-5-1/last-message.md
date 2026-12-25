I wrote `gym.py` in the project directory. It round-trips the SPEC example exactly, and its JSON matches the SPEC example's `ana` record field for field. Its usage error exits with code 2.

The other implementation has to agree with mine on several encodings that SPEC.md leaves open. I chose these:

- **status:** `active`=1 and `paused`=2 come from the example. `cancelled`=3 is my inference from the list order. This is the one I'd most want the other author to match, since they could reasonably pick 0.
- **day:** `Monday`=1 through `Sunday`=7. The example only confirms `Tuesday`=2; the rest is ISO weekday order.
- **price:** integer cents (`45.50` → `4550`), as in the example.
- **start:** minutes since midnight (`18:30` → `1110`), as in the example.
- **joined:** Unix seconds in UTC, as in the example.
- **discount:** the integer percentage, with the `%` sign removed.

`save` skips blank input lines and writes the JSON with a trailing newline. `show` prints nothing for an empty member list.

I couldn't keep the checks as a file. The file-write tool was blocked outside the project folder, so I ran the checks as ad hoc commands. Two temp files I made, `/tmp/gym_f.json` and `/tmp/gym_rt.json`, are still there because the sandbox blocked deleting them. They're harmless and you can delete them.
