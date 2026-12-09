"""The One-Sentence Debugging Rule (make.fun).

Writes a single debugging rule, at most 200 characters, that helps
developers and AI coding agents find and fix bugs faster, to
/output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os

ENTRY = (
    "When a deploy breaks something, run git bisect on the last change "
    "first \u2014 one revert and the culprit confesses in minutes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
