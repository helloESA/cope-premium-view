"""One-Sentence Crypto Trader Cope of the Year — one line, 78 characters (cap 160).

Spoken by a trader five minutes after buying the exact top. Writes the line to /output/entry.txt.
"""

import os

# Entry text is fixed; the program only writes it out.

LINE = "I didn't buy the top, I just paid premium for the view everyone else got free."
assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE, "entry must stay one line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
