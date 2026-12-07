# Module 3: manual spreadsheet cases and independent row checks

These are **separate fictional packets**, not one shared order export. Preserve
raw inputs, date/cohort definitions and unresolved issues. The checker reads
lesson13–17 resource rows and M3's actual XLSX Orders cells; it does not call
Copilot, recalculate Excel, verify a source owner, or validate a learner's output.
Python3.10+ standard library only; run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m practice.checks.check_rows
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest practice.checks.test_rows -v
```

Expected: a local JSON row-arithmetic report and **11 tests passing**, including
parameterized bad-input cases. These are independent arithmetic/schema checks,
not receipts of Excel or tenant activity. The raw source remains unchanged by
the checker. It supports only these exact teaching layouts and the supplied
12-row XLSX fixture, not arbitrary spreadsheet imports.

## Work first; compare only afterward

Open the matching original lesson resource; create a separate workbook for each
packet. Enter dates as actual date values in **typed analysis** sheets. Keep the
lesson13 raw audit values as text to preserve the impossible `2026-10-32` value;
never auto-normalize it into November or guess a corrected date. For pipe- or
comma-separated text, split on its delimiter and remove display separators
before creating the table. Verify header/table names and actual cell types.
Use an authorized local spreadsheet application; if unavailable, the Python row
checks give arithmetic practice but do not establish spreadsheet execution.

| Packet | Exact population / cutoff | Expected independent checks |
|---|---|---|
| L13 audit | Export grain and cutoff need reconciliation | 9 rows, 8 distinct IDs; conflicting ORD-104 snapshots; invalid ORD-105 received date; ORD-107 missing region/promise; ORD-103 completion after cutoff. ORD-106's earlier intake and ORD-108's later promise require population review, not automatic deletion. No supported KPI until issues are reconciled. |
| L14 OperationsOrders | CompletedDate Oct12–18 inclusive, Completed status; open snapshot Oct19 00:00 | Completed O101/O102/O103=3; date-eligible O101/O102=2; on time O101=1; rate50%. O104 completion undated; O103 promise missing. Open O106/O107/O108=3, overdue O106=1, missing promise O108=1. O107 due Oct19 is not overdue. Variances: −1order, −35percentage points, +1order above backlog limit. |
| L15 WeeklyOrders | OrderDate Oct12–18 with supplied Completed status; Open snapshot Oct18 | Completed6, date-eligible4, on time3=75%; excluded1004/1005. Open4, overdue1007/1008=2, no due dates missing. 1009 due Oct18 is not overdue. Wrong scratch denominator6 gives50%; do not substitute it for75%. |
| L16 Standard | Equal September week lengths, same Standard service | 90%→93%, +3points, +3.333…% relative. Express10/20=50%; combined current103/120=85.833…% is a different mix, not evidence of a Standard decline. |
| L17 regional rows | Oct12–18; each region's own eligible count | North18/20=90%, South6/10=60%, South−North=−30points. State South's sample is10. Staffing is a proposed explanation only; no records or significance calculation supplied. |
| M3 intake snapshots | Received Oct5–11 and Oct12–18, each with its own week-end status | Prior6received/5completed/4on time/1late/1pending; current6/5/3/2/1. Rates80%/60%. Not completion-date throughput or an all-open backlog. |

The L14 prompt's distinct-ID wording does **not** define how to resolve two
contradictory rows for one ID. If duplicate IDs are introduced, log and reconcile
the source snapshots rather than picking the first/last or silently deduplicating.
The current nine L14 rows are distinct. Match the target's period, unit and
population before calculating any variance; the companion arithmetic checks exact fixture keys, including direction, and
blocks the variance on missing, duplicate or mismatched targets. It is not a
general target-matching engine.

### Lesson16 zero versus missing denominator (optional guarded working copy)

Keep the original populated worksheet and use a copy. The original direct
formulas are correct for those nonzero counts, not safe for arbitrary edits.
After checking whole-number counts, use the following guarded formulas if needed:

- F2 (fill through F4): `=IF(AND(ISNUMBER(D2),ISNUMBER(E2),D2>0,E2>=0,E2<=D2),E2/D2,"")`
- I2 `=IF(ISNUMBER(F2),F2,"")`; I3 `=IF(ISNUMBER(F3),F3,"")` (percentage format).
- I4 `=IF(AND(ISNUMBER(F2),ISNUMBER(F3)),(F3-F2)*100,"")` (number format, percentage points).
- I5 `=IF(AND(ISNUMBER(F2),ISNUMBER(F3),F2<>0),(F3-F2)/F2,"Not defined")` (percentage format for numeric results).

Use F2/F3 directly in the guards: some spreadsheet engines turn a blank direct
reference in I2/I3 into numeric0. The F guards do not check integer count types
or provenance; the separate input audit is still required. Missing/zero eligible
population means rate undefined. Numeric0 on time among positive eligible orders
means a true0% rate. No relative change exists from a prior0% rate. Changing the
service mix or cohort definition is not a formula repair.

## M3 input-quality exercise — source validation before any rate

The workbook has arithmetic formulas, **no input data-validation rules** on Orders,
and no deduplication/source audit gate. Its ValidationLog contains fictional
worked tallies, not your actual checks. COUNTIFS counts rows and compares literals;
it will not ask whether an ID is duplicated or a completed flag is unknown.
The existing target/rate guards address undefined comparisons, not input quality.
Do not use the workbook's numeric output as evidence that its inputs passed.

The new `validate_m3` function is a **separate strict teaching audit**, not a
workbook modification or a production import validator. It requires positive
whole-number IDs, unique across the supplied snapshot; canonical valid ISO dates
within the two declared intake weeks; exact Completed/Pending status; exact
Yes/No for Completed; and a blank flag for Pending. Rows outside these weeks are
blocked under this fixture contract, not declared universally invalid. Source
approval, real promised/completed dates and correctness of the flags remain
unverified even when these shape checks pass. It rejects impossible DATE inputs
rather than applying Excel DATE's normalization. Do not mistake either behavior
for source-owner reconciliation.

On **separate copies**, predict each outcome first:

1. Duplicate201 as101. Expected audit: duplicate ID; both cohort metrics withheld.
   Workbook COUNTIFS can still produce plausible counts; do not choose a winner.
2. Clear D8 (Completed201's OnTime), then try lowercase `yes`. Expected: completed
   flag unknown under this strict audit, metrics withheld. Blank is not No. With
   D8 blank, the workbook can still divide two Yes values by five completed rows
   and appear to show40%; that is not a validated on-time rate. COUNTIFS may also
   treat lowercase `yes` as a match even though the fixture uses exact `Yes`. Retain/resolve the unknown instead of imputing lateness.
3. Change row13 Pending to an unsupported spelling, or leave Pending with flag No.
   Expected: invalid status or pending flag must be blank; metrics withheld.
4. Try impossible source date October32 or a text date. Verify source type and log
   the issue; Excel DATE(2026,10,32) can normalize, not prove a valid source date.
   Do not silently repair or assign the row to a different cohort.
5. Set all current rows Pending with blank flags. Expected valid input but no
   completed denominator: rate undefined. Restore statuses/flags. Set the five
   Completed flags No: valid input and true0% rate. Restore all originals.

Reproduce in memory without modifying XLSX, from repo root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
from practice.checks.check_rows import m3_rows, m3_metrics
rows = m3_rows()
rows[6]['OnTime'] = None
print(m3_metrics(rows))
PY
```

Expected `blocked_input_quality`, issue `[8, "completed_flag_unknown"]`, and
`cohorts: null`; row8 corresponds to Excel row8. The tests cover the above changes
and original current/prior results. These local mutation checks are not claims
that the Excel application was opened or protected against edits.

Record your real spreadsheet audit, raw-source location, unresolved question,
source-owner confirmation and correction separately. No result here establishes
Copilot accuracy, live tenant access, release permission, or an order-level
numerator/denominator for the final packet's **94.2% aggregate**.
