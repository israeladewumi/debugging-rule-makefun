"""One-sentence debugging rule entry (v2 improvement)."""

RULE = (
    "Do not debug your mental model: print the value that actually "
    "crossed the boundary, compare it with what the code assumed, "
    "and fix the first place they differ."
)

MAX_CHARS = 200


def count_sentences(text):
    """Count sentence-ending punctuation outside the final period."""
    body = text.strip()
    if body.endswith("."):
        body = body[:-1]
    return 1 + sum(body.count(mark) for mark in ".!?")


def validate(text):
    """Check the sealed gate plus the brief's one-sentence rule."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    if count_sentences(text) != 1:
        return False
    return True


def main():
    import os

    assert validate(RULE), "rule fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RULE)
    print(f"wrote {len(RULE)} chars, 1 sentence")


if __name__ == "__main__":
    main()
