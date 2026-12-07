"""Cat's Name v3 — the entry line and its writer, for make.fun.

One sentence carries the whole entry: a name, the small true story
behind it, and a closing picture of the cat. Running this module
stores that sentence in the entry file. Standard library only.
"""

import os

SENTENCE = (
    "Seven, because I found him at 7:07 in the seventh space of the "
    "Seven-Eleven lot, and he still curls around a bag of cheese puffs "
    "on the passenger seat like it is treasure."
)
CEILING = 280
FIXED_PLACE = "/output/entry.txt"
PLACE_OVERRIDE = "CATS_ENTRY_PLACE"


def shape_problems(candidate):
    """Collect every way the candidate breaks the entry shape."""
    problems = []
    if not candidate.strip():
        problems.append("blank")
    if len(candidate) > CEILING:
        problems.append("too long")
    if "\n" in candidate or "\r" in candidate:
        problems.append("multi-line")
    if candidate.count(".") != 1 or not candidate.endswith("."):
        problems.append("not exactly one sentence")
    return problems


def target_place():
    """The entry file location; an env override exists for local runs."""
    return os.environ.get(PLACE_OVERRIDE, FIXED_PLACE)


def place_entry(path, sentence):
    """Make the folder when missing, then write sentence + newline."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(sentence + "\n")
    return path


def start():
    problems = shape_problems(SENTENCE)
    if problems:
        raise SystemExit("entry shape problems: " + ", ".join(problems))
    placed = place_entry(target_place(), SENTENCE)
    print("placed a %d-character cat line in %s" % (len(SENTENCE), placed))


if __name__ == "__main__":
    start()
