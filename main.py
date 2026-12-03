"""Write the chosen late-for-work excuse to /output/entry.txt.

Chosen line (111 chars, gate 1-120): the geese funeral procession.
Stdlib only.
"""

import hashlib
import os
import stat

LINE = "Sorry I'm late \u2014 I got stuck behind a funeral procession of geese crossing the road, and they had right of way."

MIN_CHARS = 1
MAX_CHARS = 120


def main():
    text = LINE
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == text.encode("utf-8"), "written bytes differ from entry"
    # Read it back as text too: the gate scores the file as UTF-8 text.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == text, "read-back text differs from entry"
    mode = stat.S_IMODE(os.stat("/output/entry.txt").st_mode)
    assert mode == 0o644, "entry.txt mode is %o, expected 0644" % mode
    print("wrote /output/entry.txt (%d chars, sha256 %s)"
          % (len(text), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
