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
    no newline/CR, no control characters. Also rejects lone surrogates and
    anything else that cannot be encoded as UTF-8: the gate reads the file
    back as UTF-8, so text that fails encoding here could never pass there."""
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
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "not UTF-8 encodable (lone surrogate)"
    return True, "ok"


def main():
    ok, reason = validate(ENTRY)
    if not ok:
        raise SystemExit("invalid entry: %s" % reason)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: exactly one line, byte-identical every run.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what the grader will read back must be byte-identical
    # to what we wrote — a silent write/encoding failure must fail loudly
    # here, not at the gate.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("round-trip check failed: file on disk differs "
                         "from ENTRY")


if __name__ == "__main__":
    main()
