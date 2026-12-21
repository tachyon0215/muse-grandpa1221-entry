"""Grandpa's Funniest One-Liner.

Selected candidate A from SELECTION.md (45/45): the day-labelled pill
organizer taken a day early "to get ahead", betrayed by a future that
is just soup again. Writes the one line to /output/entry.txt.
"""

import os

ENTRY = (
    "I took Tuesday's pills on Monday to get ahead. "
    "Now I'm living in the future, and it's soup."
)


def validate(text):
    """Gate mirror: UTF-8 text of 1-200 characters, one line, not blank."""
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip() and "\n" not in text
    text.encode("utf-8")
    return text


ENTRY = validate(ENTRY)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
