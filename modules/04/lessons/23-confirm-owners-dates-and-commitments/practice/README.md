# Lesson 23 — verify the North Hub handoff offline

Use the [saved North Hub worksheet](../resources/01-Owner-Deadline-and-Commitment-Validation-Worksheet.txt),
October 21, 2026. This is **not** lesson 22's Central pilot meeting, and its four
already-identified actions are not an exhaustive extraction of everything said.
Use only the supplied fictional transcript lines and the worksheet's stated
calendar context. There is no supplied chat adding a commitment. No tenant,
recording access, or real assignment is needed.

## Exercise: draft, then verify the evidence

1. Import [Handoff_Template.csv](Handoff_Template.csv) in a separate local
   spreadsheet as UTF-8 fields, comma delimiter, double-quote text qualifier.
   Set the eight columns to **Text** so dates, event deadlines, and `To confirm`
   stay verbatim. The prompt's “Named owner” and “Source reference” map to the
   template's `Owner` and `Evidence reference`; retain the template headers.
   This is a CSV starter, not a supplied or verified native Excel workbook.
2. First use **transcript only**, emulating the prompt's transcript/chat scope
   with no chat supplied. Check the four saved actions below. Do not promote
   a request, collective “we,” forecast, or clarifier into an assignment.
   Preserve “before our next review” as context, but without the calendar do not
   print a calendar date. Use `To confirm` for that due-date field.
3. Then review the **permitted calendar context** in the worksheet: the next
   scheduled review is October 28, 2026. Only the staffing plan's event deadline,
   evidence reference, and corresponding confirmation text change. This is the
   reviewer's separate evidence check in scene 06, **not** a claim that Copilot's
   transcript/chat-only request supplied a calendar date. No time or previous-day
   deadline follows from “before the review.” Its individual owner stays unknown.
4. Filter `Confirmation needed` to nonblank. Expect **three rows**; their
   clarifiers route the questions and are not automatically owners. Export a
   separate UTF-8 comma-delimited CSV. Leave Liam's two confirmation fields
   genuinely empty; the handout's `[blank]` markers are display instructions.

## Solution — compare after your attempt

| Action | Source-supported treatment | Do not infer |
|---|---|---|
| Post corrected carrier file in the channel | 10:15: Liam Osei self-commits; **October 27, 2026** | A time, approval, posting success, or that “today” is the posting deadline; it applies to the contact step. |
| Prepare weekend staffing plan | 10:21: collective agreed work; owner **To confirm**. With calendar: **Before the October 28, 2026 review**. Dana is clarifier. | Dana owns it, October 27 is the deadline, or an exact time. |
| Rewrite dock checklist | 10:27–10:28: request to rewrite, reply only to look. **Proposed task; owner and date To confirm**. Dana is clarifier. | Priya accepted the rewrite, or “next week” establishes a due date. |
| Complete backlog review | 10:33: Jordan Patel accepts work **conditional on the returns extract arriving**; due **To confirm**, Jordan can clarify. | Wednesday was promised, the extract arrived, or work is complete. |

[Worked_Handoff.csv](Worked_Handoff.csv) reproduces the four original worked rows
with the calendar context. The **optional transcript-only solution** changes
only the staffing-plan row: set `Due date` to `To confirm`, `Evidence reference`
to `Transcript, 10:21 AM`, and `Confirmation needed` to `Confirm the individual
owner and identify the next review in the permitted calendar` (one line). Keep
the other fields and all other rows unchanged. This variant does not replace
scene 06's narrated answer. Both versions have 3 agreed actions, 1 proposed task,
and 2 owners to confirm. With calendar: 2 deadlines to confirm and 1 event
deadline. Without calendar: 3 deadlines to confirm and no dated event deadline.

## Optional reproducible check

With Python 3.10+ from this `practice` directory:

```sh
python3 check_handoff.py Worked_Handoff.csv
python3 check_handoff.py /path/to/your-transcript-only-copy.csv --transcript-only
```

These compare exact teaching fields to the saved key; they can reject faithful
alternate phrasing and do not grade meaning, authenticate records, or verify
actual Excel/Teams behavior. Try assigning Dana as staffing-plan owner, assigning
Priya to the rewrite, replacing the event deadline with October 27, or setting
Jordan's due date to Wednesday. Each changed copy must fail the exact-key check.
The calendar-backed solution must also fail in transcript-only mode. Restore
your copies; do not create real tasks or send messages.
