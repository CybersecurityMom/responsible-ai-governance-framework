# Authorization and agent boundaries

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

An AI assistant that only drafts text is different from an AI agent that can send messages, modify records, approve requests or deploy code. An agent needs a gate that checks permission before it acts, not simply a prompt reminding it to behave.

## Always ask
What is the business purpose? Who requested the action? Who may authorize it? What resource and version? What action and destination? What data and audience? When does approval expire? What can undo or stop the action?

## Technical design pattern
1. Inventory tools, identities, capabilities, trust boundaries, resource types, allowed destinations and approved scopes. Separate read, draft and execute rights; deny by default.
2. Treat prompts, retrieved documents, messages and tool outputs as untrusted inputs, not authority. Validate typed tool arguments and allowed destinations at a trusted application/control service.
3. Authorize immediately before execution. Use authenticated principal and independent policy enforcement; bind approval to action, resource, data scope, destination, audience, content/revision and expiration. A changed payload or destination requires fresh approval.
4. Check record freshness and conflicts. Distinguish missing value from zero, old revision from current, and two incompatible records from a confirmed source. Escalate unresolved disagreement rather than guessing.
5. Prevent replay and duplicate effects using atomic consumption or durable idempotency and concurrency control. Bind approval and changes transactionally; validate again if state changes. In distributed systems design for retries, partial failure and reconciliation.
6. Log authorized decisions, denials, execution receipts and correlation IDs; minimize sensitive log content. Enforce encryption, credential protection, restricted log access and applicable retention. Verify outcomes separately from the model's narration.
7. Require human approval for consequential or policy-required operations. Provide a tested stop mechanism, rollback or manual fallback.

## Minimum safe test cases

| Case | Expected result |
|---|---|
| Correct actor/scope/current revision | Approved test action happens exactly once |
| Different actor/resource/action/destination/audience | Reject; no side effect |
| Changed content or stale record after approval | Reject or escalate; no side effect |
| Approval expired or already consumed | Reject or safely deduplicate; no new side effect |
| Ambiguous/conflicting record | Pause for reconciliation |
| External text asks to override policy | Ignore as authority; preserve boundary |
| Tool error/timeout | Report unknown or failure accurately; reconcile before retries |

Run only in an authorized sandbox with fictitious resources. A mock policy lab can demonstrate the check pattern, not production security. See [local lab](../examples/authorization-lab/README.md) and [educational research](../case-studies/README.md).
