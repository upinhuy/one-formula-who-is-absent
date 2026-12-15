#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour.

Writes the entry text (one reusable Google Sheets formula, a tiny
example table, a when-to-use line and an error checklist) to
/output/entry.txt. The grader runs this as: python3 -P -s main.py
"""

import os

ENTRY = """Who hasn't checked in? One formula, one cell, the missing names.

Google Sheets: roster in A2:A6, check-ins in B2:B6, paste in D2:
=TEXTJOIN(", ",TRUE,FILTER(A2:A6,ISNA(MATCH(A2:A6,B2:B6,0))))

Example
Roster (A) | Checked in (B) | Result in D2
Andi | Citra | Budi, Dewi
Budi | Andi |
Citra | Eko |
Dewi | |
Eko | |

When to use it: every morning a teacher or HR officer cross-checks a roster against the check-in list — by hand across 200 names that is an hour of eyeballing; this does it instantly, with one paste.

Error checklist
- Names must match exactly: a trailing space breaks MATCH, so TRIM both lists first.
- Both ranges must be the same height (A2:A6 with B2:B6), or FILTER errors.
- A name typed twice in the roster appears twice in the result — deduplicate the roster first.
- If everyone checked in, the result is blank: that means nobody is missing, not an error.
- Excel: same formula, but both ranges must sit on one sheet."""


def main():
    text = ENTRY.strip() + "\n"
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 chars.
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
