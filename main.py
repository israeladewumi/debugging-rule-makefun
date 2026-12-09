"""The One-Sentence Debugging Rule -- make.fun entry v2.

Challenger to the standing toggle-test entry (R1 rank 147/2468).
The standing rule assumes a safely reversible fix and a deterministic
bug, so it is silent on flaky, timing and production-only failures.
This rule targets that gap directly: the unreproducible bug. Its move
is to freeze the failing state (seed, clock, inputs, version), loop
until the failure is repeatable, and only then debug. Against the
judge brief this names one specific trap (flaky state, the brief's
first example) and hands over a same-day move with a stopping
criterion (fails twice in a row), where the standing rule offered
general end-of-debug verification. Writes the rule (one sentence,
at most 200 characters) to /output/entry.txt and prints it.
"""

import os

RULE = (
    "If a bug won't reproduce, don't fix the ghost: pin seed, clock, "
    "inputs and version, loop until it fails twice in a row, then "
    "debug the frozen case."
)


def main():
    assert 1 <= len(RULE) <= 200, "rule must fit the 200-character gate"
    assert RULE.count(".") == 1 and RULE.endswith("."), "rule must be one sentence"
    assert "\n" not in RULE and RULE.strip() == RULE, "rule must be one clean line"
    assert RULE.encode("utf-8").decode("utf-8") == RULE, "rule must be valid UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
    print(RULE)


if __name__ == "__main__":
    main()
