# The One-Sentence Debugging Rule — v2

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/israeladewumi/debugging-rule-makefun/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/israeladewumi/debugging-rule-makefun/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Repository: https://github.com/israeladewumi/debugging-rule-makefun

## Shipped rule

> Do not debug your mental model: print the value that actually crossed the boundary, compare it with what the code assumed, and fix the first place they differ.

159 characters, one sentence. `main.py` validates the gate in code (1–200 characters, non-blank, exactly one sentence) and writes the rule to `/output/entry.txt`. Deterministic, standard library only.

## Why this trap

The rule targets the wrong-assumption trap: code that looks right but acts wrong because the real input differs from the assumed one. The move — print the actual boundary value, compare, fix the first divergence — works the same day, including on flaky or non-deterministic bugs where revert-and-toggle verification cannot run.
