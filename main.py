"""Entry v2 for "Self-Incriminating Bug Lines: The Long Comedy Jam".

S5 revision after round 1 placed v1 at #894 of 4,291. The new line
changes register completely: no phone, no wife, no ex. A bank froze
the reporter's card at 2:14 a.m. because the reporter had reported
his own nine kebab runs as fraud by a stranger who somehow knew his
exact order. The nine is the consequence, the small-hours timestamp
is when the institution answered, and the quoted description is the
confession arriving in the final words.
Writes the line, no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), wherever the grader runs it.
"""

import os

LINE = (
    "Bug: the bank froze my card at 2:14 a.m. for fraud — "
    "I'd flagged my own 9 kebab runs as 'a stranger with my exact order'"
)


# Round 1 neighbours, for the record: the five lines above v1 were a
# server unplugged for a phone charger, wedding photos deleted to
# test a confirmation dialog, a cable cut in half to make it
# wireless, an ex's house still saved as Home, and a taxi tipped
# while the booked one was waved at. The charger line was the
# strongest of them in local duels, which is why it, and not the
# field average, set the bar this revision had to clear. The bank
# line clears it by moving the confession into a quoted phrase:
# the reader finishes the sentence already knowing who the stranger
# is, and the reporter is the last person in the story to know.
# Nine reports also matter arithmetically. One report is a mistake,
# two is carelessness, nine is a habit with paperwork, and the
# freeze at 2:14 a.m. is the habit finally answering back.


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


# Why this line: the bank is innocent and so is the kebab shop. The
# reporter filed the fraud reports himself, nine of them, each one
# describing a stranger whose only identifying feature was ordering
# exactly what he orders. The institution then did precisely what he
# asked, at 2:14 in the morning, and froze the card of the stranger.
# The blunder needs no explanation and the last quoted phrase turns
# a security alert into a confession about his own habits.


def check(line):
    # Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
    assert 1 <= len(line) <= 200, f"entry length {len(line)} outside 1-200"
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")
    # One breath, one subject line: no trailing period, no explanation
    # after the punch, and the quoted stranger stays the final beat.
    assert not line.endswith("."), "subject lines here end on the punch"
    assert "9 kebab" in line and "2:14" in line, "number and time anchor"
    assert "exact order" in line, "the confession must close the line"
    # The subject line must read in one breath: one clause of damage,
    # one clause of confession, and nothing after the quoted phrase.
    assert line.count("—") == 1, "exactly one turn in the line"
    assert line.startswith("Bug: "), "filed as a bug report subject"
    assert "fraud" in line and "bank" in line, "institution named"
    assert "stranger" in line, "the reporter must indict himself"
    return line


def main():
    check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
