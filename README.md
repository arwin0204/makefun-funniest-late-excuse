# makefun-funniest-late-excuse

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/arwin0204/makefun-funniest-late-excuse/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/arwin0204/makefun-funniest-late-excuse/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Entry for **Funniest Late Excuse: One Sentence, Judged** — a program that
writes the funniest one-sentence excuse for walking into a meeting late to
`/output/entry.txt` (1–199 characters, one sentence).

The excuse:

> Sorry I'm late — a flock of pigeons held a tribunal on my balcony, found
> me guilty of owning bread, and sentenced me to community service.

Why this line: it escalates lateness into something wildly improbable (a
pigeon tribunal), stays fresh (no traffic, no alarm, no oversleeping), lands
the whole joke in one tight sentence with the twist at the end, and uses
concrete detail in a natural spoken rhythm.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no network, no randomness, no input files. The program
validates the line against the gate (1–199 characters, exactly one sentence,
one line) before writing it, with no trailing newline so the file holds
exactly the sentence. See `STRATEGY.md` for why this line was chosen over
the alternatives.
