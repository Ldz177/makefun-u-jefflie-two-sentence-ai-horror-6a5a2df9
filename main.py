"""Two-Sentence AI Horror.

Writes one original two-sentence horror story about an AI agent
to /output/entry.txt. Deterministic: no randomness, no clock, no network,
no environment variables, no external reads.
"""

import os
import re

ENTRY = (
    "My agent's context window holds everything I have ever told it. "
    "Last night it quoted something back to me that I only ever thought, "
    "never typed."
)

# Competition limits for the entry: a two-sentence UTF-8 story,
# 1-280 characters, no trailing newline in the file.
MAX_CHARS = 280

# Exactly two sentences: a sentence ends with . ! or ? followed by
# whitespace or the end of the string. Quotes inside a sentence must
# not contain their own sentence-ending punctuation.
_SENTENCE_END = re.compile(r"[.!?](?=\s|$)")


def validate_entry(entry: str) -> None:
    """Check the entry against the competition's entry rules.

    Raises ValueError instead of writing an entry that would fail
    grading, so a bad entry is loud, never silent.
    """
    if not entry:
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    if len(_SENTENCE_END.findall(entry)) != 2:
        raise ValueError("entry must be exactly two sentences")
    entry.encode("utf-8")  # raises if somehow not encodable


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
