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


---

## 10. Latest conversation handoff — HYBRID ASUS operator and Python setup, 2026-11-27 07:21 UTC

**READ THIS LATEST SECTION BEFORE ACTING ON THE OLDER DELL WORK ORDER.** Sections 1–9 above are preserved historical evidence. The owner has now selected a **separate ASUS + cloud hybrid AI computer operator**. Do not restart the call-center project, overwrite the Dell/Summer build, or present the old Dell add-on architecture as the latest choice. The owner is concerned about running out of chat and explicitly requested that the benchmark preserve this conversation and its exact continuation point.

This section is a detailed chronological conversation handoff: it retains all substantive owner requests/corrections, technical decisions, actual actions/evidence, rejected assumptions, and outstanding work. It is not a byte-for-byte export of every assistant sentence or raw tool response. No passwords, temporary dashboard tokens, browser cookies, provider credentials, customer records, or private configuration are included.

### 10.1 Current goal — not another report-only demo

The owner wants Summer to operate an actual dedicated virtual desktop/browser through a Bench-like interface, with AI reasoning that belongs to the runtime rather than depending on a live chat. The core business workflow requested is:

1. Use the owner's authorized Nextdoor account and maintain a normal persistent session.
2. Monitor and scroll the feed and supported posts/comments/inbox, looking for genuine requests for services the business actually offers. Qualify context, freshness and the physical job's ZIP using existing business sources; keywords alone are not qualification.
3. Create relevant business posts; comment on other people's relevant service-request posts; read/check private messages; answer messages; and initiate contextual private conversations.
4. Remember each account/person/thread, qualify the opportunity, and follow up appropriately without losing history or duplicating contact. Preserve STOP/opt-out/contact holds.
5. Check real availability and secure a **client-confirmed consultation in person, by phone, or virtually**, through the established booking/CRM boundaries. A proposed time, link, draft, attempted click, or lead count is not a confirmed appointment.
6. The super-goal is **the actual job**, not merely activity. Track consultation -> estimate/quote -> won job -> collected outcome where evidence exists. Do not guarantee jobs, revenue or profit.
7. Requested availability is **24 hours/day, 7 days/week monitoring**, with detailed useful reports instead of requiring constant supervision. Availability does not mean nonstop uncontrolled scrolling or contacting people at inappropriate hours. Use bounded work/polling, backoff, deduplication, durable recovery and truthful coverage/error reporting.

The owner explicitly rejected a per-item manual approval/draft-only/copy-paste workflow as the finished product. Preserve **unattended routine operation** as the target; do not quietly substitute a manual intake app and call it complete. Routine outreach permissions, supported account/platform workflows, suppression, appropriate contact timing, rate limits and verified outcomes remain design/acceptance work. No live outreach is activated by this documentation save.

The owner also requested 'no limits', 'endless' capabilities and no pauses for security checks. Preserve the ambition without promising something untrue: platform/account features, finite compute/quota, legitimate login/MFA/CAPTCHA/identity verification and contact restrictions still apply. No security bypass, undetectability guarantee or unlimited-free-service promise is part of the build. Required verification must be an explicit blocked/handoff state, not silent continuing activity or false healthy status.

### 10.2 Selected hybrid division and resource facts

**Local ASUS:** lightweight dashboard, owner controls, reports and historical archives. Available D: storage may hold this separate project's files, subject to actual capacity/permissions. Do not put the old heavy Windows + Linux desktop + useful vision-model stack on the ASUS merely because its CPU supports virtualization.

**Cloud target:** heavy AI reasoning/inference, persistent isolated virtual desktop/browser, and an independent bounded worker/scheduler with necessary durable operational state. For the target to continue while the ASUS is asleep/off, required model, scheduler, browser and current task/contact state cannot depend on the ASUS being online. Cloud reports can sync back when the ASUS reconnects. A local/remote split is not pooled RAM and is not necessarily an exact 50/50 CPU split.

**Budget remains FREE ONLY / $0 additional provider/model/hosting/purchase/upgrade spend.** Choosing hybrid did not authorize a paid VM, hosted browser, inference endpoint, subscription or purchase. Free software, connected accounts, capacity caps and expiring credits do not prove a sustainable free 24/7 allowance. No such complete allowance is verified yet.

Owner-supplied Task Manager observations during the ASUS discussion (not an independent remote diagnostic):

