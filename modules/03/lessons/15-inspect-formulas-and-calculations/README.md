# 15. Inspect Formulas and Calculations

[Course index](../../../../README.md)

## Learning objective

Verify selected KPI results by checking suggested ranges, formulas and denominators against ordinary Excel calculations.

## Materials

- [WeeklyOrders verification worksheet](resources/01-WeeklyOrders-verification-worksheet.txt) — Recreate the fictional order table and independently calculate each checked figure.
- [Calculation inspection card](resources/02-Calculation-inspection-card.txt) — Apply the same verification steps to a suggested operations measure.

## Check your understanding

You have tested the figures against the workbook rather than trusting the generated answer.

## Next lesson

Next, compare equivalent periods and label changes correctly.

## Independent row checks

See [manual spreadsheet packets, expected results and M3 input-quality exercise](../../../../practice/manual-spreadsheets/README.md). Run the standard-library checks from the repository root; they do not establish Excel/Copilot execution or source approval.

## Follow the demonstrated E → F sequence

Start `WeeklyOrders` with the five source headers in A1:E1 (`OrderID`,
`OrderDate`, `DueDate`, `CompletedDate`, `Status`) and ten rows in A2:E11.
Create table `Orders` from **A1:E11**. Leave `[empty]` dates empty; do not paste
the display word `formula` into the source rows. Set H2 to October 12, 2026 and
H3 to October 18, 2026 as actual dates. At the helper step (scene 05), expand
`Orders` to **A1:F11**, put `OnTimeEligible` in F1, then enter the resource's intact
structured-reference formula in F2 and fill through F11. Check the table range
before using H5/H6. The handout's start-with-F layout is an equivalent shortcut,
not the sequence shown in the demonstration. In either route the flags are
`1, 0, 1, blank, blank, blank, blank, blank, blank, 1`; H7 is 75%, while the
intentional scratch result H14 is 50%. The H4 cohort is based on **OrderDate**.
