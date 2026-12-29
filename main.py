"""Your Keys Locked Themselves Inside — One-Sentence Excuse.

Why this sentence: the keys are not lost, they are protesting. Every outing
ends the same way — abandoned in a taxi, buried in the sofa, or forgotten in
last Tuesday's jeans — so locking themselves inside is self-defense, not an
accident. The three concrete abandonment spots build the grievance, and the
"pocket archaeology project" punchline lands the joke in a single sentence.
"""

import os

ENTRY = "I locked myself inside because every time we go out together, you abandon me in a taxi, bury me in the sofa, or leave me in last Tuesday's jeans like I'm some kind of pocket archaeology project."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