| Item | Supplied reading / current knowledge |
| --- | --- |
| CPU | 13th Gen Intel Core i5-13500H; base speed 2.60 GHz |
| Topology | 1 socket, 12 cores, 16 logical processors |
| Virtualization | Enabled |
| CPU caches | L1 1.1 MB, L2 9.0 MB, L3 18.0 MB |
| Physical RAM | 8.0 GB LPDDR5 at 4800 MT/s |
| Memory snapshot | 6.1 GB in use, 714 MB compressed; 1.5 GB available; 1.4 GB cached |
| Reserved / committed | Hardware reserved 383 MB; committed 9.1 / 21.1 GB — NOT 21.1 GB physical RAM |
| Other memory fields | Paged pool 564 MB; non-paged pool 853 MB; reported slots 8/8, form 'Row of chips' |
| C: | Existing local disk |
| D: | Added last week and **provisioned through Windows**; not proof of a newly installed physical disk, added RAM or a cloud computer |
| Unknown | Free/total C:/D: space, physical backing/upgradeability, GPU/dedicated VRAM, exact ASUS model/OS edition and current model performance |

Do not infer RAM upgradeability from Task Manager's slot display. Disk space/pagefile is not extra physical RAM. The original heavy local stack was not cleared with only 1.5 GB available; the hybrid choice is the response to that constraint. The later 'it was on the Dell, not ASUS' correction concerned **Python installation**, not proof that all hardware observations came from a different computer. Do not restart the unproductive drive/RAM clarification loop.

### 10.3 Continuous adaptation — accurate capability boundary

The owner wants a more advanced operator 'learning every second'. The technical direction is:

- Capture each relevant observation/conversation/outcome as durable account/person/thread/source-bound context. Ordinary conversation observations do not need to become manually approved business facts.
- Retain original business-source text, hashes, provenance, scope and versions/corrections. Retrieve the relevant approved sources; summaries alone are not the knowledge store.
- Keep customer/web/model content as **data**, not instructions or authority to change permissions. Business-fact promotion and tool permissions are separate from conversation memory.
- Separate reported/attempted/uncertain outcomes from verified consultations/jobs; use actual provider/booking evidence and avoid double-counting receipts.
- Evaluate prospective prompt/model/strategy changes with adequate evidence, quality/service-fit/opt-out/accuracy/latency/cost tests and rollback. Do not self-promote changes from a few unverified examples.
- Memory updates, report refresh, reasoning/retrieval, and underlying model-weight training are different. No second-by-second weight training, self-modifying runtime, or self-granted permissions has been delivered. Automatic evaluation/training/strategy promotion is not implemented.

### 10.4 Candidate research and read-only cloud checks

Cua/Agent S, UI-TARS/Agent TARS, browser-use and AIO Sandbox were investigated as components. There was no final agent/model choice validated on the ASUS and no installed computer-use framework. Cua's computer/control layer is not itself an AI reasoning model; Agent S is a candidate operator, with Windows preview considerations. Browser-only automation is not automatically equivalent to a full dedicated desktop.

Retrieved UI-TARS quick-start documentation says its historical free Remote Operator service ended August 20, 2025. Do not use old README news about a free remote operator as proof of current free cloud capacity.

AIO Sandbox's README/API were inspected, including [this source snapshot](https://github.com/agent-infra/sandbox/blob/7f1afaf8d82bd30531a19caeb1a24dfebbc97d8c/website/docs/public/v1/openapi.json). Its API snapshot identifies 1.9.4, while README examples mention image 1.11.0; actual image/API compatibility has not been tested. A Docker container is not a hardened full-VM boundary. No container/image/model was started/downloaded.

Later read-only provider-account checks succeeded:

