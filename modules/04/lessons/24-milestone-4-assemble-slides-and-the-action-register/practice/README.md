# Lesson 24 — two-output assembly from its own fictional packet

Use only the [L24 milestone source](../resources/01-Fictional-milestone-practice-inputs.txt)
and [submission check](../resources/02-Milestone-submission-check.txt). Do not
substitute L18's 60%, L19's regional briefing, L22's Central pilot, L23's North
Hub owners, or the final packet's 94.2%. This packet has **184/200=92%, target95%,
16 late (including6 awaiting scan), backlog12** and October22 meeting notes.
Its “permission-cleared” label is fictional exercise context, **not** authorization
to access real meetings, upload files, publish, assign work or send messages.

## Missing native inputs and an honest manual substitute

The saved resource describes `Checked KPIs.xlsx`, `Reviewed Findings.docx`,
`Meeting Notes.docx` and a five-slide template, but supplies their contents as
text. This companion provides CSV starters/solutions, **not those native files**,
not an approved organizational design, and not a recovered template. It supports
the narration's manual assembly without claiming to replay the Copilot file
attachment step. If no native application is available, complete the CSV/outline
exercise and record that no Excel/PowerPoint check was performed.

1. Keep originals unchanged. In a local working spreadsheet, create a `Weekly`
   sheet from the source's A2:B10 map if needed: B2 is the period label, B3/B4
   numeric200/184, B5 numeric92% (0.92), B6 numeric95% (0.95), B7 text
   `−3 percentage points`, B8/B9/B10 numeric16/6/12. The saved scene shows checked
   values, not formulas being entered. Optional independent arithmetic is
   `184/200`, `(0.92-0.95)*100`, `200-184`, and `6<=16`; do not replace the
   original checked values or call this source-owner approval. The cutoff time,
   timezone and order-level IDs are not supplied; keep the source's end-of-week
   label, not an invented midnight/timezone or a list of affected orders.
2. For a local briefing, create five editable slides in the exact sequence in
   [Slides_Template.csv](Slides_Template.csv), with title, body and source-line
   placeholders. Use your permitted local design; this is a **manual substitute**
   where the narrated five-slide approved template is absent. Save as
   `Weekly Operations Briefing.pptx`. Draft from the source's reviewed findings;
   leave Copilot/reference-a-file unperformed if not using an approved account.
   Do not fabricate a generated response or claim the original template exists.
3. Import [Actions_Template.csv](Actions_Template.csv) as UTF-8 comma-delimited
   fields with double-quote text qualifiers. Use Text for all columns in the
   import copy so the `To confirm` and full date strings remain visible. In
   `Weekly Action Register.xlsx`, name the sheet `Actions`, fill A1:F4 and make
   a table with headers, as scenes11–13 specify. Import is learner work, not a
   check already performed by this companion.
4. Keep slides1–4 numbers tied to the worksheet cells. Slide5's names/dates come
   from the separate meeting statements. Reference the named files/cells as
   **logical source names in the saved resource**; these are not proof of actual
   native files/links. If you create local files, inspect their actual paths and
   opening/link behavior separately. No source reference is an operational approval.
5. After your 55-minute attempt, compare the two outputs, then inspect the
   worked CSVs below. Preserve your work and separate validation notes. Actual
   file opening, accessibility, table/notes/links and audience checks must be
   recorded from your observations, not copied from this example.

## Solution / expected results

[Slides_Worked.csv](Slides_Worked.csv) is a new manual text transcription of the
saved scene titles/bodies/source lines (not a .pptx capture). [Actions_Worked.csv](Actions_Worked.csv)
reproduces the scene12/13 register rows. Compare your text, not only filenames:

| Position | Expected content | Source / boundary |
|---|---|---|
| 1 Weekly picture | Oct18 week ending;184/200;92% actual vs95% target | Weekly!B2:B6;95% is not95orders |
| 2 On-time | 3 **percentage points below**, not3% relative | Weekly!B5:B7; do not recalculate different metrics into this slide |
| 3 Exception | 16late, **6 of those16** awaiting scan | Weekly!B8:B9; not22late, not a proven cause |
| 4 Backlog | 12 at end-of-week cutoff, same week visible | Weekly!B10; no prior-week trend/forecast supplied |
| 5 Actions | Maya verifies scan status for6 byOct27; Leo sends age split byOct26; exception-desk owner/date to confirm | Meeting Notes Oct22,10:02/10:06/10:08; separate from performance facts |

A-01 Maya and A-02 Leo are **Confirmed in this fictional record**, not completed,
not report-release approval. A-03 is **Proposed—confirmation needed**; Dana's
suggestion does not assign Dana or anyone else. The source supplies no accepted
clarifier/owner or due date for that row. Keep `To confirm` in both fields. Do
not carry Dana's L23 clarifier role into this different packet. No cause is
proved by the carrier-scan status. These three follow-ups are not a complete
operational incident list or new real commitments.

## Small offline checker and exercises

Python3.10+ standard library only, run from this practice directory:

```sh
python3 check_milestone.py Actions_Worked.csv Slides_Worked.csv --worked
python3 check_milestone.py /path/to/your-actions.csv /path/to/your-slides.csv
```

The checker reconciles the supplied source's arithmetic, compares the register
to the fixed scene-row key, and checks five ordered slide positions/nonblank
fields. `--worked` also compares slide fields literally against the example;
it can reject faithful alternate wording and is **not semantic grading**.
General mode can accept an incorrect body with a valid title/reference; manual
source comparison is essential. Neither command opens PPTX/XLSX or validates
permissions, design, linked data, actual artifacts or a live meeting.

On disposable copies, predict then test:

- Add a sixth slide or drop a source line: rejected by structure check.
- Assign Dana/due date to A-03 or mark it Confirmed: rejected by fixed key.
- Change Maya's due date to Leo's: rejected, even if slides repeat that error.
- Change slide3 to “22 late” or “scans caused lateness”: general mode may pass
  structure; `--worked` rejects nonmatching text. A manual reviewer must explain
  the subset error/unsupported cause, not infer semantic understanding from code.
- Restore original values and open your actual two native outputs if available;
  only your observed checks belong in the submission record.
