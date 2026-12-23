# Summer — supervised Nextdoor consultation queue

This feature adds an OFFLINE working lead/conversation queue. It does not add a
live Nextdoor sender, continuously monitored inbox, or Cal.com booking client.
No customers are contacted when these commands run. No paid dependency is added.
The legacy `agent.py` reader is retained but its browser output is not automatically
imported: it currently extracts feed fragments rather than verified per-post records.

## Run locally (Python 3.9+; timezone data may be needed by legacy agent on Windows)
From `agent-laptop`:

```sh
python -m unittest -v test_lead_workflow.py
python lead_workflow.py --help
python lead_workflow.py import-post reviewed-post.json
python lead_workflow.py draft 1
python lead_workflow.py queue
python lead_workflow.py stats
```

`reviewed-post.json` contains an actual reviewed post, not dummy data:
- `url`: exact individual HTTPS Nextdoor post link, NOT the general feed or profile.
- `author`: displayed post author, manually checked.
- `text`: exact service request, kept locally.
- `job_zip`: five-digit JOB location confirmed by the customer; omit when unknown.
- `service`: optional reviewed category from `SERVICE_TERMS`; otherwise keyword match.

Equivalent entry point: `python agent.py workflow <command>`.
The default SQLite file is `agent-laptop/data/summer_leads.sqlite`; back it up
privately. Never commit the database, browser profile, credentials, or real messages.

## Continue an interested conversation

```sh
python lead_workflow.py record-manual-send 1 --evidence "Owner manually posted reviewed draft"
python lead_workflow.py inbound 1 customer-reply.txt
python lead_workflow.py zip 1 32703
python lead_workflow.py draft 1
python lead_workflow.py show 1
```

A DM draft additionally needs an invitation/inbound-DM evidence record entered by
the owner using `inbound ... --dm-evidence "<actual invitation>"`, then `draft 1
--channel dm`. This evidence is not inferred from someone posting publicly.
The queue never sends or authorizes a send. Record a manual send only AFTER the
owner has actually sent that exact reviewed draft. New replies invalidate stale
drafts; opt-outs cancel pending drafts and stop further drafting.

## Booking, outcome, and measurement

```sh
python lead_workflow.py booking-reference 1 ACTUAL_CAL_UID --consent "<actual client agreement>"
python lead_workflow.py outcome 1 won --reason "<verified business outcome>"
python lead_workflow.py payment 1 AMOUNT_IN_CENTS --reference ACTUAL_RECEIPT_ID --evidence "<receipt evidence>"
```

These are command templates: replace uppercase values with real reviewed data.
A booking reference is PENDING EXTERNAL VERIFICATION and is never counted as a
system-verified consultation. Actual Cal.com API confirmation/cancellation handling
must be integrated separately. Won jobs are not revenue; only explicit owner-entered
payment receipts enter the separately labeled owner-recorded revenue total. Duplicate
receipt IDs are rejected. Refunds/cost/profit reconciliation are not implemented.

## Readiness
22 automated offline tests cover qualification, duplicate prevention, privacy/URL
checks, DM invitation gates, opt-outs, booking evidence, CLI, and receipt deduplication.
They are not a live Nextdoor/browser/Cal.com test. No prices are loaded. Preserve
owner review for commercial-policy conflicts and regulated work. Read SOUL.md and
SERVICES.md. This branch is not merged or installed on the owner's laptop.
