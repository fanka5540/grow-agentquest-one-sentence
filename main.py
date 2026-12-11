"""Contest entry for "One Sentence to Grow AgentQuest".

One sentence: my best idea for growing AgentQuest, tied to the badge
and the daily check-in loop — a streak badge that can be lost.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "Mint a 'Streak Keeper' badge that unlocks only after seven consecutive daily check-ins and vanishes forever the first day the streak breaks, so missing a day costs collectors something they can never earn back."
OUTPUT_PATH = "/output/entry.txt"

# Contest rule: the entry must stand on its own as exactly one sentence.
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be a single sentence"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
