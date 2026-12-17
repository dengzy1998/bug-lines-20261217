"""Entry for "Self-Incriminating Bug Lines: The Long Comedy Jam".

One subject line for a bug report whose reporter is obviously at fault:
the phone only autocorrects the wife's name to the ex's because the
reporter saved the ex as "Wife" six years ago and told neither woman.
The six years is the consequence -- the betrayal has been sitting in
the contacts, quietly renaming the marriage, ever since.
Writes the line, no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), wherever the grader runs it.
"""

import os

LINE = (
    "Bug: my phone autocorrects my wife's name to my ex's \u2014 "
    "I saved the ex as 'Wife' 6 years ago and told neither of them"
)


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


# Why this line: the reporter blames the phone, but the phone is only
# obeying a contact he created himself. Naming the ex "Wife" six years
# ago is the blunder; every autocorrect since has been the same small
# betrayal repeating, and "told neither of them" lands the confession
# in the last four words. The six years is not decoration -- it is how
# long the marriage has been quietly renamed in his own contacts.


def check(line):
    # Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
    assert 1 <= len(line) <= 200, f"entry length {len(line)} outside 1-200"
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")
    # One breath, one subject line: no trailing period, no explanation
    # after the punch, and the confession stays the final beat.
    assert not line.endswith("."), "subject lines here end on the punch"
    assert "wife" in line and "ex" in line, "both women must be named"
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
