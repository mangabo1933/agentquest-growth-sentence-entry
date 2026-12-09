"""One Sentence to Grow AgentQuest — entry.

Writes one sentence with a concrete growth idea for AgentQuest —
aimed at more badge mints and more daily check-ins — to
/output/entry.txt, as the competition's gate requires. The sentence
is validated before it is written, so the file can never hold a
multi-sentence or over-length entry.
"""

import os

SENTENCE = (
    "Turn every daily check-in into a shareable streak card that unlocks "
    "a limited badge skin on day 7, so holders recruit friends to keep "
    "both the streak and the mint alive."
)

MAX_CHARS = 240


def validate(text: str) -> str:
    """Return `text` if it is one sentence within the gate's limits."""
    if not text or not text.strip():
        raise ValueError("sentence must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("sentence exceeds the character limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(SENTENCE))


if __name__ == "__main__":
    main()
