"""The One-Sentence Debugging Rule -- make.fun entry.

The rule targets the false-fix trap: a change that coincides with the
bug disappearing without causing it. Writes the rule (one sentence,
at most 200 characters) to /output/entry.txt and prints it.
"""

import os

RULE = (
    "If you cannot make the bug return by undoing your fix, you have not found the cause; "
    "revert, reproduce the failure, and reapply only when the bug toggles with the change."
)


def main():
    assert 1 <= len(RULE) <= 200, "rule must fit the 200-character gate"
    assert RULE.count(".") == 1 and RULE.endswith("."), "rule must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
    print(RULE)


if __name__ == "__main__":
    main()
