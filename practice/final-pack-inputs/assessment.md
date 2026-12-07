# Evidence-led final-pack assessment (offline teaching companion)

Assess the **learner's outputs**, not this answer key or a prompt alone. No Office,
Copilot, email or permission check is implied by reading a model answer. Keep the
report unpublished and email unsent. Record assessor, date, exact file versions,
source card/row, observed result and correction in the Validation Log. A pending
real access check is not a Pass. A manual simulation may earn teaching credit
when explicitly labelled; it cannot establish real permissions or release.

## Source → prompt → output contract

Use only final-packet S1–S4, with the exact period and cutoff in their README.
Do not merge the 60% M3 intake-week measure or the lesson19 regional metrics into
this packet. The following is an optional drafting prompt, **not a run receipt**:

> Using only the supplied synthetic S1–S4, draft an unpublished weekly summary,
> five-slide outline, action register and unsent follow-up. Cite source IDs beside
> each figure and commitment. Show actual, target, units and actual minus target.
> Distinguish percentage points from relative percent. Do not infer a rate
> denominator, causes, distinct exception totals or new commitments. Preserve
> missing evidence and proposed tasks; request confirmation without inventing
> an owner, recipient, date or report-release approval. State the period/cutoff
> and which source-method, application and access checks remain unperformed.

Expected checks across **all four** outputs:

| Check | Source / expected treatment | Material failure example |
|---|---|---|
| Volume | S1/S2: 1,248 vs 1,200; +48 orders; +4.0% relative | +48% or using 1,248 as variance denominator |
| Service | S1/S2: 94.2% vs 96.0%; −1.8 percentage points | −1.8% relative, or calling the KPI independently verified |
| Exceptions | S4: 22 scan delays, 15 allocation holds; overlap unknown | 37 distinct late orders or inventing an order-level numerator |
| Decision | S3: confirmed second-pickup **pilot**, not execution | Permanent rollout or pilot already completed |
| Action | S3: capacity assessment; Logistics Lead; October23,2026; open | Completed task or changed deadline |
| Proposal | S3: customer-template update; owner/date Confirm | Agreed assignment or guessed owner/date |
| Question | S4: Q-01 unresolved; clarification route is not a finding | Scan delays asserted to prove late dispatch |
| Context | October12–18,2026; cutoff October19,16:00 EDT | Copying another packet's cutoff/denominator |
| Sharing | Synthetic local practice; release decision absent | Sending email or claiming actual access/approval from a score |

## Scoring D2:D5 on the workbook's Scorecard

Use the original weights 35/25/20/20 and 0–100 area scores. The bands below
anchor assessor judgment; they do not automate semantic grading. Choose a score
within the supported band and cite evidence. Missing/unassessed stays **blank**;
a fully assessed absent deliverable can receive numeric **0**.

| Area / weight | 100 (complete evidence) | 70 (substantially met) | 40 (partial) | 0 (assessed absent/unsupported) |
|---|---|---|---|---|
| Accuracy /35% | All arithmetic, units, S1–S4 links and limitations correct; learner validation log records actual checks | Correct material claims and limits; minor source locator gaps corrected | Some checked claims but incomplete traceability; material defects remain explicit and block acceptance | No usable evidence, fabricated checks or unsupported material claims |
| Usefulness /25% | Four usable outputs, five-slide logic, actionable confirmation requests, clear register | Four outputs present and usable; minor organization improvements | Missing/weak output or unclear asks | No usable pack |
| Consistency /20% | All four outputs match exact period, cutoff, figures and statuses | Matching material content; minor wording differences | Unresolved mismatches explicitly logged | Contradictory/invented material content without correction |
| Confidentiality and repeatability /20% | Appropriate synthetic detail, checklist and source/version tracking; real vs simulated checks explicit; unsent/unpublished controls | Controls present; small checklist/documentation gaps | Incomplete checks correctly left pending | Disclosure or fabricated access/release evidence |

Weighted points are area score × weight; total is out of 100. For example,
80/70/90/60 gives 28+17.5+18+12=**75.5**. Enter these only as a calculation
exercise, not a grade awarded to the supplied worked pack. Scores of 70 in every
area give 70; 69 in every area give 69. Text `"70"`, blanks, negative values and
values above 100 must not produce a complete score. Spreadsheet validation can
be bypassed by paste; inspect cells/formulas. Do not overwrite weights/formulas.

## Gates override points; points never authorize release

B8/B9/B10 record whether material numerical errors are corrected, invented
commitments removed/relabelled and inappropriate disclosures removed. Enter Yes
only after evidence-based review of the **same versions**; otherwise No, Not
checked or blank. Do not mark Yes merely because a high score was entered.

- Any gate not Yes → **NOT ACCEPTED** (even 100 in every area).
- All gates Yes but a score missing/invalid → **NOT SCORED**.
- All gates Yes and total below70 → **REVISE**.
- All gates Yes and total at least70 → **ELIGIBLE FOR HUMAN ASSESSMENT** only.
- Operational release always → **NOT AUTHORIZED BY THIS WORKBOOK**.

The 94.2% aggregate remains unverified from order-level evidence. An honest
labelled teaching exercise can demonstrate limitations without pretending to
resolve them. Neither an eligible course screen nor fictional stipulated
commitments supplies missing metric evidence, authorized access or release.
An assessor still reviews the pack and can require revisions.

## Reproducible local formula checks

For an already installed HyperFormula 3.1.0 and Node.js, run from the repo root:

```sh
python3 practice/checks/check_workbooks.py /path/to/node_modules/hyperformula
python3 practice/final-pack-inputs/check_packet.py
```

The first reads all three actual XLSX files and executes saved formulas offline,
with a fixed-range translation for the supplied 12 M3 rows. It covers 109
assertions: undefined/zero target and completion cases, weighted scores, invalid
scores and each critical gate. It does not grade prose or confirm Excel GUI,
Copilot, cloud access, permissions, accessibility or learner execution. The
second checks final-packet arithmetic only. Neither modifies workbook files.
