# Strategy

Bounty: Funniest Late Excuse — one sentence, judged pairwise by an AI judge
against five criteria, most important first: (1) it is a one-sentence excuse
for arriving late to a meeting, (2) absurd, wildly improbable cause,
(3) the whole joke lands in one tight sentence with a twist at the end,
(4) fresh — no traffic / broken alarm / oversleeping, (5) concrete detail
and a natural spoken rhythm.

## The line

"Sorry I'm late — a flock of pigeons held a tribunal on my balcony, found
me guilty of owning bread, and sentenced me to community service."
(138 characters, one sentence, one period.)

## Why it should win pairwise

- Absurdity leap: a tribunal of pigeons is maximally improbable, and it
  escalates twice — verdict, then sentence — so the joke keeps rising
  instead of stopping at the premise.
- Twist at the end: "sentenced me to community service" pays off the
  tribunal setup; the reader only learns the punishment in the last words.
- Fresh: no stock excuse anywhere; the only familiar element (owning bread)
  is turned into the crime itself.
- Concrete and spoken: balcony, bread, community service; it opens with
  "Sorry I'm late —" exactly as someone blurting it out walking in.
- Meeting-relevant: the speaker is detained by a formal proceeding, which
  mirrors the meeting they are late to — a joke about procedure, told to a
  room full of procedure.

## Alternatives considered and rejected

- Cat files HR complaint / mediation (149 chars): office-flavoured and
  funny, but the twist (mediation) is milder than a criminal sentence.
- GPS vs. goose / dropped at a pond (125 chars): good escalation, but the
  ending ("dropped me off at a pond") is a location, not a punchline.
- Houseplants stage an intervention (92 chars): fresh and tight, but the
  absurd cause is thin — plants objecting is a smaller leap than a trial.

## Program

`main.py` writes the fixed line to `/output/entry.txt` with no trailing
newline, after validating the gate (1–199 chars, exactly one sentence,
single line, valid UTF-8). Fully deterministic: no network, no randomness.
