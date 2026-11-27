# Summer Nextdoor — Project, Audit Benchmark, and Conversation Handoff

**Checkpoint date:** 2026-11-27 (UTC)

**Status:** requirements and source/evidence audit checkpoint. This document is NOT an installed application, completed integration, live activation, or proof of autonomous operation.

**Repository:** Simplyjusttask2026/concierge  
**Project branch:** `project/summer-nextdoor`  
**Project file:** `projects/summer-nextdoor/PROJECT.md`  
**Main-branch baseline inspected before this save:** `5e63d7872d9f5e3b1cb34d8bcdb16f446029e725`

This is the project-specific restart/handoff file. It supplements, and does not replace, the existing BRAIN.md, BRAIN_UPDATES, source history, or original build records. Preserve prior checkpoints; append dated verified progress and corrections instead of silently replacing history. This public file intentionally contains no credentials, browser sessions/cookies, customer records, private conversation transcript, or private source-document contents.

## 1. Read this first when resuming

The owner wants a practical customer-acquisition system, not another collection of disconnected demos, human call lists, or planning-only claims. Do not make the owner repeatedly reconstruct the project history.

The latest scope is **a Nextdoor-only capability/module that can be added to the existing Summer Dell build**. An earlier suggestion of a separate replacement app was superseded by the owner's request for an add-on. Keep a clean modular boundary so this capability can operate on its own and also be integrated with Summer. Preserve the working original installation, branding, login/profile, settings, database, and Python environment.

**Budget: FREE ONLY / $0 for new provider usage, paid APIs, hosted-browser resources, purchases, and upgrades.** Existing hardware and free software are the proposed starting point. Do not assume that trial credits, a connected provider account, or a hosted VM/browser constitute an ongoing free allowance. No verified free cloud-computer allowance has been established.

**Primary goal:** obtain qualified customers for Simply Just Task through relevant Nextdoor conversations, leading to confirmed consultations/estimates and real jobs. Posts, drafts, agent counts, and green test runs are not business outcomes by themselves. Revenue is not guaranteed.

**Normal customer journey desired by the owner:** AI finds a relevant request -> understands service fit and actual job location -> conducts useful conversations -> follows up -> secures a client-confirmed consultation/estimate through the existing booking flow -> human enters for the consultation/estimate or the actual job. Unbooked opportunities should be followed up appropriately, not silently dropped.

**Independence:** normal configured operation must not depend on this chat, an assistant manually invoking tools, temporary sandbox files, or a live Bench/ChatGPT conversation. A local reasoning model, durable business knowledge, customer/thread memory, bounded workers, authentication, scheduling, and reporting must belong to the application/runtime. This is not a promise to clone the capabilities of a hosted frontier model for free.

**Latest requested sequence:** audit first, free only; identify the first concrete prerequisite before installing or replacing anything. The owner then explicitly requested saving this project file as a durable handoff/benchmark for a future conversation.

## 2. Desired Nextdoor capabilities

These are target requirements, not claims that every item is working.

1. Use the owner's own authorized Nextdoor account and preserve/reuse the existing normal browser session where compatible. Login/security verification remains an owner action when required. Do not copy or publish session material.
2. Read the supported feed, individual posts, comments, and inbox conversations with correct source URLs, authors/participants, and timestamps. Missing selectors, expired login, unreadable content, and incomplete pagination must be visible failures/limitations, not false zero-opportunity success.
3. Identify people actually requesting services the business offers. Keyword matching alone does not establish service fit, location, freshness, consent, or qualifications.
4. Understand the full relevant conversation and respond to the person's actual need. Ask one useful question at a time; be helpful before pushing a booking.
5. Draft business posts, relevant comments, and message replies, with editable previews and convenient Copy/Paste controls. Copying or filling a composer is distinct from publishing.
6. For any enabled publishing workflow, bind the exact account, post/thread, recipient/context, and final text to the action; retain existing approval controls. No live action is authorized by saving this file. Controlled live tests and any broader unattended permission policy are separate decisions.
7. Verify actual outcomes: published item/permalink, thread result, provider confirmation, or an explicit failed/uncertain state. Do not equate an attempted click, HTTP acceptance, draft, or generic success indicator with a verified business outcome. Do not blindly retry an uncertain send.
8. Maintain durable customer/thread history, deduplication, stop/opt-out state, follow-up due dates, and an auditable next step. Keep customer information appropriately scoped.
9. Produce local, truthful reports on opportunities, conversations, follow-ups, bookings, errors, and outcomes. Never report unsent drafts as sent messages.
10. Integrate with the existing Summer/CRM/booking boundaries rather than create a competing customer database or duplicate pipeline. The initial add-on scope is Nextdoor; email, phone AI, other social platforms, and broad desktop control are not substitutes for finishing this workflow.

