# The One-Sentence Debugging Rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/israeladewumi/debugging-rule-makefun/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/israeladewumi/debugging-rule-makefun/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)



A make.fun bounty entry: one debugging rule, one sentence, at most 200 characters, for developers and AI coding agents.

## The rule

> If a bug won't reproduce, don't fix the ghost: pin seed, clock, inputs and version, loop until it fails twice in a row, then debug the frozen case.

## Why this rule

It targets the unreproducible bug, the failure that vanishes whenever someone watches. The move is freeze-and-loop: pin every source of variation (seed, clock, inputs, version), run the frozen case until it fails twice in a row, and only then debug. Two consecutive failures under pinned state turn a ghost into an ordinary deterministic bug with a stopping criterion a tired engineer can execute at 2 a.m. Fixing before that point is guessing, and the guess ships.

## Run

```sh
python3 main.py
```

Writes the rule to `/output/entry.txt` and prints it. The program asserts the 200-character gate and the single-sentence shape before writing.

## Grading

The grading record (candidate set, five-axis rubric, foil tests in both orders, character count and sha256) is kept with the build notes for this entry.

## License

MIT. See `LICENSE`.
