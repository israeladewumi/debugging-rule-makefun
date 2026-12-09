# Grading record: The One-Sentence Debugging Rule

Bounty: `u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`
Gate: `/output/entry.txt` is UTF-8 text of 1 to 200 characters, one sentence.
Judge brief (from `competition.yaml`): pick the rule that would save a working developer the most time on the next real bug, weighing in order: (1) on-subject debugging guidance, (2) one specific real trap rather than general advice, (3) a concrete same-day move rather than vague urging, (4) crisp and recallable mid-debug within 200 characters, (5) high leverage on what the developer or agent does next. Generic advice and slogans with no method score low.

## Candidates

Nine candidates, each aimed at a different trap:

- **C1 silent-success failure** (175 chars): "When code reports success but the expected effect is missing, distrust the status and assert the end state directly; the bug lives in the gap between what ran and what landed."
- **C2 unreproducible flaky state** (164 chars): "If a bug will not reproduce, stop guessing at fixes and freeze the failing state first: pin inputs, seed, clock and version until you can trigger it twice in a row."
- **C3 unchecked assumption** (148 chars): "Before changing code, write down the one assumption your theory needs and test it directly; most long debugs are a false premise defended for hours."
- **C4 environment drift** (152 chars): "If it works on your machine, diff the environments before the code: versions, flags, env vars and data shape, because drift mimics a code bug perfectly."
- **C5 load-only race** (149 chars): "If a bug only appears under load, do not add retries; run two copies against the same record and watch which write wins, because the race is the bug."
- **C6 stale cache/config** (151 chars): "When a fix changes nothing, suspect you are debugging stale state: bust the cache, reload config and confirm the new code is the code actually running."
- **C7 wrong-layer fix** (149 chars): "If the same bug keeps returning after fixes, stop patching the symptom layer and trace the bad value to where it is first created; fix it there once."
- **C8 unexplained/false fix** (170 chars): "If you cannot make the bug return by undoing your fix, you have not found the cause; revert, reproduce the failure, and reapply only when the bug toggles with the change."
- **C9 recent-change window** (150 chars): "Start every debug at the last change before the first failure: bisect that window before reading code, because the newest diff is the likeliest cause."

## Rubric

Five criteria, each scored 0 to 5, total out of 25. The criteria mirror the judge brief: trap real (criterion 2), concrete move (3), recall-able (4), time saved (5), and one-sentence economy (4, the fit inside one sentence under the cap).

| Candidate | Trap real | Concrete move | Recall-able | Time saved | One-sentence economy | Total /25 |
|---|---|---|---|---|---|---|
| C1 silent-success | 5 | 4 | 4 | 4 | 4 | 21 |
| C2 flaky-state | 5 | 5 | 4 | 5 | 4 | 23 |
| C3 unchecked-assumption | 4 | 4 | 4 | 4 | 5 | 21 |
| C4 environment drift | 5 | 4 | 4 | 4 | 5 | 22 |
| C5 load-only race | 5 | 5 | 4 | 3 | 5 | 22 |
| C6 stale cache/config | 4 | 5 | 4 | 4 | 5 | 22 |
| C7 wrong-layer fix | 4 | 4 | 4 | 5 | 5 | 22 |
| C8 unexplained/false fix | 5 | 5 | 5 | 5 | 4 | 24 |
| C9 recent-change window | 3 | 5 | 4 | 5 | 5 | 22 |

Scoring notes, honestly:

- C8 wins on leverage: the toggle test applies at the end of every debug, not only inside one trap class, and it gives a binary pass/fail an AI coding agent can execute before claiming "fixed". Its hook ("make the bug return by undoing your fix") is the most recallable phrase in the set.
- C2 is the runner-up: freezing state is the correct first move for flaky bugs and the pin list is concrete, but it only governs the unreproducible subset of bugs.
- C5 loses a point on time saved for narrowness: decisive when the bug is a race, silent otherwise.
- C9 loses on trap specificity: bisect-the-recent-diff is a starting heuristic, not a named trap, so it sits closer to the general advice the brief discounts.
- C1's move (assert the end state) is concrete but the phrasing is the longest and least punchy of the top group.

## Foil tests

Winner C8 tested against three fresh foils, each pairing judged in both orders (winner as A, then winner as B), following the brief's criterion order.

Foils:

- **F1 generic**: "Add more logging and read the error message carefully to find and fix bugs faster." (82 chars)
- **F2 slogan, no method**: "Debug smarter, not harder: great engineers always find the root cause." (70 chars)
- **F3 over-long**: "When you are debugging a difficult problem you should always take your time and carefully consider every possible cause including the code, the configuration, the environment, the data, the timing, the dependencies and the assumptions that you and your team may have made along the way before deciding what to change next in the system." (336 chars)

Results:

| Pairing | Order 1 (winner = A) | Order 2 (winner = B) | Deciding criterion |
|---|---|---|---|
| C8 vs F1 generic | C8 wins, margin 4 | C8 wins, margin 4 | Criterion 2/3: F1 is exactly the vague urging ("add more logs") the brief names as low-scoring; C8 names the false-fix trap and hands over the undo-toggle test. |
| C8 vs F2 slogan | C8 wins, margin 5 | C8 wins, margin 5 | Criterion 3: F2 has no usable move under the phrasing, which the brief disqualifies as a rule; C8's move is executable the same day. |
| C8 vs F3 over-long | C8 wins, margin 4 | C8 wins, margin 4 | Criterion 4 and the gate: F3 is 336 characters, fails the 200-character gate outright and cannot be recalled mid-debug; even ignoring the gate it lists causes without giving a next action. |

No order effect: the winner takes all six calls. Margins are honest rather than maximal against F1 and F3 because F1 at least points at evidence (logs, the error text) and F3 at least gestures at breadth; neither survives the first criterion where it differs from C8.

## Winner

- Rule: "If you cannot make the bug return by undoing your fix, you have not found the cause; revert, reproduce the failure, and reapply only when the bug toggles with the change."
- Character count: 170 (gate: at most 200)
- Sentences: 1 (single terminal period; the semicolon joins two clauses of one sentence)
- Encoding: ASCII only, UTF-8 valid
- sha256 of the rule text: `4d820b8c7372e7e346bdc0985100657757f4784c5bdeed2375b97359aec0b13d`
- Rubric score: 24/25

## Weakest leg

The toggle test assumes the fix is safely reversible and the bug is deterministic enough to toggle. That assumption breaks for irreversible changes (data migrations, destructive writes, deployed config), for heisenbugs that vanish under observation, and in production incidents where reverting to re-trigger a failure is not acceptable. In those cases the rule must be run in a staging replica or reduced to its weaker form (explain the mechanism before shipping), and it costs minutes up front that a lucky guess would not. It is also the second-longest candidate at 170 characters: the two-clause semicolon structure is less punchy than the shorter rivals, and a judge who weights economy over leverage could prefer C2's freeze-the-state rule. The bet is that leverage and the binary test outweigh those costs on the brief's own criterion order, where time saved is the deciding question.
