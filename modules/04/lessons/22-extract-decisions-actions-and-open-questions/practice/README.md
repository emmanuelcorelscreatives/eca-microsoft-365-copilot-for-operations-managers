# Lesson 22 — offline evidence-linked first pass

Use only the [sanitized L22 meeting notes](../resources/01-Weekly-Operations-Meeting-Notes.txt)
(M01–M13, October 20, 2026). Do not import meeting evidence from L21, L23, L24,
or the final project. This is a first-pass classification, not a recipient list,
confirmed owner/date worksheet, or permission to access or process real meetings.
No tenant, recording, or Copilot execution is required.

## Set up and work before opening the solution

1. Import [Register_Template.csv](Register_Template.csv) as UTF-8, comma-delimited
   with double-quote text qualifiers. Use **Text** for all five columns. In a
   local spreadsheet save a working workbook `Weekly Action Register.xlsx` with
   `Register_Template` and, after completing your attempt, `Completed_Example`
   sheets. These downloads are CSV sheet companions, not a supplied XLSX or an
   observed Excel import. Preserve the original notes and template.
2. Use the [saved prompt](../resources/02-Copilot-Meeting-Item-Classification-Prompt.txt)
   as a manual checklist, not a requirement to upload anything. Give each entry
   one label and stable ID. Split M04–M05 into the still-conditional proposal
   and the settled exclusion from this week's release. Record the unresolved
   carrier-policy question as a question, not as newly assigned work.
3. Cite the exact source IDs. The narrated exercise permits short sufficient
   excerpts; **for this optional automated exercise only**, quote each cited
   statement in full without the timestamp, as `M03 Priya: …`; join multiple
   statements with one space. Save/export a separate UTF-8 comma-delimited CSV
   with the five headers. Preserve the workbook and original sources.
4. With Python 3.10+ from this `practice` directory, run:

   ```sh
   python3 check_register.py /path/to/your-working-copy.csv
   python3 check_register.py Completed_Example.csv --worked
   ```

   The second command checks the supplied seven-row answer key. The first checks
   structure and exact excerpts, not semantic correctness or completeness. A
   valid literal quote can still be attached to the wrong label, unsupported
   paraphrase, or invented outcome. A shorter faithful excerpt can be valid for
   the narrated exercise and still fail the stricter optional checker.

## Compare with the solution after drafting

[Completed_Example.csv](Completed_Example.csv) preserves the original handout's
seven rows. Expected: **3 decisions, 2 agreed actions, 1 proposed task, 1 open
question**. Compare each row against the source before accepting it:

| Row | Evidence / why it fits | What not to infer |
|---|---|---|
| R01 Decision | M01–M02: settled Central-only pilot and 4:00 p.m. measurement cutoff | Permanent rollout or actual delivery result |
| R02 Agreed action | M03: “I will” explicitly commits to sending the revised exception list | Actually sent, exact clock time, new recipients |
| R03 Proposed task | M04–M05: “could” and “if the pilot expands”; no acceptance | Wording in the saved row starts “Add”; read it with its label and condition, not as an instruction. A clearer optional paraphrase is “Consider adding a weekend tab if the pilot expands.” |
| R04 Decision | M05: exclusion from **this week's** release | Rejection forever or approval later |
| R05 Open question | M06–M07: carrier-delay scope unanswered; clarification needed | A named person accepted the clarification task |
| R06 Decision | M08–M10: keep North out **for now** and explicit agreement | Source verifies North's performance or permanent exclusion |
| R07 Agreed action | M11–M13: request, Morgan accepts, Priya acknowledges | Finance already confirmed the code, or a due date exists |

Try changing R03 to Agreed action and R05 to Agreed action without changing the
quotes: the **structure-only** command still accepts those rows, but `--worked`
rejects the changed mapping. Then change an excerpt or cite a nonexistent ID:
that should fail even structure-only. Restore the fixture. Neither outcome
substitutes for reading the notes; an invented paraphrase with the right quotes
can pass even the worked mapping check. Keep owner/date follow-up separate for
lesson 23. No messages, assignments, or release decisions are enacted here.
