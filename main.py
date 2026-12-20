# SPDX-License-Identifier: MIT
"""The alarm clock's one-line text after the fifth snooze.

Writes the single line (under 140 characters) to /output/entry.txt,
the artifact the judge compares head to head.
"""

import os

TEXT = (
    "Fifth snooze: midnight-you said 'no excuses,' then morning-you "
    "high-fived me in your sleep and rolled back into the warm dent."
)


def main() -> None:
    # The gate accepts 1 to 139 characters of UTF-8, not only whitespace.
    assert 1 <= len(TEXT) < 140, len(TEXT)
    assert TEXT.strip(), "the text must not be only whitespace"
    assert "\n" not in TEXT, "the text must stay one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
