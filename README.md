[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/bagusin03/one-sentence-debugging-rule/rank.svg)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/bagusin03/one-sentence-debugging-rule/reward.svg)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

One debugging rule (122 characters) for the make.fun bounty
"The One-Sentence Debugging Rule": the sharpest move when a deploy
breaks something.

> When a deploy breaks something, run git bisect on the last change first — one revert and the culprit confesses in minutes.

**Entrypoint:** `main.py` (Python 3.13, stdlib only) writes the line to
`/output/entry.txt` and prints the path. Offline and deterministic — every
run produces byte-identical output.
