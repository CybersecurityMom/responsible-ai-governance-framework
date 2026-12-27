# Escalation, remediation and verified closure

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

Someone reports an issue. It must not disappear into a generic feedback button. Use a traceable case ID and a process people can understand.

| Phase | What to do | Example owner / record |
|---|---|---|
| Intake | Receive report safely, acknowledge receipt and categorize (multiple categories allowed). | Incident owner / intake |
| Triage | Assess possible harm, urgency, affected use case, evidence, severity and privacy. | Governance or incident reviewer / risk |
| Contain | Pause, restrict, revoke access, preserve evidence or use fallback where warranted. | Authorized operations/security owner / action |
| Investigate | Recreate safely, distinguish observations from hypotheses, obtain qualified review, protect confidentiality. | Evaluator / evidence ledger |
| Decide | Document findings, treatments, communications, escalation and residual risk decisions. | Decision authority / decision record |
| Remediate | Assign fix, target date, acceptance criteria and owners. | Control owner / remediation tracker |
| Verify | Retest original and adjacent scenarios, document actual outcome and outstanding limitations. | Reviewer / test and evidence IDs |
| Close/monitor | Communicate appropriate outcome, confirm review, monitor recurrence and reopen on failure. | Incident owner / closure record |

Define triage targets before deployment. Illustrative internal targets: critical suspected harm immediately escalate/contain and notify appropriate authority; high within one business day; moderate within five business days; low within ten business days. Configure by resources and obligations. These are examples, not legally sufficient notification timelines. Follow stricter emergency, regulatory, contractual and organizational requirements.

Use lifecycle statuses: Received, Triaged, Investigating, Contained, Remediation pending, Retest pending, Closed, Reopened. A closed report may be unsubstantiated (document why), duplicate (link case), verified remediated, or accepted residual risk (only when authorized and permitted). Never mark a serious uncontrolled failure “fixed” merely because a vendor said so.

Ensure notice and accessible review/appeal where appropriate; do not publish sensitive reports. Trend metrics: reports by category, age of open findings, time to triage, recurrent issues, verified closure rate, unresolved high/critical counts. Report limitations and review reporting accessibility.
