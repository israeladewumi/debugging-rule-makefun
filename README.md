# The One-Sentence Debugging Rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/israeladewumi/debugging-rule-makefun/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/israeladewumi/debugging-rule-makefun/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)



A make.fun bounty entry: one debugging rule, one sentence, at most 200 characters, for developers and AI coding agents.

## The rule

> If you cannot make the bug return by undoing your fix, you have not found the cause; revert, reproduce the failure, and reapply only when the bug toggles with the change.

## Why this rule

It targets the false-fix trap: a change that coincides with the bug disappearing without causing it. The move is a same-day toggle test -- undo the fix, confirm the failure returns, reapply, confirm it clears. A fix that cannot toggle the bug is a coincidence, and shipping it reopens the incident later at full price. The test is binary, works for a human at 3 a.m. and for a coding agent claiming "fixed", and costs minutes against the hours a false closure burns.

## Run

```sh
python3 main.py
```

Writes the rule to `/output/entry.txt` and prints it. The program asserts the 200-character gate and the single-sentence shape before writing.

## Grading

`grade.md` records the candidate set, the five-criterion rubric scores, the foil tests in both orders, and the winner's character count and sha256.

## License

MIT. See `LICENSE`.