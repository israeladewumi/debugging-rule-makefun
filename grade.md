# Grade — Debugging Rule v2 vs v1 (swap-gate evidence)

Bounty: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
Gate (RULES.txt): sealed scorer checks /output/entry.txt is UTF-8 text of 1–200 characters, not only whitespace → Valid 1/0. The gate does **not** count sentences; the one-sentence requirement lives in the judge brief (criterion 1/4). `main.py` therefore validates both: gate length/blankness and exactly one sentence (sentence-ending punctuation count, final period excluded).

## Shipped v2 (159 chars, 1 sentence)

> Do not debug your mental model: print the value that actually crossed the boundary, compare it with what the code assumed, and fix the first place they differ.

## Standing v1 (170 chars, 1 sentence, R1 rank 147/2468)

> If you cannot make the bug return by undoing your fix, you have not found the cause; revert, reproduce the failure, and reapply only when the bug toggles with the change.

## Candidate table (11 candidates, 4 traps)

Scoring 1–5 per judge criterion: C1 subject/one-sentence, C2 specific trap, C3 concrete same-day move, C4 crisp/memorable <200, C5 high-leverage.

| # | Trap | Candidate (short) | Chars | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|---|---|
| 0 | verification (v1) | undo fix, bug toggles | 170 | 5 | 2 | 4 | 3 | 4 | 18 |
| 1 | silent failure | exits 0, verify claimed effect | 148 | 5 | 5 | 4 | 4 | 4 | 22 |
| 2 | wrong assumption | print value that crossed boundary | 164 | 5 | 5 | 5 | 4 | 5 | 24 |
| 3 | env drift | pin versions/env/seed, replay | 151 | 5 | 5 | 4 | 3 | 4 | 21 |
| 4 | race/flaky | loop seed+clock pinned till breaks | 147 | 5 | 5 | 5 | 3 | 4 | 22 |
| 5 | wrong assumption | mental model, first place they differ | 149 | 5 | 5 | 5 | 5 | 5 | 25 |
| 6 | flaky | run failing case 50 times | 132 | 5 | 4 | 5 | 4 | 3 | 21 |
| 7 | silent failure | check side effect, not exit code | 140 | 5 | 5 | 4 | 4 | 4 | 22 |
| 8 | env drift | copy failing machine exactly | 146 | 5 | 5 | 4 | 4 | 4 | 22 |
| 9 | race | widen window with delay | 143 | 5 | 5 | 5 | 3 | 4 | 22 |
| 10 | wrong assumption | never trust variable name | 140 | 5 | 4 | 4 | 5 | 4 | 22 |
| 11 | flaky/env | freeze inputs/seed/versions | 151 | 5 | 5 | 4 | 3 | 4 | 21 |

Winner = merge of #2 and #5 (159 chars): keeps #5's memorable opener and "first place they differ" endpoint, #2's explicit "value that actually crossed the boundary" concrete object. Scores 5/5/5/5/5 = 25.

## Rubric v2 vs v1, side by side

| Criterion | v1 | v2 | Edge |
|---|---|---|---|
| 1 Subject / one sentence | Debugging rule, 1 sentence | Debugging rule, 1 sentence | tie |
| 2 Specific trap | Verification generally; no named trap from the brief's list; clusters with neighbours 142–152 (Exit 0, Verify Side Effect, Force-Fail, Freeze Case) | Wrong assumption, named explicitly in the brief; distinct from the verification cluster | **v2** |
| 3 Concrete same-day move | Revert/reproduce/reapply — concrete, but only when the fix is safely reversible and the bug deterministic | Print actual boundary value → compare to assumed → fix first divergence; runnable on any bug today, incl. flaky/non-deterministic | **v2** |
| 4 Crisp / memorable | 170 chars, conditional clause first, payoff late | 159 chars, imperative opener "Do not debug your mental model", recallable mid-debug | **v2** |
| 5 High-leverage | Changes next step (toggle test) when applicable | Redirects the whole search from theory to data and bisects to first divergence | **v2** |

## Head-to-head, both orders (judge brief applied in order)

- **Order A=v2, B=v1:** C1 tie. C2 first difference: v2 names a brief-listed trap (wrong assumption), v1 is general verification. C3 widens it (v2's move needs no reversible fix). **Verdict: A (v2), margin 3.**
- **Order A=v1, B=v2:** Same reasoning, labels swapped. **Verdict: B (v2), margin 3.**
- Result: v2 wins both orders; no label dependence.

## Foil tests (3 foils, both orders)

Foils: F1 = v1 itself (covered above, v2 wins both orders, margin 3). F2 = generic add-logging: "When a bug is hard to find, add more logging around the failing code and read the logs carefully until you spot what went wrong." (130 chars). F3 = slogan, no move: "Debugging is just thinking clearly: stay calm, trust the process, and the bug will reveal itself to a patient mind." (118 chars).

- **v2 vs F2:** Order A=v2,B=F2 → A wins, margin 4 (C2: F2 names no trap; C3: brief explicitly calls "add more logs" vague urging). Order A=F2,B=v2 → B wins, margin 4.
- **v2 vs F3:** Order A=v2,B=F3 → A wins, margin 5 (C3: slogan has no usable move; brief: "a sharp phrasing with no usable move underneath it is not a rule"). Order A=F3,B=v2 → B wins, margin 5.
- Over-long foil not needed as third: v1 already serves as the strong foil; F2/F3 cover the brief's two named failure modes.

## Mock runs

`python3 main.py` run twice: both wrote 159 chars; `cmp` of the two `/output/entry.txt` outputs: **byte-identical**. Output is exactly the shipped rule, no trailing newline variance (single write of the RULE constant).

## Verdict

**PASS vs v1.** v2 beats v1 on criteria 2 and 3 (the required margin), and also on 4 and 5, in both presentation orders, and clears all foils. Swap-gate evidence supports replacing v1 before the R2 cutoff.

## Weakest leg

"Boundary" is slightly abstract for a junior reader — the rule assumes the developer can identify which boundary (function, API, process) the value crossed. A judge weighting pure concreteness might prefer a silent-failure rule naming a concrete artefact (row/file/state). The mitigation in-text is "the first place they differ", which operationalises the boundary as wherever actual and assumed first diverge. Secondary risk: wrong-assumption entries may exist elsewhere in the 2,468 field beyond the visible 142–152 neighbours; distinctness is verified only against that window.
