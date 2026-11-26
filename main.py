"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt, deterministically, via a temp file + os.replace.
"""

import os

ENTRY = (
    "One star. He rattles my letterbox at dawn, wakes the whole house, "
    "and leaves nothing but paper. I have eaten his timetable. "
    "He knows what he did."
)


def check_gate(text):
    """Mirror the sealed gate: 1-200 chars, single line, non-blank, UTF-8.

    Raises ValueError if the entry would fail the gate, so a bad line
    can never be written out. Runs before every write.
    """
    if not text or text != text.strip():
        raise ValueError("entry is blank or has surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    text.encode("utf-8")
    return True


def main():
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
