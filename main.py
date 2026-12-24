"""Entry program for the trader-cope one-liner bounty.

The deliverable is a single sentence, so the program is deliberately
small: it stores the sentence, sanity-checks its length, and drops it
into the output folder the grader reads.
"""

from pathlib import Path

SENTENCE = "I didn't buy the top, I just paid premium for the view everyone else got free."
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(SENTENCE) <= MAX_CHARS:
        raise ValueError(f"sentence length {len(SENTENCE)} outside 1..{MAX_CHARS}")
    if SENTENCE.count("\n"):
        raise ValueError("the entry has to stay on one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
