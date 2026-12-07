# A recorded decision may be a rejection

Read the teaching clarification appended to the source notes, review worksheet
and reviewed draft. Their saved historical wording is retained above it; the
clarification is not a fabricated approval from the fictional supervisor.

Practice: an order for 6,000 has a current register entry saying Rejected. Explain
why a presence-only check could wrongly pass and why the order must not release.
Repeat with Pending, the wrong order version, and an unauthorized decision-maker.
Check a manual address override even below 5,000. Priority notification alone is
not approval. Exactly 5,000 does not exceed the stated threshold, but an override
still requires approval and all other eligibility checks still apply.

Run `python check_release.py` with Python 3.9 or later (standard library only).
The synthetic reference tests approval outcome, identity/version and role claims,
boundaries and blocking conditions. Its boolean flags are exercise inputs, not
authenticated authority, real register evidence, or an application integration.
It does not change OrderFlow, approve orders or replace the procedure owner's
review. Invalid/missing inputs fail closed in this companion; real exceptions
need the authorized owner's decision rather than guessed permission.