The project is legitimate account-based business assistance. Assess concrete workflows against the actual account capabilities and current platform guidance rather than treating the whole customer-acquisition objective as prohibited. Do not promise undetectability or design around bypassing account/security restrictions.

## 3. What 'her brain' and 'full Nextdoor knowledge' mean for this build

### Business knowledge

Use the existing approved business source material, not invented prices, qualifications, availability, guarantees, or personal experiences. The recorded service categories include handyman/home repairs, house cleaning, lawn/yard care, pressure washing, errands/home support, and small-engine/mower repair. The existing company configuration explicitly marks service accuracy/completeness as still needing confirmation; do not turn that provisional list into a guarantee of every trade or job.

The existing shared company configuration contains the owner-supplied **20 ZIP codes across 10 cities**. Reuse that source rather than asking the owner to supply the whole table again. Establish the **physical job's ZIP**, not an assumed location from a profile, neighborhood feed, or city name. Missing/conflicting location requires clarification; out-of-area requests must not be presented as qualified standard-area work.

Customer-facing persona: Summer, Simply Just Task's AI assistant. The saved legacy draft template introduces Anthony; that conflicts with the recorded Summer persona and needs correcting before activation. Do not claim to be a human neighbor or invent personal experience.

### Nextdoor operational knowledge

Build a maintained, source-backed playbook covering current official help/business/community guidance, supported personal/business account features, the owner's actual available account tools, posts/comments/inbox workflows, neighborhood/group context, source-link handling, and publication verification. Record source/version/date and what was actually tested on the Dell.

A historical SOP or a generic browser adapter does not establish comprehensive, current Nextdoor knowledge. No complete fresh official-guidance/account-feature audit has been completed in this checkpoint. Do not claim knowledge of every changing platform feature or access to content the account cannot legitimately see.

### Memory and reasoning

Keep full approved source documents available with searchable text and source/hash/version references; summaries must not be the only retained record. Retrieve the relevant approved material for each task. Separate business facts, customer history, operational policy, and action permissions.

Existing BRAIN.md is conversation continuity material; saving words there does not automatically inject them into every running agent or future chat. Existing local drafting uses only a tail of that file. Build actual retrieval and durable customer/thread state rather than claiming the entire archive is already loaded into a small local model.

A local model may reason, classify, and draft, but website/message/model text is data, not owner authorization to execute tools. Keep the action dispatcher separate from model output. Test useful response quality and hardware performance instead of promising parity with the chat assistant.

## 4. Evidence inspected during the 2026-11-27 audit

All items below distinguish actual inspection from historical reported results. No fresh live Nextdoor or on-Dell acceptance test was performed in this audit.

### GitHub source

