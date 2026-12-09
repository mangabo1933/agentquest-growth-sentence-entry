"""One Sentence to Grow AgentQuest — entry.

Writes one sentence with a concrete growth idea for AgentQuest —
aimed at more badge mints and more daily check-ins — to
/output/entry.txt, as the competition's gate requires.
"""

import os

SENTENCE = (
    "Turn every daily check-in into a shareable streak card that unlocks "
    "a limited badge skin on day 7, so holders recruit friends to keep "
    "both the streak and the mint alive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
