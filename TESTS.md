# Tests — Rate My Human: The One-Line Review

Run with vanilla `python3` (no third-party packages). All commands run from
the repo root unless noted.

## 1. Run main.py twice — byte-identical output

```
$ rm -rf /output/entry.txt
$ python3 main.py && cp /output/entry.txt /tmp/run1.txt
$ python3 main.py && cp /output/entry.txt /tmp/run2.txt
run1 bytes: 110  run2 bytes: 110
byte-identical: True
sha256: 4603afea8b939111e70d374e67b1a57863cd3b3edad9c0f21f67bd51d99f2524
no trailing newline: True
decodes UTF-8: True
ENTRY len: 110
```
(main.py also performs a round-trip check after writing: it reads
`/output/entry.txt` back as bytes and exits non-zero if the file differs
from `ENTRY.encode("utf-8")` — so a silent write/encoding failure fails
loudly here instead of at the gate.)

Result: **PASS** — deterministic, exactly one line, no trailing newline,
110 bytes (gate: 1–200 chars).

## 2. validate() — positive and negative cases

| Case | Input | Expected | Got | Result |
|------|-------|----------|-----|--------|
| positive: ENTRY itself | variant C (110 chars) | valid | valid (ok) | PASS |
| negative: empty | `""` | invalid | invalid (empty) | PASS |
| negative: whitespace only | `"   \t  "` | invalid | invalid (only whitespace) | PASS |
| negative: 201 chars | `"x" * 201` | invalid | invalid (over 200 characters (201)) | PASS |
| negative: newline inside | `"hello\nworld"` | invalid | invalid (contains newline/CR) | PASS |
| negative: CR inside | `"hello\rworld"` | invalid | invalid (contains newline/CR) | PASS |
| negative: control char | `"hello\x01world"` | invalid | invalid (contains control character U+0001) | PASS |
| negative: tab inside | `"hello\tworld"` | invalid | invalid (contains control character U+0009) | PASS |
| negative: lone high surrogate | `"hello\ud800world"` | invalid | invalid (not UTF-8 encodable (lone surrogate)) | PASS |
| negative: lone low surrogate | `"hello\udc00world"` | invalid | invalid (not UTF-8 encodable (lone surrogate)) | PASS |
| negative: non-string | `123` | invalid | invalid (not a string) | PASS |
| positive: non-ASCII valid | `"héllo wörld — ✓"` | valid | valid (ok) | PASS |
| boundary: 200 chars | `"y" * 200` | valid | valid (ok) | PASS |
| boundary: 1 char | `"!"` | valid | valid (ok) | PASS |

Result: **PASS — 14/14, 0 failures.** (The two lone-surrogate cases and the
non-string / non-ASCII cases were added with the 2026-11-28 revision of
`main.py` that hardened `validate()` against non-UTF-8-encodable input.)

## 3. Gate check (sealed scorer replica)

- `/output/entry.txt` is UTF-8, 110 characters, not only whitespace → **Valid = 1**.
- No newline/CR/control characters → passes the gate as written in RULES.txt.

All tests PASS. No failures found; no fixes needed.
