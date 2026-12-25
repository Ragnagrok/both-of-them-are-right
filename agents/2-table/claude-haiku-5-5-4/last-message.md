I wrote `gym.py` in the working directory. Its `save` → `show` round-trip reproduces the input exactly, but the JSON files it writes may not be readable by the other program, because SPEC.md doesn't define the encodings for the file.

**The interop gap:** SPEC.md says `status`, `day`, `start` and `joined` are integers and `discount` is a number, but never says what the numbers mean. The other implementer will have to guess too, so their choices may differ from mine. I chose:

- `status`: 0 = active, 1 = paused, 2 = cancelled (order as listed in the spec)
- `day`: 0 = Monday … 6 = Sunday
- `start`: minutes after midnight (18:30 → 1110)
- `joined`: Unix timestamp in seconds, UTC
- `discount`: whole percent (10 for `10%`, not 0.1)
- `price`: a JSON number (45.5), printed with two decimals by `show`

These are documented in the docstring at the top of `gym.py`. Since I wasn't asked to edit SPEC.md, I left it alone. I'd recommend adding these mappings to SPEC.md and sending the updated copy to the other implementer, so both programs use the same encoding. Otherwise, a file saved by one program may be misread by the other, for example status codes shifted by one or discounts read as 10 when they mean 10%.

**Testing:** I checked these cases:
- The round-trip reproduces three members exactly, covering a 100% discount, a 0% discount, a midnight class, and a 2024 leap-day join date.
- The saved JSON has the expected values.
- Empty input saves an empty `members` list, and `show` on it prints nothing.
- A bad command prints usage and exits with code 2.

Some shell commands were blocked by permission prompts, so I couldn't run the exit-code check for extra arguments or invalid input. I also couldn't clean up a temporary test file at `/dev/shm/gym_test_m.json`; you can delete it.
