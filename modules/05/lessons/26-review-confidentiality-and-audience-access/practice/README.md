# Lesson 26 — distinguish the draft link from remaining access

This fictional pack is **Weekly Operations Pack — Week Ending 16 October 2026**.
It is not lesson 25's completed-order packet. Use the saved [checklist](../resources/01-Pre-Distribution-Confidentiality-and-Access-Checklist.txt)
and [completed fictional review](../resources/02-Completed-Fictional-Pack-Review.txt)
for the demonstration context. The [access snapshots](access-fixtures.json)
carry the facts needed to complete this local exercise without Office, an
account, a link, or any actual permission change.

The before/after cards represent scenes 07–09 and 11. The approved fictional
audience is Mia Chen (Regional Operations Director), Omar Reed (Warehouse
Manager) and Priya Shah (Finance Business Partner). `Leo Park` is external and
unapproved. The linked file is `Weekly Action Register.xlsx`; the briefing and
message use `Confidential - Internal`. These are fictional exercise facts, not
permission to share anything. The position of the three internal names in `To`
is a practice layout. The separate access inventory here models **other** access
paths besides the draft link; do not count that draft link twice. The before
inventory is deliberately unknown, not asserted to be empty. The after inventory
stipulates the approved leadership group's View grant and no extra grant in the
fixture—it does not claim actual tenant enumeration or successful recipient sign-in.

## Work first: four decision rows

Make a copy of [Decision_Template.csv](Decision_Template.csv). If using a local
spreadsheet, import UTF-8 CSV as comma-separated text; do not alter the headers.
A text editor is sufficient. Inspect these **independent questions** in order:

1. **Audience:** Compare To/Cc/Bcc across the draft with the authorized audience.
   `REMOVE` if you must remove the extra external recipient in the before card;
   `PASS` on the matching internal list. Removing a recipient does not revoke a
   different existing permission path.
2. **Draft link:** `RESTRICT` for Organization can Edit; `PASS` for Recipients can
   View in this packet. A view-only setting alone says nothing about an older
   link, direct grant or a broader group.
3. **Active grants:** `CONFIRM` when the separate inventory hasn't been inspected
   or contains an unexplained grant. `PASS` for the stipulated clean after card:
   Regional Operations Leadership can View. Do not infer group membership or
   propose revocation of real access. The residual-grant variant appends an
   explicitly new fictional direct View grant for Leo; the draft stays narrowed.
4. **Required review:** Enter `CONFIRM` in all four rows. There is no recorded
   reviewer sign-off. The absent-reviewer variant adds an explicit blocker:
   the required reviewer is unavailable, even though recipients/link/grants
   otherwise match the after snapshot.
5. **Disposition:** `Ready for required review — unsent` describes the after
   card's preparation state only. `HOLD — unsent` applies when there is an
   outstanding audience/link/access problem or the required reviewer is known
   unavailable. **Neither status grants permission to send.** Actual file-open
   checks, audience policy, other checklist checks and sign-off remain separate.

The last two cards are clearly synthetic negatives, **not events from the saved
lesson**. No new approval, reviewer identity or actual release was invented.
For a real pack, check minimized content, reviewed briefing attachment,
classification, actual permissions and required review as separate controls;
this focused exercise neither performs nor certifies those checks.

## Worked solution — open after drafting

[Worked_Decisions.csv](Worked_Decisions.csv) gives the fixed decisions:

| Card | Expected outcome and why |
|---|---|
| Before | `HOLD — unsent`: external Cc, organization-wide Edit link, separate inventory uninspected. |
| After | `Ready for required review — unsent`: fictional audience/link/grants match, sign-off is not recorded. |
| Residual grant | `HOLD — unsent`: Leo isn't a recipient anymore, but the separate direct View grant remains unexplained. |
| Absent reviewer | `HOLD — unsent`: even without an access discrepancy, the required reviewer is unavailable. |

With Python 3.10+ from the `practice` directory:

```sh
python3 check_decisions.py Worked_Decisions.csv
python3 check_decisions.py /path/to/your-decision-copy.csv
```

Expected for the worked file: **four decisions, three holds, one ready for
required review and unsent, zero approved to send**. On disposable copies, set
residual-grant Active grants to `PASS` or mark absent-reviewer ready: both
must fail. The blank learner template is intentionally incomplete and fails.
The checker matches exact teaching fields derived from these known snapshots;
it does not authenticate an inventory, inspect Office/tenant access, adjudicate
policy, certify the complete checklist, or perform any send/sharing operation.
