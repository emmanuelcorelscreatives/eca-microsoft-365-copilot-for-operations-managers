# Lesson 18 — source-exact manual route (scenes 01–10)

[Download the narrated-route companion workbook](WeeklyOps_M3_narrated.xlsx).
It is newly assembled from the supplied fictional worksheet, **not** a recovered
file or a capture from Excel. The saved demonstration calls the file
`WeeklyOps_M3.xlsx`. The download uses a distinct filename so it cannot silently
replace the [optional guarded workbook](WeeklyOps_M3.xlsx). If you want the title
bar to match the demonstration, rename a copy **in a separate folder**. No
Copilot feature or account is needed for the manual route.

## Valid-input assumptions — check before calculating

Use the twelve supplied rows unchanged and the numeric target **85% (0.85)**.
Each ID occurs once; OrderDate is a real date in its declared intake week;
StatusAtWeekEnd is Completed or Pending, as of that row's own week end;
Completed has actual Yes or No, Pending has a genuine blank. Both cohorts have
at least one completed order. This route demonstrates the populated sample,
not missing-target or missing-rate behavior. Stop and record an unresolved input
if these conditions fail. Do **not** read a blank target as 0%, a missing rate as
0%, or an unknown flag as No. Use the guarded extension for the comparison
boundary exercises; its formulas are not the narrator's commands and do not
replace the input audit.

## Build or verify the workbook in scene order

1. **Scenes 01–02:** Create `Orders`, `Targets`, `SourceIndex`, `KPI`, and
   `ValidationLog`. Use the exact [worksheet resource](../resources/01-Fictional-milestone-workbook.txt)
   for the 12 rows, headers, `DATE` expressions, and lookup/log blocks; its
   guarded KPI lines are an optional extension and must not be substituted for
   the commands below when following the scene. Paste just the table header
   and rows into Orders A1:D13, date-format B, and create a table named `Orders`.
   Targets A1:B2 holds `Metric` / `Value`, then `OnTimeTarget` / numeric `85%`.
   Use source IDs `ORD-W1` = `Orders!A2:D7`, `ORD-W2` = `Orders!A8:D13`,
   `TGT-1` = `Targets!A2:B2`. In KPI, B1 is `Oct 12–18, 2026`, C1 is
   `Oct 5–11, 2026`. B2/B3 are `=DATE(2026,10,12)` / `=DATE(2026,10,19)`;
   C2/C3 are `=DATE(2026,10,5)` / `=DATE(2026,10,12)`. Include the start,
   exclude the following Monday. This is an **OrderDate intake cohort** and
   week-end status, not a completion-date throughput or all-open backlog.
2. **Scenes 03–04:** Use the identifiers and formulas below. Copy **B4:B11**
   across to **C4:C11**; relative column references change to C, the target
   address stays fixed. Enter **B12 only**; C12 stays empty. Format B7:C9 and
   B12 as percentages with zero decimals; the subtraction cells display
   `-25%` and `-20%` for this sample but mean **−25 and −20 percentage points**,
   not relative percent changes. Use your spreadsheet's argument separator
   if it differs from the shown comma.

| Row | KPI label in column A | Formula in column B | Expected B / C |
|---:|---|---|---|
| 2 | StartInclusive | `=DATE(2026,10,12)` | Oct 12 / Oct 5 |
| 3 | EndExclusive | `=DATE(2026,10,19)` | Oct 19 / Oct 12 |
| 4 | OrdersReceived | `=COUNTIFS(Orders[OrderDate],">="&B$2,Orders[OrderDate],"<"&B$3)` | 6 / 6 |
| 5 | CompletedByWeekEnd | `=COUNTIFS(Orders[OrderDate],">="&B$2,Orders[OrderDate],"<"&B$3,Orders[StatusAtWeekEnd],"Completed")` | 5 / 5 |
| 6 | OnTimeCompleted | `=COUNTIFS(Orders[OrderDate],">="&B$2,Orders[OrderDate],"<"&B$3,Orders[StatusAtWeekEnd],"Completed",Orders[OnTime],"Yes")` | 3 / 4 |
| 7 | OnTimeRate | `=IFERROR(B6/B5,"")` | 60% / 80% |
| 8 | OnTimeTarget | `=Targets!$B$2` | 85% / 85% |
| 9 | TargetGap | `=B7-B8` | −25 / −5 points |
| 10 | PendingByWeekEnd | `=COUNTIFS(Orders[OrderDate],">="&B$2,Orders[OrderDate],"<"&B$3,Orders[StatusAtWeekEnd],"Pending")` | 1 / 1 |
| 11 | LateCompleted | `=COUNTIFS(Orders[OrderDate],">="&B$2,Orders[OrderDate],"<"&B$3,Orders[StatusAtWeekEnd],"Completed",Orders[OnTime],"No")` | 2 / 1 |
| 12 | PriorWeekRateChange | `=B7-C7` | −20 points / blank |

3. **Scene 05:** Tally IDs 201–206 independently: Yes 201/203/204, No
   202/205, Pending 206. Prior Yes 101–104, No 105, Pending 106. Check
   completed = Yes + No and received = completed + pending before writing.
   Record **your** checks; supplied ValidationLog entries are illustrative.
4. **Scenes 06–10:** Assemble the [summary, exceptions and three referenced
   findings](../resources/02-Summary-document-and-submission-check.txt) from the
   checked KPI cells, source rows and target. Keep 202/205 as late completed and
   206 as pending. Do not infer why rates changed. Include KPI, narrative,
   exceptions, findings, SourceIndex and ValidationLog in the submission. The
   scene's optional Copilot drafting step is not required or verified here.

## Boundary work belongs to a separate copy

On the valid sample the two workbooks agree. In the narrated route, simple
subtractions can produce misleading numbers or errors with unfit inputs. A
blank target may be coerced to zero; `IFERROR` in B7 does not guard B9 or B12.
Do not submit any boundary-mutated output from this route. Use [the guarded
extension challenge](README.md#optional-guarded-extension) and compare results
there. A true zero rate from eligible completed orders is not an undefined rate.

## Reproducible offline comparison, not application acceptance

From the repository root, with Python3.10+, Node.js and a separately installed
HyperFormula3.1.0:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m practice.checks.check_m3_routes /path/to/node_modules/hyperformula
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest practice.checks.test_rows -v
```

The first executes the **actual formulas read from both XLSX files**, translating
structured references only to the twelve fixed source rows. Expected197 engine
assertions: same intact outputs, deliberately different undefined-input results,
true-zero target/rate, and inclusive/exclusive intake boundaries. It also checks
that the two ZIPs differ only in five formulas in the KPI sheet; other sheet
members are identical. Duplicate IDs and a missing Completed flag can leave
plausible numbers in **both** workbooks; the separate row audit blocks its own
metrics instead. Neither route is a general import validator.

An offline engine exposes a blank direct target reference as `null`, while its
subtraction coerces that blank to zero. Actual Excel display/recalculation after
edits is not executed by this checker. The XLSX caches are the supplied intact
sample values, not receipts of learner edits. Recalculate and inspect actual
cells in your authorized spreadsheet before claiming an application check.
