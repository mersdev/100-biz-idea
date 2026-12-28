# Day 1: customer-workflow review (28 Dec 2026)
User correction: a free tool should directly solve the operation, not assume users transform WhatsApp messages and receipts into CSV. Existing prototype ideas and Reel URLs stay unchanged. These are hypotheses and implementation priorities, not claims of real usage or paid demand.

## B001 FeeMatch — first priority
Evidence: [BCL educational fee use case](https://main.bcl.my/use-cases/collect-fees/), [TuitionOS receipt approval](https://www.tuitionosys.com/), [ClassFlow billing](https://classflow.my/features/billing-payments/), [EzFlow](https://ezflow.my/), [REMMU](https://remmu.my/tuition-centre-management-software-malaysia). These are vendor-described workflows, not independent evidence of paying prospects.
- Current workflow: parents use existing WhatsApp chat and DuitNow/bank transfer; admin matches the parent's message and receipt to their child's month, confirms credit, tracks balances, follows up.
- Alternatives: manual notebook/WhatsApp; full collection suite or payment link (requires migration, merchant setup or existing parent process changes); local inbox from actual messages/screenshots. Narrow third option minimizes switching, but requires initial class alias list and bank verification; no automatic payment proof.
- Upgrade: paste raw WhatsApp messages; local receipt image OCR (English/Latin script); human-edit uncertain student, amount and reference; unique bank reference guard; review before confirming; monthly outstanding checklist, copy follow-up, private backup and optional CSV export. Never send raw receipts to third parties or mark paid based on screenshot alone.

## B002 OrderCatch — review before extending
- Job: a micro-seller gets informal WhatsApp orders with item variations, quantity, delivery/pickup and changes/cancellations; seller needs a reliable daily packing list, not CSV.
- Existing native message parser is directionally useful; strengthen multi-message conversation grouping, amendment/cancellation handling, product alias catalogue, total/variant validation and actionable missing-field reply. Never fabricate delivery addresses or confirm a sale automatically.
- Compare WhatsApp Business labels/catalogue, marketplace tools and local paste-to-packing-list workflow. Validate against actual representative bilingual order patterns and common changes. No importing entire private conversations to a server.

## B003 ScopeGuard — current input mismatch
- Job: contractor receives a revised quotation (PDF or photo) and approvals through informal messages. Comparing two hand-prepared CSVs duplicates work.
- Reassess free PDF-text extraction or local OCR for legible photos, human-confirm item correspondence, exact before/after amount and approval evidence. Compare manual PDF side-by-side, existing free PDF comparison and local line-item extraction; if scanned/bespoke item extraction cannot be reliable enough, narrow to clearly supported quote types and show review queue. Do not auto-determine legal approval.
- Output a ready-to-share variation summary for confirmed items only; no automatic pricing promises. Not upgraded yet.

## B004 WasteLess — current input mismatch
- Job: café operator physically receives stock and checks fridge labels. A reliable expiring-soon/use-first plan should take very few inputs.
- Compare handwritten tally, POS inventory and a simple phone-first scan/paste supplier delivery docket + expiry count. Use existing stock or receipt information when available; let users tap to add/edit quantities and expiry dates, prioritize stock use and produce a reorder checklist. Demand estimates remain estimates, not food safety advice. Test whether manual setup actually saves time; abandon if it creates double entry. Not upgraded yet.

## B005 SlotSaver — worthwhile narrow workflow, reduce initial entry
- Job: salon gets a cancellation message and has customers who asked for an earlier slot, commonly via messaging. The current matching engine needs structured input.
- Compare manual waitlist, paid appointment suites and a paste-first assistant. Paste appointment/cancellation messages and opted-in waitlist conversation snippets, extract slots and preferences, review ambiguous dates/services, suggest matches, produce a ready-to-copy invite. Keep opt-in required and staff conflicts checked. Do not send messages or mark a slot filled without explicit user action. Not upgraded yet.

## Decision
A future tool must pass the product utility gate before the UI and Reel. B001 is the first redesign target. Revise in sequence, only after real-format tests, not merely changing buttons. Keep 16:00 five new unique ideas and track validated willingness to pay separately.
