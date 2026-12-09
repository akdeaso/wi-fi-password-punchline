"""Wi-Fi Password Punchline Sprint — one-line comedy about Wi-Fi passwords.

Writes a single UTF-8 line (1-140 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).
"""

import os
import sys

TEXT = "I hid the Wi-Fi password under the router so well I had to Google it \u2014 using mobile data."

MAX_CHARS = 140

_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    """Reject empty text, control/line-separator characters, extra lines,
    and text longer than the gate limit."""
    if not text:
        raise ValueError("entry text is empty")
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    if any(ord(ch) in _FORBIDDEN for ch in text):
        raise ValueError("entry text contains a forbidden control character")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
