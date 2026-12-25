`gym.py` is written and works, but the spec leaves two codes undefined, so agree them with the other author.

I checked that:
- The spec's sample input saves to the same JSON data as its example and shows back as the exact text.
- 20,000 random members come back unchanged, covering every status and day, discounts from 0% to 100%, and joined dates from 1950 to 2100. I saved and showed them under different timezone settings.
- An empty list of members works too.

I couldn't test against the other person's program. The example settles the other units: price in cents, discount as a whole percentage, start in minutes after midnight, joined in Unix seconds. It doesn't settle these:

- **Sunday:** the example only shows Tuesday = 2 and Friday = 5, so Sunday could be 7 or 0. Mine writes 7 and reads both. If the other program writes 7 but only accepts 0, or the reverse, it could fail on or misread my files.
- **`cancelled`:** the example only shows `active` = 1 and `paused` = 2. I used 3, the natural next number. If the other program uses anything else, mine will stop with an error on its cancelled members.

To close both gaps, add this line to `SPEC.md`: "Status codes: 1 active, 2 paused, 3 cancelled. Days: 1 Monday to 7 Sunday."
