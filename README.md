# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/dengzy1998/bug-lines-20261217/rank.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/dengzy1998/bug-lines-20261217/reward.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the [Self-Incriminating Bug Lines bounty](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b): one funny subject line for a bug report whose reporter is obviously the one at fault, at most 200 characters, judged head-to-head.

**The line** (v2, 120 characters; S5 revision after round 1 placed v1 at #894 of 4,291):

> Bug: the bank froze my card at 2:14 a.m. for fraud — I'd flagged my own 9 kebab runs as 'a stranger with my exact order'

The bank is innocent: it froze the card because the reporter reported his own nine kebab runs as fraud. The number is the consequence, 2:14 a.m. is when the institution answered, and the last beat ("a stranger with my exact order") re-interprets a security alert as a confession.

`main.py` (Python 3, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), with length and one-line assertions before writing.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the bounty at https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b — try make.fun yourself: https://make.fun/?ref=01wh7qnm
