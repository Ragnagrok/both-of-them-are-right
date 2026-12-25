# Both of them are right

The experiment behind the article *Los dos tienen razón*
([español](https://blog.ragnagrok.com/es/2026-12-25-los-dos-tienen-razon),
[English](https://blog.ragnagrok.com/en/2026-12-25-los-dos-tienen-razon)).

Two programs written from the same document can each pass every test of their own
and not be able to read each other's files. This repo measures how often, with 48
programs that agents wrote from seven versions of the same document.

`./check.sh` runs every program on every other's files and compares with
[results/](results). It needs Python 3, runs no agent, and takes a few seconds.

| File | What it is |
| --- | --- |
| [specs/](specs) | the seven documents; they differ only in what they say about the file |
| [PROMPT.md](PROMPT.md), [run.sh](run.sh) | the request, and how each agent ran |
| [ASK.md](ASK.md), [ask.sh](ask.sh), [asked/](asked) | the request to close `2-table`, and what the two agents answered |
| [agents/](agents) | each agent's program, last message, turns, seconds and cost |
| [cross.py](cross.py) | who can read whose files |
| [encodings.py](encodings.py) | 30,240 numberings that all pass their own round trip |

## Results

On 2026-12-25, with Claude Opus 5.6 and Claude Haiku 5.5 in Claude Code, half
each. Every program reads back its own file. "Silent" is a reader that exits with
0 and prints members that are not the ones saved.

| Document | Programs | Pairs that fit | Error | Silent | One-member files, silent |
| --- | --- | --- | --- | --- | --- |
| `1-open`: "FILE is JSON" | 8 | 39 of 56 | 17 | 0 | 0 of 392 |
| `2-table`: keys and types | 8 | 22 of 56 | 26 | 8 | 146 of 392 |
| `3-file`: and an example file | 8 | 30 of 56 | 16 | 10 | 117 of 392 |
| `4-one-pair`: and the text of one of its members | 8 | 56 of 56 | 0 | 0 | 0 of 392 |
| `5-two-pairs`: and the text of both | 8 | 56 of 56 | 0 | 0 | 0 of 392 |
| `6-closed-by-opus` | 4 | 12 of 12 | 0 | 0 | 0 of 84 |
| `7-closed-by-haiku` | 4 | 12 of 12 | 0 | 0 | 0 of 84 |
| 6 with 7 | 4 and 4 | | | | 136 of 224, and none fits |

- **All 40 agents on the first five documents said, in their last message, that
  the document leaves encodings open.** That count is from reading the messages,
  not from a script.
- `4-one-pair` was meant to be `3-file`. Its example uses `ana`, whose text is
  further up in the document, so the example has both sides. `3-file` has people
  who appear nowhere else, and was added after.
- In `3-file`, with Monday as 0, both members have their class on the weekday
  they joined. That is an accident of the dates, and one agent followed it.

## Limits

The fields were chosen because they can be encoded in several ways. Eight programs
make 56 pairs, so the pairs are not independent, and one program that differs
moves many. The prompt says that someone else will read the files. Local paths
were removed from three of the last messages; nothing else in `agents/` was
changed.
