# Lesson 25 — Pack Check at each claim location

Use the [original comparison sheet](../resources/01-Pack-Check-comparison-sheet.txt).
This independent packet is **October 5–11, 2026; cutoff October 12, 2026,
09:00 ET**. Version 1 has **184 completed orders**, 200 target orders, and
**−16 orders** against target. Version 2 supersedes v1 at the **same cutoff**:
**186 completed orders**, 200 target, and **−14 orders**. This is not L24's
184 on-time orders out of 200 eligible orders. Do not divide these two counts
to produce an on-time rate or import another packet's dates or commitments.

## Setup and input boundaries

The walkthrough names Word, PowerPoint, Excel, and Outlook artifacts but does
not supply the native files for this packet. The [location cards](location_cards.json)
and CSVs below are **new synthetic text fixtures**. Where the source does not
specify an exact chart/notes/email body, the cards supply practice locations and
claim coverage; they are not recovered statements or proof a file was inspected.
“Approved source” here means the stipulated source for the exercise, not actual
operational approval or permission to access files, share a pack, or send mail.

Import [Grid_Template.csv](Grid_Template.csv) as UTF-8, comma-delimited, with
double-quote text qualifiers; retain all seven columns as Text, especially dates,
units and signed values. Call your local sheet **Pack Check**. Each row is one
field at one location; six locations × ten fields = **60 rows**. This expands
the handout's wide comparison grid: Summary stays Summary; Slide body, Chart
label, and Speaker notes split the Slides column; Action list and Email draft
stay separate. If working in the original wide layout, keep the same three
separate slide line items in the Slides cell or in its linked resolution notes.
The grid labels the original `Checked KPI` sheet as `Checked KPI v1` to make
provenance explicit; this does not rename a native worksheet.
Keep a separate copy for each source version. Python 3.10+ suffices for CSV
checks; native Office is optional learner work and is not exercised here.

| State | Use |
|---|---|
| `Uninspected` | Leave claim and resolution empty. No check has been made. |
| `Unknown` | You attempted review but evidence could not establish the claim. Enter literal `Unknown` and an investigation note. Blocks fixture reconciliation. |
| `Not stated` | You inspected the location and confirmed the field is omitted. Enter `Not stated` as claim and state only where the synthetic card expects omission. |
| `Match` | Non-omitted claim exactly matches the selected source and location in this exercise. Log what you compared. |
| `Mismatch` | Retain the actual conflicting claim and explain the correction needed; do not mark it corrected yet. |

## Exercise 1 — fix v1 before replacing the source

1. Start with [Initial_Discrepancies.csv](Initial_Discrepancies.csv) as the
   synthetic observed-claim input. Compare it to v1 in the original source,
   including wording, units, cutoff, commitment status and **every location**.
   The example has **10 deliberately seeded mismatches**: count and variance at
   each of slide body/chart/notes (6), unsupported restoration event at slide
   body/notes (2), and wrong AR-07 date plus unsupported promise in email (2).
   Chart/notes repetitions are newly authored practice placements.
2. Replace 181/−19 with 184/−16 wherever those numbers occur. Replace the
   “automatic routing restored October 11” claim with **D-04: continue manual
   dispatch review through October 14**. That does not announce restoration.
   Correct the email AR-07 date from October 13 to **October 14, 2026** and keep
   “Maya Chen to confirm carrier pickup window”; do not mark it confirmed or
   completed. Remove the unsupported routing-restoration promise; after checking
   its absence, record `Not stated` in the corresponding email row.
3. Record what you actually corrected at each location in Resolution. Compare
   afterward to [Worked_v1.csv](Worked_v1.csv). Its notes describe example
   comparisons, not your personal Office inspection or approval. Expected:
   zero pending, zero mismatches **within this fixture**.

## Exercise 2 — repeat the check at v2, not a new cutoff

Copy the corrected grid, switch to v2 and update every applicable source key.
Correct completed count and variance in **Summary, Slide body, Chart label,
Speaker notes and Email draft**; keep target, week and cutoff unchanged.
The Action list omits these numeric fields in this exercise. Do not add them;
its AR-07/D-04 claims and citations are unchanged. Only the ledger's selected
snapshot tag advances for those rows, not the action register's source version.
Match the result to [Worked_v2.csv](Worked_v2.csv) only after inspecting all
60 rows. No routing restoration, forecast or new commitment follows from v2.

## Focused checker and expected outcomes

Run in the `practice` directory, with `location_cards.json` alongside the checker:

```sh
python3 check_grid.py Grid_Template.csv --version v1          # 1: 60 pending
python3 check_grid.py Initial_Discrepancies.csv --version v1  # 1: 10 mismatches
python3 check_grid.py Worked_v1.csv --version v1              # 0
python3 check_grid.py Worked_v2.csv --version v2              # 0
```

Exit **0** means exact fixture reconciliation; **1** means a well-formed grid
still has pending or mismatching rows; **2** means malformed/incomplete grid,
stale source version/reference, or a status unsupported by the fixture.
On disposable copies of v2, change the chart count back to184, notes variance
back to−16, or email count back to184. A claimed `Match` must fail; label the
observed stale claim `Mismatch` with a resolution note and the grid should
report that location as unresolved. Deleting any one location row also fails.
A correctly marked `Unknown` with an investigation note remains pending, not
an omission or a pass. An incomplete real review cannot be made complete by
copying the answer key.

The checker compares literal values at **declared synthetic locations**, not
semantic equivalence or native documents. It cannot verify every real claim
location, authenticate permission, tell whether your notes are truthful, inspect
links/accessibility, or approve sending or release. Review actual local outputs
separately where available and record only the checks you personally perform.
