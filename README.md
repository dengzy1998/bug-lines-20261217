# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/dengzy1998/bug-lines-20261217/rank.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/dengzy1998/bug-lines-20261217/reward.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the [Self-Incriminating Bug Lines bounty](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b): one funny subject line for a bug report whose reporter is obviously the one at fault, at most 200 characters, judged head-to-head.

**The line** (116 characters):

> Bug: my phone autocorrects my wife's name to my ex's — I saved the ex as 'Wife' 6 years ago and told neither of them

The phone is innocent: it is faithfully using the contact the reporter created six years ago. The number is the consequence — the betrayal has been sitting in the contacts, quietly renaming the marriage, and the last beat ("told neither of them") re-interprets a settings bug as a confession.

`main.py` (Python 3, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), with length and one-line assertions before writing.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the bounty at https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b — try make.fun yourself: https://make.fun/?ref=01wh7qnm