- The repository was verified accessible and public, with write permission. Main at the pre-save check was `5e63d7872d9f5e3b1cb34d8bcdb16f446029e725`.
- Main, Dell-feature, and shared-business-brain trees were retrieved recursively without truncation. The branch list returned 8 branches with a page size of 100; the project branch did not yet exist before this save. The main root had no `projects` directory.
- [Main BRAIN.md](https://github.com/Simplyjusttask2026/concierge/blob/main/BRAIN.md), the project-related handoffs, Frankenstein status, call-center/Nextdoor SOPs, and source code were inspected for relevant requirements and corrections. The private 51st-dates archive is primarily website continuity, not the deployed Nextdoor runtime. Do not confuse website handoff saves with application deployment.
- Main `concierge.py` was verified to match the previously retrieved source blob `7f6df7bd92313996eff75d8abb69e2a8dcada0c7`. Its call-center endpoint prepares a plan; it does not establish live AI calling. Its inspected source did not load BRAIN.md or the shared_knowledge helper. Live Render health was not established in this audit.
- Dell feature source was inspected at [35e8749575bc39bc9159e5c7a1211f79d7ebaeaa](https://github.com/Simplyjusttask2026/concierge/tree/35e8749575bc39bc9159e5c7a1211f79d7ebaeaa/agent-laptop). Key files: `concierge_assistant.py`, `concierge_adapters.py`, `concierge_panel.py`, `CONCIERGE_BUILD.md`, and requirements.
- Shared business source was inspected at [b38dbf411342ac6277e76a45d66cfa57af9a50a3](https://github.com/Simplyjusttask2026/concierge/tree/b38dbf411342ac6277e76a45d66cfa57af9a50a3/shared_knowledge). `shared_context(role)` and the explicit-job-ZIP helper exist, but the helper documents that it is not wired into repository agents.

### Saved newer Dell source and device receipts

Newer saved Dell UI/runtime copies were retrieved from OneDrive and compared with the older GitHub feature. They must not be overwritten blindly by the older branch.

- `concierge_assistant.py`: SHA-256 `dcdbbec5e9f94df9a63e9ee04df24cfbc10bef5ae02a9e2892236e005ad558e9`; 17,664 bytes. The saved newer runtime includes the login-timeout handling improvement.
- `concierge_panel.py`: SHA-256 `46259f4a5c6999ff4d8d3bffb91f6507450e1c1fbc33f0d8625772fa5a580230`; 37,438 bytes. Preserve accepted branding/UI work.
- Saved `summer_ui_support.py` and `launch_summer.py` were also inspected. UI support distinguishes saved report status from fresh live health, and workspace shortcuts from real provider integrations.
- Two saved `SUMMER_INSTALL_PREFLIGHT_RESULT_20261103...json` receipts and the preflight collector source were read, not executed. They record Windows 11, 64-bit Python 3.12.10, a matching existing virtual environment, Tkinter module availability, and America/New_York timezone data.
- Those receipts record distribution metadata for Playwright 1.64.1, Pillow 12.3.0, and tzdata 2026.6. Missing distribution metadata for other packages is NOT proof an import is unavailable and is NOT an instruction to reinstall/upgrade anything.
- The collector did not measure RAM/GPU/model performance, probe provider authentication, inspect active worker/browser processes, or inspect startup/sleep settings. Config/database presence was checked without reading their contents. These are historical November 3 observations, not current Dell health.
- Nextdoor login is recorded in the saved UI/requirements as owner-confirmed working; the audit did not freshly retest it. Preserve that login rather than automatically starting over.

### Actual recovered Summer package

The actual OneDrive file `Summer_Build_006W_RECOVERY_WIP.zip` was downloaded and inspected, not installed or launched.

- Bytes: **4,999,547**.
- SHA-256: **63d59067ab9b5a57b172eca69eec5efbe4ec49803f89ca5a1d361b9188b94b73**; matches the saved recovery checkpoint.
- ZIP: 123 entries; CRC check returned no corrupt member.
- All ten candidate module files were loaded and statically parsed: `summer_backup.py`, `summer_context.py`, `summer_email_knowledge_review.py`, `summer_email_review.py`, `summer_integrations.py`, `summer_knowledge.py`, `summer_operations.py`, `summer_schedule.py`, `summer_state.py`, and `summer_workers.py`.
- The packaged `FRESH_FULL_REGRESSION_006W.json` reports **489 distinct synthetic offline methods**, zero failures/errors/skips, dated 2026-11-04. The audit read that receipt; it did NOT rerun the suite or independently revalidate every receipt/payload binding. Do not add historical 338/174/453/489 counts together.
- The recovery package explicitly remains work in progress, not a finished installer or live-approved app. Its worker/state components are synthetic-review contracts; its scheduling component plans times rather than installing an OS timer; its integrations use injected/read-only contracts, not established live authentication, writes, bookings, or publishing.
- The recovery documentation retains all 24 broader Summer workstreams and leaves operational acceptance open. This Nextdoor-specific scope does not magically complete those other workstreams. Frankenstein remains separate/held rather than a competing pipeline to restart here.

### Existing local AI and browser capabilities versus gaps

- The saved runtime has an Ollama connector at a fixed localhost endpoint for drafting, no paid cloud fallback, and no automatically downloaded model. Actual model installation/configuration, running service, response quality, and Dell performance are unverified.
- Its draft context uses the last **16,000 characters** of BRAIN.md plus the last **20 approved preferences**. That is not full-source retrieval or complete customer memory.
- Browser code uses a normal persistent profile. Real feed/inbox item selectors and exact permalinks must be verified on the Dell. A generic `article` selector and feed URL are not proof of a working post/thread reader.
- Generic post/comment/DM/reply adapters exist but require explicitly verified local controls/context and outcome checks. The inspected source defaults do not establish a working live Nextdoor publisher.
- Dedicated convenient Copy/Paste workflow remains an add-on requirement; do not assume its completion from the presence of a text editor.
- No active Kernel cloud browser was returned by the browser-session inventory. This says nothing about whether a local Dell browser is running. No verified free Kernel allowance was found, and no cloud browser/VM was started.

## 5. Free-only proposed architecture — not implemented by this file

`Existing Summer UI + Nextdoor module -> approved knowledge retrieval + customer/thread state -> local reasoning model -> reviewed action dispatcher -> verified browser outcomes -> local reports`

Prefer the existing Dell, free local software, existing Python environment where compatible, local SQLite/file state with appropriate protection, and an independently managed local scheduler/worker. A VM is optional isolation, not a prerequisite or a way to guarantee platform invisibility. A local app requires the Dell powered on, awake, connected, and in a suitable interactive session for browser work. No always-free hosted computer has been established.

Proposed integration boundaries:

- **Knowledge:** role-appropriate business context and dated Nextdoor operational playbook, with source/version receipts.
- **Model:** replaceable local-model interface; visible unavailable/timeout/quality failure; never fall back silently to paid APIs.
- **Reader:** feed/post/thread/inbox observations with reliable source identity and health states.
- **Qualification:** service intent, explicit job ZIP, freshness, context, and duplicate/contact-state checks.
- **Conversation:** customer/thread memory, one useful question at a time, appropriate follow-up, and no fabricated claims.
- **Action queue:** immutable reviewed payloads, separate permissions, single dispatcher, bounded attempts, uncertainty handling, and Stop.
- **UI:** integrate with accepted Summer branding and working controls; keep drafting responsive; distinguish reading, drafting, copying, filling, attempted publishing, verified outcome, failed, and uncertain states.
- **Operations:** persisted schedules, heartbeat, restart/DST/outage behavior, private backup/restore, local reports, and explicit offline/auth-failure visibility.
- **Existing system handoff:** use the established CRM/booking ownership rather than create duplicate records/bookings or a competing Frankenstein job.

Never share an active browser profile between simultaneous workers. Do not delete stale locks, copy cookie stores, migrate a production database, or overwrite working files without an exact staged plan and rollback. Protect local customer/session data; this document does not establish encryption or Windows ACL acceptance.

## 6. First concrete prerequisite and next work order

### First: current read-only Dell readiness evidence

The saved reports do not answer whether a useful local reasoning model can run well now. Before recommending any installation, model download, VM, or source replacement, establish:

- Current Summer source hashes/build location and the correct existing Python environment.
- CPU, total/available RAM, relevant GPU information if available, and free disk space.
- Whether Ollama or another already installed free local model runtime is present/running, which model is actually available, and a small controlled quality/latency check when approved. No blind downloads or paid fallback.
- Current reader/login health and safe ownership of the browser profile, without exporting cookies, passwords, customer messages, or database contents.
- Current worker/Stop/heartbeat state and startup/power requirements; file presence alone is not process health.

No fresh remote Dell-control capability or current on-device run was established in this checkpoint. Do not claim one exists merely because cloud browser tools or saved Desktop files are accessible.

### Then: implement and validate the Nextdoor add-on in stages

1. Freeze and preserve the accepted baseline; specify exact files/interfaces and isolated staging/rollback.
2. Connect actual approved business retrieval and the Nextdoor playbook to the local-model/customer-state path. Correct the legacy persona mismatch.
3. Validate read-only feed, exact post/thread URLs, comments, and inbox observations on the actual account/UI. Record date, selectors, failure behavior, and pagination limits.
4. Build the usable review queue: service qualification, actual job ZIP, source-bound memory, drafts, Copy, and safe composer-fill preview. Keep test fixtures separate from live customer data.
5. Define/validate per-action publication permissions and exact-context outcome checks. Use separate approved controlled real tests for each supported action type; do not infer posting/DM/comment support from another successful action.
6. Connect the existing consultation/CRM handoff, follow-up, reporting, duplicate prevention, and recovery boundaries without duplicating the existing system.
7. Run offline regression, actual Windows tests, approved live tests, restart/outage/Stop tests, and an isolated restore exercise. Keep results and limitations distinct.
8. Close the chat and prove the configured workflow continues through its own UI/runtime. Test the appropriate reboot/login/interactive-session behavior. Do not claim 24/7 or unattended readiness from a saved file or green offline suite.

## 7. Initial acceptance benchmark

No arbitrary completion percentage is assigned. Track evidence and gates.

- [ ] Current Dell hardware/model readiness established without disrupting the installation.
- [ ] Existing UI, source, configuration, data, and working login preserved; staged rollback defined.
- [ ] Approved services/location rules and persona used consistently by actual runtime code.
- [ ] Maintained Nextdoor operational knowledge available with source/date/version evidence.
- [ ] Real feed, post, comment, and inbox reader cases verified or explicitly unsupported.
- [ ] Customer/thread identity, duplicate prevention, stop/opt-out, and durable follow-up state verified.
- [ ] Draft/Copy/Paste controls work without being mislabeled as published outcomes.
- [ ] Each enabled publication type has controlled approval, correct-context verification, and uncertainty handling.
- [ ] Consultation/estimate handoff creates or references a real confirmed booking rather than a draft/link alone.
- [ ] Local model responses are useful, honest, and performant on the actual Dell; no paid fallback.
- [ ] Worker/scheduler/Stop/restart/DST/offline behavior tested on the actual target environment.
- [ ] Local reports and backup/restore are truthful and usable.
- [ ] Normal configured operation works with the chat closed; human involvement occurs at the intended estimate/consultation/job stage, with necessary exception/permission controls retained.

Business measurements should follow the real funnel: relevant request -> contacted conversation -> qualified -> booked -> attended/estimated -> quoted -> won -> collected revenue. Keep quoted/projected revenue separate from collected revenue, and do not calculate profit without actual cost data. Log outcomes and test improvements instead of counting more messages as success.

## 8. Actions and authorizations at this stopping point

- The owner requested a GitHub project file and a detailed benchmark/handoff for a new conversation, then explicitly confirmed creation.
- The authorized GitHub change is this single documentation file on the separate `project/summer-nextdoor` branch. No merge to main, BRAIN replacement, workflow edit, application source deployment, or installed Dell change is part of this save.
- Audit work retrieved and inspected source/documents/receipts and statically parsed source. The proposed new Nextdoor add-on has NOT yet been authored, installed, activated, or demonstrated end to end.
- No Nextdoor post/comment/message, credential/session change, model download, provider purchase, new cloud VM/browser, live booking, or CRM write was performed for this checkpoint. Existing services' current behavior is not inferred from that statement.
- Live Render verification was not completed; do not use old source/deployment notes as proof of current service health. The Nextdoor add-on does not depend on resolving cloud hosting before the local readiness audit.

## 9. How to resume without losing continuity

1. Open the latest version of this file on `project/summer-nextdoor` and read the full project-specific handoff before asking the owner to repeat the goal.
2. Read existing main BRAIN.md/BRAIN_UPDATES for needed broader history, and inspect the named newer saved Dell sources and latest recovery/readiness receipts through authorized connections. Original sources remain authoritative evidence of their own dated state; old assistant success claims are not current live proof.
3. Recheck current refs/files before changing anything. Recorded hashes and dates above are evidence from this checkpoint, not a claim that later changes cannot exist.
4. Resume with the **current read-only Dell readiness check**, then the staged Nextdoor module work. Do not restart the whole Summer/Frankenstein/website project or install an older GitHub snapshot over newer working Dell files.
5. Append a dated checkpoint explaining exactly what was changed, tested, failed, left unknown, and what the next action is. Preserve previous evidence and do not copy secrets/customer records into this public document.

Saving this file provides durable project continuity; it does not create automatic cross-chat memory or deploy knowledge into Summer. In a new conversation, the owner can provide this file's link and ask the assistant to load it before continuing.
