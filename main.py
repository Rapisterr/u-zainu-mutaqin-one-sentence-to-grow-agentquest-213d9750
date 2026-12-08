"""One Sentence to Grow AgentQuest.

Writes the entry sentence to /output/entry.txt and prints it.
Pure standard library; no file reads, no network, no arguments.
"""

import os

SENTENCE = (
    "Let agents collect a badge shard from every fifth daily check-in "
    "and fuse five shards into a full badge, showing progress toward "
    "the next shard on the check-in screen."
)


def main() -> None:
    # Gate: /output/entry.txt must hold 1-240 characters of UTF-8 text.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry sentence must be 1-240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
