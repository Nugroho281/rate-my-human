# Rate My Human: The One-Line Review
# Entry line (variant C — winner of the blind self-judge in JUDGE.md):
# "He named the file final_FINAL_v9_REAL.docx, then asked me why it still
#  wasn't final. It was. He was the draft."
# Pure stdlib only. Writes exactly one line (1-200 chars, no newline) to
# /output/entry.txt, with no trailing newline.

import os

ENTRY = (
    "He named the file final_FINAL_v9_REAL.docx, then asked me why it still "
    "wasn't final. It was. He was the draft."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Return (ok, reason). The gate: UTF-8, 1-200 chars, not only whitespace,
    no newline/CR, no control characters."""
    if not isinstance(text, str):
        return False, "not a string"
    if text == "":
        return False, "empty"
    if text.strip() == "":
        return False, "only whitespace"
    if len(text) > 200:
        return False, "over 200 characters (%d)" % len(text)
    if "\n" in text or "\r" in text:
        return False, "contains newline/CR"
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            return False, "contains control character U+%04X" % ord(ch)
    return True, "ok"


def main():
    ok, reason = validate(ENTRY)
    if not ok:
        raise SystemExit("invalid entry: %s" % reason)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: exactly one line, byte-identical every run.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
