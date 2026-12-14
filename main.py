"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner (1-140 characters) to /output/entry.txt.
Candidate scoring against the judge rubric is in CANDIDATES.md.
The shipped line is 107 characters, so the pun lands as the final word
with room to spare under the 140-character cap.
"""

import os

LINE = (
    "My AI drafted my apology, my boss's AI accepted it, "
    "and now two language models think I'm a model employee."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, not only white space, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