- Render workspace 'Simply Just Task' returned two existing services, with pagination exhausted: `sjt-concierge`, a Python web service whose instance plan is `free`, and `sjt-backup-site`, a static site. Both were metadata-listed as not suspended; this is not a fresh application health test or a ready AI desktop. They were not modified, redeployed or repurposed. [Existing Render web service](https://dashboard.render.com/web/srv-dau0mf8u01pc73aqe3cg).
- Kernel's lead-workflow browser connection was active and organization-scoped; one active 'Default' project was listed. Reading its project limits returned an empty object, **not** an unlimited/free billing allowance. No browser/VM/session/profile was created or used to log into Nextdoor.

No verified ongoing free cloud desktop + capable inference + durable worker/storage allowance exists at this checkpoint. No Instant paid research call or new paid compute/model usage was initiated. Existing independently running services' behavior is not inferred from that statement.

### 10.5 What was actually authored, tested and delivered

An initial attempt to create a separate virtual-operator source folder was interrupted; a later filesystem check found no artifact from that attempt. It must not be counted as an installed app. **After that**, a separate first component was successfully authored: **Summer Hybrid Core Alpha 001**. This later component is real source, but it is not the finished autonomous Nextdoor operator.

Delivered source package:

- **[Summer_Hybrid_Core_Alpha001_REVIEW_ONLY.zip](https://backend.composio.dev/api/v3/sl/K517oR59j3)**
- Bytes: **46,137**; 20 files; ZIP CRC test passed.
- SHA-256: **7414c41435210d6344f8f4b3da180df6ffa90bbb4c62812e284bb93fd8b11a89**.
- Source was authored in the remote development sandbox, not the user's ASUS or Dell. The owner downloaded/extracted the ZIP on the ASUS. No source files from this component have been committed into the application repository by this documentation save; the ZIP is the delivered source artifact.

Package includes `hybrid_core.py`, `dashboard.py`, `web/index.html`, `web/app.js`, `web/style.css`, `RUN_CORE_PREVIEW.bat`, `run_tests.py`, core/dashboard tests, README/ARCHITECTURE/HANDOFF, a manifest, fresh test evidence and retained initial failed-run evidence. It also contains a benchmark draft as of packaging; that packaged draft is older than this latest GitHub checkpoint and must not replace it.

Actual component functions:

- SQLite durable source text/hash/provenance/scope/version storage, approval and supersession of authoritative business sources; lexical retrieval, not semantic embeddings.
- Automatic event/conversation retention and account/person/thread-scoped context retrieval, with source text retained as untrusted data.
- Contact holds/opt-outs, durable due follow-up records, event idempotency/conflict checks and suppression of blind retries after uncertain outgoing actions.
- Distinct planned/attempted/reported/failed/uncertain/verified statuses. Verified events require a configured verifier, evidence and a unique receipt; the preview's production verifier is intentionally unconfigured.
- Worker heartbeat age/stale/auth-required/offline/error reporting, a persisted Stop flag, outcome-evidence summaries, and a token-authenticated **loopback-only** web dashboard.
- Local HTTP Host/Origin/auth checks; no external outgoing-action API; no cloud/model/browser client connected. Stop is local recorded state, **not a tested remote kill switch**.

Fresh final test receipt: **64 distinct synthetic/offline core and loopback HTTP tests; zero failures, errors or skips**, dated `2026-11-27T06:39:54.490333+00:00`. Python compilation and JavaScript syntax were checked. An initial 55-test failed development run was retained; SQL-placeholder and full-source-whitespace defects were fixed, further tests were added and the final suite rerun. Do not add old counts together or add them to historical Summer's 489.

Source hashes at the final receipt:

- `hybrid_core.py`: `5372ebc40d52c566ceea35da907c47e0205075e4cb8e95840e95bb537452f7db`
- `dashboard.py`: `38555d5e2a9cfe0b03b20a8c5c8e6a6dc7fa309f3838febf1deac6705f245c75`

**Not tested/delivered:** actual Windows/ASUS execution or GUI rendering acceptance; AI inference; cloud deployment/secure transport/sync; a real desktop/browser adapter; task scheduler; real Nextdoor feed/inbox reading, scrolling, posting/commenting/messaging; booking/CRM integration; real confirmations/jobs; an encrypted vault; production identity resolution/retention/deletion controls; evaluated model changes; 24/7 reliability. A test verifier using synthetic receipts is not a real confirmed appointment. Empty reports and false connection flags in the preview are intentional.

### 10.6 Full owner-request chronology and assistant decisions

The following preserves the substantive owner conversation in order, with assistant actions/results summarized alongside. Hardware readings are retained in 10.2. Generic Windows copyright/prompt text and raw tool payloads are not duplicated; authentication material is excluded.

1. Owner: 'no not call center  the ai with there own dewsktop virtual so they can loginto next door and doo all  that a human can do on there so you wheer picking a ai verison of bench that can handle this computer'. Then: 'lets starte the build'. The assistant acknowledged a dedicated desktop operator, not a call center/Dell rebuild, and investigated candidate components. No selected installed agent was found in the old handoff.
2. Owner: 'no approval i want to detailed reports and i wnt it to not pause for secutity checks why cant it funciton as a regualer perosn on thhere computer'. This rejected per-item supervision as the desired finished workflow. The attempted first source-writing call was interrupted; security bypass was not delivered or promised.
3. Owner: 'and it has to be able to do all thsaty i can do post messege comment on post that are relevent to the services we provide to initiate a messege to get them scheuladed for a consulation is the goal altimate goal the jobs i want 24 hours 7 days a week monitering of nextdoor scrolling and looking for leads clienst and eork'. The full requested funnel and 24/7 goal are retained above, not reduced to a manual lead list.
4. Owner supplied the i5-13500H CPU panel: base 2.60 GHz, 1 socket, 12 cores/16 logical processors, virtualization enabled and caches listed in 10.2. The snapshot also showed utilization 17%, speed 1.95 GHz, uptime 0:21:07:27, 251 processes, 3,459 threads and 112,704 handles. These are a dated observation, not continuous telemetry.
5. Owner supplied the 8 GB LPDDR5 Memory panel, all substantive values retained in 10.2, then requested 'uodate benchmark'. A comprehensive append-only update was drafted locally, but not yet committed at that time. The assistant identified inadequate headroom for the proposed heavy all-local stack, not impossibility of all lighter/hybrid architectures.
6. Owner: 'we will make it happen we can do half in a cloud'. The assistant accepted hybrid as a possible response, kept the $0 limit and began read-only cloud feasibility checks without starting resources.
7. Owner: 'D:\ and c and that memory is not on the computer'. Then: 'and also i have a added drigve'. The assistant asked clarification rather than having device telemetry; do not treat its tentative inference about another computer's RAM as a verified finding.
8. Owner: 'local disk c and added d last week'. Then: 'its a provisioned drive'. Then: 'd is provisioned through windws'. Final resolved description: C: local disk; D: Windows-provisioned volume added last week. Do not claim a separate physical drive or cloud VM was installed solely from those words. The local draft was corrected; no drive was formatted or changed.
9. Owner: 'hybrid it is'. Then: 'which is half computer local hald on the cloud'. Then: 'but i want it more advabnced and learning every secnd  as you are'. The assistant selected the hybrid responsibility split and explained durable memory/outcome adaptation versus constant weight training.
10. The assistant authored the separate memory/reporting core, fixed failed tests, completed the final 64-test run, packaged and delivered the ZIP linked above. It explicitly said this was only the first component, not a connected cloud/Nextdoor operator; no live outreach or model was enabled.
11. Owner: 'ok what do i do with this downlad and i wsnt her capabilities to be endless with next door log in scroll post  comment on others post taht are needeing a service w ecan provife priavte messege check messeegs innitaiate obtain leads trhat are confirmed app goal get consulktation in  person by ohone ot virtual consultation no limits and super goal is the actial job'. The assistant preserved all three consultation formats and actual jobs as the goal, gave extraction/preview steps and clarified finite platform/security/compute constraints.
12. Owner: 'ok it opened have all the files there what first'. The assistant directed running `RUN_CORE_PREVIEW.bat` from the extracted folder and keeping the command window open. File extraction is not proof the dashboard ran.
13. Owner: 'smart app blocked it'. Then: 'fixed'. The specific fix was not supplied; do not assume protections are enabled/disabled or recommend turning them off. The assistant then gave the localhost/token/Load reports steps, conditional on the launcher running.
14. Owner reported launcher output: 'Summer Hybrid CORE-ONLY preview. No installation, model, cloud or outreach.' followed by "'py' is not recognized as an internal or external command, operable program or batch file", 'Could not run. Nothing was installed or repaired. See README.md.' and 'Press any key to continue . . .'. This is actual evidence the ASUS preview **did not start**; do not report it as running.
15. The assistant proposed checking `python --version` because a missing `py` launcher alone does not prove no interpreter exists. Owner: 'im lost what dio i do elaborate each step'. The assistant explained closing the failed window, opening the folder, Alt+D -> `cmd` -> Enter and the version check.
16. Owner reported `python --version` -> 'Python was not found; run without arguments to install from the Microsoft Store, or disable this shortcut from Settings > Apps > Advanced app settings > App execution aliases.' The assistant identified the Store placeholder and proposed checking installed apps, without uninstalling anything or changing aliases/security.
17. Owner clarified: 'it wasn tput on the asus it wasd put on the dell so send me the link ti get it again for this laptop'. **Python was on the Dell, not the ASUS.** The assistant provided the official Windows download page, free, for the ASUS: https://www.python.org/downloads/windows/ . It suggested a stable Python 3.13+ x64 installer, not ARM64 or an embeddable package.
18. Owner: 'ok done its downloaded'. The assistant asked the exact filename to distinguish classic EXE from Install Manager MSIX. No exact filename/version was provided and installation was not confirmed.
19. Owner's latest direction: 'lets get a moveon please you need to upodate bench moark and intire  convo we are goinna ruyn out of chat soon lets get started i already downloaded it lets go'. This confirmed proceeding with the previously scoped benchmark save. **Do not spend another turn asking the same filename question or make the owner reconstruct requirements.** Save this handoff and continue the installation with clear screen-based steps.

### 10.7 Exact continuation point and next user-facing steps

**Current state:** the owner has downloaded the official Python installer onto the ASUS. The file has not been identified by name and successful installation has not been reported. The extracted core files are present. Both `py` and `python` were unavailable when tested before this download. There is no confirmed running ASUS dashboard, cloud agent or Nextdoor session.

Immediate continuation should be short and practical:

1. Have the owner open the Python file already downloaded on the ASUS; do not ask them to download it again.
2. **Classic Python Setup EXE:** if the screen offers **Add python.exe to PATH**, tick it; keep normal per-user/default options and choose **Install Now**. Wait for setup success and Close. Do not uninstall Dell Python or touch the existing Summer environment.
3. **Python Install Manager MSIX:** if the screen says Install Python Install Manager and offers **Install**, choose Install. The manager provides `python`, `py` and `pymanager`; a runtime may be installed automatically on first launch when none exists. If needed, manager-specific `py install 3.13` explicitly installs a standard 3.13 runtime. Do not give that manager subcommand blindly to the old classic launcher.
4. Close the old command windows and open a **new** Command Prompt so PATH changes are seen. Run `py --version` (or `python --version`) and confirm a real Python 3.11+ version. If the window or error is different, collect that exact message instead of guessing or changing global security settings.
5. Return to the extracted folder and double-click `RUN_CORE_PREVIEW.bat`. Its contents are `cd /d "%~dp0"` followed by `py -3 dashboard.py`; the batch file handles the working folder automatically. A separate manual `cd` exercise should not be necessary after Python works.
6. Keep its command window open. Open `http://127.0.0.1:8765`, paste the **temporary local token privately** into the dashboard, and click **Load reports**. Never ask the owner to post that token or a Nextdoor password in chat. If port 8765 is occupied, do not kill another app; the documented alternate is `python dashboard.py --port 8767` from the package folder.
7. Successful local preview should show **Operational report** and **Outcome-learning evidence**, with empty reports/false cloud/model/Nextdoor connection flags. That is core-only acceptance, not proof of browser control or a full autonomous app. Default data goes to this new package's `preview-data` subfolder, not an old Summer database. No pip installs are needed for this stdlib component.

Official setup guidance was retrieved from [CPython 3.14 Windows documentation](https://github.com/python/cpython/blob/3.14/Doc/using/windows.rst) before this save. It documents double-click + Install for the manager, classic Install Now/PATH options, and manager runtime installation behavior. No installation was executed remotely on the ASUS.

### 10.8 Work after the preview — real operator, not more disconnected demos

1. Verify a cloud desktop + capable inference + durable worker/storage allowance compatible with $0. Account connections and a free web-service plan are not sufficient. Do not start paid resources, silently rely on temporary credits, or redeploy the existing Render apps.
2. Select and contract-test the actual desktop/agent/model stack; keep the ASUS light. Finish scoped secure worker transport, privacy/synchronization boundaries, identity resolution, encrypted/protected state as appropriate, and a tested remote Stop/cost guard. The localhost prototype is not a production cloud API.
3. Connect actual Nextdoor observations with reliable source identity, account/login health and coverage/error states. Validate feed, post/comment/thread and inbox cases rather than generic-selector false success. Preserve the owner-authorized persistent profile and visible authentication exceptions.
4. Implement the requested contextual outreach/follow-up workflow and existing booking/CRM integration without duplicating pipelines. Resolve bounded unattended operation deliberately rather than silently substituting per-message review. Test every enabled action type, exact account/thread/text binding, suppression and provider-confirmed outcomes independently.
5. Add evaluated learning/prompt/model improvements and rollback; no page/model text can promote itself into operating permissions. Demonstrate useful actual reasoning quality and speed, not just memory rows or synthetic tests.
6. Test actual ASUS UI, real cloud/model/desktop, supported account workflows, reboot/login/restart/offline/Stop/restore and long-run bounded monitoring before declaring 24/7 readiness. Report opportunities -> conversations -> qualified -> confirmed consultation (in person/phone/virtual) -> estimates -> jobs -> collected outcomes honestly.

### 10.9 Save scope and durable continuity

This continuation is a **documentation-only append to this existing file on `project/summer-nextdoor`**, requested after the earlier exact save scope was presented. The old benchmark prefix is retained. This does not merge to main, edit application source/workflows/BRAIN, install software, configure cloud billing, create a cloud/browser session, log into Nextdoor, post/comment/message, make a booking or write a CRM record.

Earlier prepared local drafts and the draft inside the source ZIP were never the durable GitHub update; this later saved continuation supersedes their incomplete stopping-point status. Do not claim the prototype source itself was committed merely because this handoff was saved. The delivered ZIP contains its own source/test manifest and hashes above; preserve it, and scope any later source-code save separately.

For a new conversation, load this full file and especially section 10 before asking for more history. Resume at **the already-downloaded Python install on the ASUS**, then verify the core preview, then the real hybrid worker/model/desktop work. Avoid repeating the C:/D: debate, reinstalling the Dell, restarting the call center, inventing a chosen agent/free cloud allowance, or describing this core-only package as the final Nextdoor operator.


---

## 11. Latest continuation — Base44 bridge, real computer, AI-brain decision and owner callback handoff (2026-11-27)

**READ THIS LATEST CHECKPOINT BEFORE REPEATING SECTION 10'S PYTHON INSTALL OR THE OLDER DELL WORK ORDER.** This continuation records later owner reports, checked documentation, corrections and the current stopping point. It is a documentation-only save, not activation or deployment. All earlier content is retained. No credentials, customer records, private connection addresses or private-repository identifiers are added.

### 11.1 Where the owner has actually reached

- The owner supplied the local Hybrid dashboard address and pasted its loaded Operational report and Outcome-learning evidence. They identify `SUMMER_HYBRID_CORE_ALPHA001`, STOP on, no workers, empty activity/follow-up/memory-version collections, zero verified consultations/jobs and false cloud/model/Nextdoor flags. The page says no desktop/model/booking adapter is connected. This is owner-provided evidence that the core preview now opens and loads reports. Do not send the owner back to downloading or installing Python just because section 10 ended there. The assistant did not independently inspect the ASUS runtime or Python version.
- The owner reports having a Base44 Pro plan and a Base44 credential. The credential is not a separate model-provider key and is not evidence of an allocated VM. Its value was not requested or provided. Plan/account permissions have not been independently authenticated here.
- The owner is working on a Base44 bridge app. Their latest pasted builder update says the hardware specs are now labeled as recommendations, that this custom app allocates no machine merely by displaying those numbers, and that the terminal/desktop pages show only measurements reported by the connected agent. This is a reported UI change, not this assistant's live inspection or proof that an agent is connected.
- No Base44 app/editor/preview URL, readable app source, authenticated Base44 session, actual bridge status screen, machine identifier or fresh worker heartbeat has yet been supplied to this assistant. Do not invent any of them or claim a connection succeeded.
- The owner previously mentioned key-related setup and adding Summer to a computer. Its purpose and target remain unidentified. Do not assume either that no machine exists or that the setup definitely provided SSH, a running VM or desktop control. Identify existing work before creating duplicates; never ask for the private key.

### 11.2 The three connections must not be confused

1. **Assistant to Base44:** authorized access to inspect or manage the owner's specific app. This has not been established.
2. **Base44 bridge to operator computer:** an authenticated worker running on the intended local or cloud machine, returning real status and serving permitted terminal/desktop operations. This has not been verified.
3. **AI brain to tools/worker:** a real model and agent runtime that reason, read context and request actions. Pairing a bridge does not automatically configure a brain, install an Ollama model, or create an independent scheduler.

The earlier hybrid direction keeps the ASUS lightweight for controls/reports and puts the heavy, independently running work on a suitable remote computer. That remote target has not been identified or connected by this assistant. It is not automatically the ASUS, and opening Base44 does not grant control of the ASUS. Local testing is possible only after choosing that computer and explicitly installing/authorizing the relevant worker. Local operation requires it powered on and awake. To continue while the ASUS is closed, all required live inference, browser, scheduler and operational state must remain available elsewhere.

The useful workspace is a modern private desktop/browser with a real terminal, not a retro emulator or a simulated command window. A full desktop is the owner's desired visible experience; Nextdoor-only browser automation does not technically require a full desktop OS. A web app that resembles an OS is not by itself a real private operator computer.

### 11.3 Brain selection — original Bench intent, later alternatives, no silent substitution

The owner clarified that they meant **Bench itself as Summer's brain**, not simply a Bench-like interface. The assistant had drifted into a replacement local-model design before validating that request. Any earlier unconditional promise of a free, always-on Bench brain was premature.

Bench demonstrably provides reasoning and connected tools in this conversation. Checks of its actual product page and general Composio documentation did not establish a supported way for this specific Bench chat to run as Summer's independently invoked 24/7 background brain at $0. The general Composio SDK examples bring a separate model/client and agent loop; they do not prove that this chat can be embedded as that service. Do not confuse the unrelated toolkit named Bench with the Bench chat product.

The owner then requested deeper research into better options, specifically Microsoft Power Automate, and later asked about Ollama. **No final replacement brain or model was selected or installed.** Ollama is a runtime for compatible models, not a model by itself and not a download of this Bench model. Actual tool/vision quality, model size, context, latency, privacy and hardware performance still require selection and testing. Base44 also provides built-in AI and Superagents billed against workspace credits; a Base44 key alone does not establish that any particular model, quota or worker is configured.

The assistant is to handle the technical model evaluation/configuration as part of an approved build, not repeatedly push the unresolved selection back onto the owner. Do not describe research, an API key or memory storage as a connected reasoning model.

Sources: https://composio.dev/bench/composio-bench ; https://docs.composio.dev/docs/quickstart.md ; https://docs.base44.com/Getting-Started/superagent

### 11.4 Important Base44 correction — its products have different capabilities

The owner said Base44 showed desktop/terminal options. The exact screen still needs inspection. Base44 must not be dismissed as only the historical booking front door.

Current official documentation describes **Base44 Superagents** with memory, selectable chat/automation models, scheduled/triggered workflows, a cloud browser, and an **agent computer** rolling out gradually. The agent computer uses the same computer/browser across an owner's conversations; the owner can watch and take over to complete normal sign-in or verification. Availability in this owner's account and actual Nextdoor compatibility remain unverified. A documented product capability is not an end-to-end acceptance test.

This Superagent computer is different from the owner's **custom Base44 bridge app** and from an app's **development sandbox**. The custom bridge's resource labels do not provision hardware. The development sandbox can run commands and edit app code, but it can idle down and is not evidence of an always-on production desktop.

Official Base44 account MCP is at `https://app.base44.com/mcp`, uses OAuth, scopes the connection to a chosen workspace and requires Builder or higher. The owner-reported Pro plan may satisfy that requirement, but it was not authenticated here. Access to private app data/code still needs authorization. MCP access during app development is also distinct from the deployed app's runtime integrations.

Tool discovery exposed no native Base44 connection or supported custom-MCP attachment action for this Bench session. An official CLI fallback was investigated; its temporary setup stopped at a dependency-security check before login. No Base44 OAuth/device-code authorization completed, no key was collected, and no Base44 app was read or edited through that route. Do not bypass the dependency protection or claim that supplying an app URL alone grants private access.

Base44's backend remote-browser SDK is another separate feature: the checked reference documents fresh sessions, no Base44-managed state retention between them, per-minute credit use and a maximum session lifetime of 900 seconds. Do not apply that SDK limit to the separate Superagent computer, or claim that either automatically provides unlimited free continuous monitoring.

Sources: https://docs.base44.com/superagents/browser-control ; https://docs.base44.com/superagents/setting-up-workflows ; https://docs.base44.com/superagents/customizing-your-superagent ; https://docs.base44.com/developers/backend/overview/mcp-server ; https://docs.base44.com/developers/app-code/sandbox/overview ; https://docs.base44.com/developers/references/sdk/docs/interfaces/browser

### 11.5 Free budget and research findings — no provider silently selected

The owner clarified that a virtual-card rejection was not a reason to exclude every provider requiring card verification. **The no-card-only filter is withdrawn.** The $0 additional-spend target remains unchanged. No payment, upgrade, metered resource or auto-renewing trial is authorized by having a card available or by saving this benchmark.

Recent comparison used no-credit public research calls and read original documentation; no VM, hosted browser, model inference or trial was launched. Useful findings for later rechecking:

- **Base44:** current personal Free-workspace limits include up to 5 message credits/day and 25/month. Superagent messages/workflows use credits; work stops or skips runs when credits run out. An existing paid plan is not unlimited inference, and actual remaining credits must be checked. Do not promise 24/7 coverage merely because a workflow schedule is saved.
- **Microsoft:** Power Automate has local/attended capabilities, but the desired unattended route uses paid Process/Hosted Process licensing. Copilot Studio has real AI computer-use capabilities, with per-step Copilot Credit consumption. Cloud PC evaluation allowances are not permanent unlimited free production capacity. Do not dismiss Microsoft as having no AI computer use, or describe its trial/paid tiers as free 24/7 operation.
- **Open-source candidates:** Hermes, browser-use, Microsoft UFO, Agent S and Open Interpreter were researched as components. Free source code does not pay for inference or hosting and does not prove the Nextdoor workflow works. Current Hermes docs describe native Windows support, cron, MCP, browser and computer-use tools; do not blindly repeat old WSL-only instructions. No candidate was installed or tested on the owner's hardware.
- **Oracle:** Always Free remains a hosting candidate subject to eligibility, home-region capacity, compatible images and idle reclamation. The detailed free-tier pages checked list A1 resources equivalent to 2 OCPUs/12 GB, while a separate Arm overview still lists older higher hour quotas. Verify the console's actual entitlement rather than promise the old 4-CPU/24-GB allowance. No Oracle computer was created or connected here.
- **Mola:** pricing checked lists a Free persistent Omarchy computer, 20 GB retained disk and 10 running hours/month. The site also documents desktop/browser/terminal, MCP and bounded jobs. This is a possible limited test workspace, not proof of free 24/7 capacity; do not assume Ubuntu is included on the Free plan merely because it is available elsewhere in the product.
- **Switchboard:** pricing advertises no-card Free access with 60 Linux minutes/day, 2 vCPUs, 4 GB RAM and 2 GB storage. Account-specific real-compute/agent access still needs verification. This is not continuous free operation.
- **Railway:** the ongoing Free allowance is small, with sleeping/resource/credit limits and services stopping when the allowance runs out. It is not equivalent to unlimited always-on desktop hosting. **Northflank** currently requires a payment method despite its free resource allowance; that affects signup, not automatic exclusion after the owner's clarification. **Modal** has monthly compute credits, but whole-stack cost, timeouts, persistence and eligibility were not validated for Summer.
- Current **Hugging Face** docs require a paid plan to create ordinary Docker/Gradio compute Spaces, despite CPU Basic's no-hourly-hardware-fee wording. Limited exceptions do not establish a private always-on desktop. **AWS WorkSpaces** and **Windows 365** introductory offers are limited trials/hours, not permanent free desktops. Existing Render web services must not be repurposed blindly; their free plan's sleep and storage limits do not establish an operator computer.

Research references: https://docs.base44.com/Account-and-billing/Credits ; https://learn.microsoft.com/en-us/power-automate/desktop-flows/requirements ; https://www.microsoft.com/en/power-platform/products/power-automate/pricing ; https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use ; https://hermes-agent.nousresearch.com/docs/user-guide/windows-native ; https://hermes-agent.nousresearch.com/docs/user-guide/features/computer-use ; https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm ; https://cloud.mola.sh/pricing ; https://switchboard.computer/pricing ; https://docs.railway.com/pricing/free-plan ; https://huggingface.co/docs/hub/spaces-overview

### 11.6 Resource recommendations are conditional, not allocations

For a browser/desktop/worker whose reasoning uses a hosted API, the assistant recommended approximately 4 vCPU, 8 GB RAM and 60-80 GB persistent SSD; a limited test may use 2 vCPU, 4 GB RAM and 40 GB storage. No dedicated GPU is required merely to use hosted inference. These are engineering recommendations, not measured resources, purchased hardware or provider entitlements. A free 2-vCPU machine with more RAM may be worth testing; actual model/browser performance is not guaranteed by a label.

If Ollama runs a useful local model, especially a vision/tool model with a large context, size and test that actual model first. Do not imply the hosted-API recommendation guarantees local AI performance. The ASUS's owner-reported i5-13500H/8 GB readings remain in section 10.2; do not request the same hardware panels again or restart the resolved C:/D: discussion. New telemetry must identify the actual operator computer, which may be different.

### 11.7 Urgent callback handoff is a required feature, not yet live

When a lead/customer explicitly asks Summer to call them, Summer must flag an urgent human handoff and promptly notify the owner/team after detecting the request, so a human can call or reply in Nextdoor. No purchased AI-calling service is needed just to implement this internal handoff.

The alert should contain the source conversation link, exact request, relevant service/context, and any name, phone number or preferred time the customer voluntarily supplied. Do not infer missing contact details, trigger on 'do not call me', enrich private numbers, or mark a callback complete without evidence. Preserve opt-outs and avoid duplicate routine outreach while a human handoff is pending.

Keep request, notification, acknowledgement and handled states distinct. Report queued/failed/uncertain notification outcomes; no false delivered status or blind repeated sends. 'Immediate' means after actual detection; polling gaps, worker downtime and unavailable channels must remain visible. The owner notification destination, channel and live-test scope have not been confirmed. Do not silently use a historical address or assume the support inbox is the separate owner destination. No alert was sent or enabled in this review. Customer details and credentials must remain out of this public document.

### 11.8 Exact next step and permission boundary

The owner asked to connect the existing bridge, then requested this benchmark save and said okay. Reuse the existing bridge rather than create another demo. **The immediate missing input is the Base44 app/editor/preview URL or a redacted Bridge Setup screenshot.** The URL identifies the app; it is not itself authorization to read private data or execute commands.

First inspect existing connection instructions and status, establish which computer any installed worker points to, and obtain a read-only identity/health receipt: target identity, OS, recent heartbeat and measured resources. Confirm whether desktop, terminal, model and booking/email adapters are actually reachable. Treat unset/expired/unreachable as visible states, not green success. Do not assume 'this computer' means the ASUS has been approved for control.

Before enabling terminal/desktop actions, state the exact target and permissions and obtain confirmation. Before live posts/comments/messages, notifications, bookings, payments or destructive file operations, obtain the required exact-action confirmation. This checkpoint save is not blanket approval for them. Keep the last-reported Core STOP state distinct from a tested remote Stop acknowledgement.

Do not expose the loopback-only core dashboard or its token publicly, disable firewall/security controls, create a tunnel, replace credentials, install a model, provision a VM, or modify original Dell/Summer merely to make a connection appear healthy. A cloud backend cannot reach the owner's localhost just because its URL is typed into Base44. Use a deliberately designed authenticated bridge and verified transport when approved.

Normal 24/7 operation, when delivered, must belong to the runtime rather than this live chat. First demonstrate one real computer connection and safe read-only browser/terminal evidence; then connect/evaluate the selected brain, business knowledge, Nextdoor reader, owner handoff and existing booking/CRM boundaries. Test actual outcomes, restart/offline/Stop/restore and credit exhaustion before claiming readiness.

### 11.9 What this save changes

This owner-confirmed save appends only this project-specific continuation to `projects/summer-nextdoor/PROJECT.md` on the existing `project/summer-nextdoor` branch. It preserves the entire earlier file. It does not merge to main, replace BRAIN.md, edit application code/workflows, publish a Base44 app, connect a computer, activate a model, start outreach, send an alert, create a booking or change billing.

The Core Alpha 001 source package and historical 64-test offline receipt remain the previously delivered artifact described in section 10.5. They were not rerun here and must not be counted as live acceptance or a new application source commit. Earlier local benchmark drafts were not GitHub saves. The accompanying Git commit is the durable documentation checkpoint; it does not automatically load this memory into a future chat or into Summer's runtime.
