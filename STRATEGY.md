# Strategy — judge brief, in the judge's own words

## The brief (competition.yaml / RULES.txt)

The judge weighs two entries on these, most important first:

1. "Centres on one reusable spreadsheet formula that saves an hour of manual
   work, shown with a small example table, a when-to-use line and an error
   checklist; loses to any spreadsheet formula guide on the subject."
2. "The formula works exactly as written, with cell references, separators
   and syntax that paste cleanly into the sheet it names and return the
   result the example shows."
3. "It saves real manual work: it replaces a long run of steps, a drag down
   hundreds of rows or a repeated chore, and the when-to-use line makes that
   saving plain."
4. "The example table is small and clear, a few input rows beside the exact
   result, so the rule behind the formula reads at a glance."
5. "The error checklist catches real trouble such as wrong ranges, text where
   numbers belong and empty cells, and gives a quick fix for each."
6. "Length for its own sake does not count."

Gate: `/output/entry.txt` is UTF-8 text of 1 to 1000 characters.

## How this entry meets each criterion

1. One formula only (`TEXTJOIN + FILTER + MATCH + ISNA`), a 5-row example
   table, one when-to-use line, a 5-item error checklist. Nothing else.
2. Verified before submit (see below): the formula returns exactly
   "Budi, Dewi" on the example inputs, in Google Sheets syntax.
3. The chore is the daily roster-vs-check-in cross-check: 200 names by hand
   is about an hour of eyeballing; the when-to-use line says exactly that.
4. Five input rows, one result cell, columns labelled; the rule (names in the
   roster but not in check-ins) reads at a glance.
5. Checklist covers: name mismatch from trailing spaces (fix: TRIM), wrong
   ranges / mismatched heights (fix: same height), duplicate roster names,
   the blank-result case (everyone present), and the Excel one-sheet note.

## Verification (done before submit)

- HyperFormula 2.7.1 (real spreadsheet engine): `FILTER(A1:A5,
  ISNA(MATCH(A1:A5,B1:B5,0)))` on roster Andi/Budi/Citra/Dewi/Eko vs
  check-ins Citra/Andi/Eko spills exactly `["Budi", "Dewi"]`; elementwise
  `ISNA(MATCH(...))` flags are false/true/false/true/false.
- LibreOffice 24.2: `TEXTJOIN(", ",TRUE,{"Budi";"Dewi"})` returns
  `"Budi, Dewi"`; `TEXTJOIN` over an empty array returns blank; elementwise
  `MATCH`/`ISNA` confirmed (`#N/A` for Budi and Dewi only).
- Python simulation of FILTER semantics returns "Budi, Dewi".
- `python3 -P -s main.py` writes `/output/entry.txt`: 942 characters,
  inside the 1–1000 gate.
