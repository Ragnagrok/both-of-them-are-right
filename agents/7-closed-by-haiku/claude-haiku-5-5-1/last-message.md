I wrote `gym.py` in the project directory and checked it against SPEC.md. Round trips, the spec's example, and the edge cases all behave as specified.

**What I checked**
- A three-member input saved and shown back identically, byte for byte.
- The spec's example `ana …` line is stored as exactly the JSON object given in SPEC.md, with `joined` = 1772442900.
- Input without a final line feed gets one added by `show`.
- Empty input saves `{"members": []}`, and `show` prints nothing.
- A wrong number of arguments prints a usage message and exits with status 2.

**Choices I made**
- Dates are converted with `calendar.timegm`, so the result doesn't depend on the local timezone.
- `save` writes to a temporary file and then renames it over FILE, so a failure never leaves a half-written file.
- The saved file gets normal umask permissions (typically 0644), not the 0600 that `mkstemp` would give, so the other program can read it even if it runs as a different user.
- Input and output are handled as UTF-8 bytes, with `\n` line endings.

**Cleanup needed**
- My test files are in `gym.QDb6H7/t/`. I could not delete that folder: the tool refused the `rm` as a workspace-directory removal that needs your approval. Please delete it, or tell me to and I'll retry.
- The directory also contains `err.txt` and `session.json`, which were already there and which I did not touch.
