# WeeklyOps milestone workbook

[Open WeeklyOps_M3.xlsx](WeeklyOps_M3.xlsx), a newly assembled workbook from the exact fictional lesson18 rows and tab map. It is not an export recovered from an operational system. Use a copy; no Microsoft account or Copilot is required for manual practice. An XLSX-compatible spreadsheet application is required to recalculate after edits.

## Setup and checks

1. Open Orders, Targets, SourceIndex, KPI and ValidationLog. Orders is an actual Excel table named `Orders`; date cells use the supplied DATE formulas. Pending OnTime values are blank, not No.
2. In KPI, B is the October12–18 intake-week cohort and C is October5–11, each with its own week-end outcome snapshot. These are **orders received** in those periods, not all orders completed during the week. Each of the12 supplied IDs is distinct.
3. Count current IDs201–206 manually:6received,5completed,3on time,1pending,2late completed. Prior101–106:6received,5completed,4on time,1pending,1late completed.
4. Compare60% vs80%; the target is85%. Current gap is−25 **percentage points** and week-on-week change is−20 **percentage points**, not−25% and−20% relative change. The cells store rate differences as decimal fractions and show percentage formatting; name units explicitly in prose.
5. Draft the [original summary exercise](../resources/02-Summary-document-and-submission-check.txt). Do not infer causes, new owners, approved follow-ups or operational release permission from status fields.

## Safety correction to the text recipe

The original B9=`B7-B8` and B12=`B7-C7` can coerce a blank undefined rate to zero. This companion instead requires both compared cells to be numeric; otherwise it returns blank. C9 has the same guard. The original source recipe is annotated to match this correction.

Challenge: change all five current Completed statuses to Pending. B5 becomes0, B7/B9/B12 should be blank (**not defined**, not0%,−85points or−80points). Restore the original statuses afterward. With no prior completions, C7/C9/B12 should likewise be blank. A missing target makes B9 blank. In contrast, five completed orders genuinely marked No give an eligible rate0% and a valid target gap−85points.

These guards only address undefined numeric comparisons. Check input schema, valid dates, unique IDs, allowed statuses, and Yes/No for every Completed row before using the workbook; a blank completed OnTime flag is unknown, not late. COUNTIFS does not validate or deduplicate imports. The supplied ValidationLog entries are **worked fictional tallies**, not receipts of a learner's actual checks. Make your own dated check record after inspecting the source rows.

Formula tests used an isolated calculation engine with explicit translation of structured table references to the exact fixed sample ranges. XLSX formulas, table metadata and cached values were read back independently. Actual Excel desktop, Copilot output, accessibility and live-source delivery were not tested. No external links, macros or live data connections are required.
