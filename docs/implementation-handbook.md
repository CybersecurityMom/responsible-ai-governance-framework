# Implementation handbook

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 1.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

## Select a risk-based level

Levels describe the rigor of the **use case**, not the size of the organization or a certification.

| Level | Suitable starting point | What to implement |
|---|---|---|
| F — Foundational | Limited, reversible, human-reviewed uses | All applicable F controls; documented inventory, purpose, data rules, owner, basic test, human check and reporting |
| O — Operational | Business workflows, sensitive data, integrations or meaningful downstream consequences | F + O controls; formal risk and vendor reviews, access and data-flow tests, documented evaluation, role separation where needed |
| A — Advanced assurance | High-impact judgments, serious potential harm, privileged or consequential agents, or material uncertainty requiring additional assurance | F + O + A; qualified independent evaluation, adversarial and regression tests, technical enforcement, ongoing monitoring, contingency and domain-specific requirements |

Use the [risk methodology](risk-methodology.md) first. Choose at least O for sensitive data or material system integrations; choose A for potentially severe/critical impacts, consequential automated actions or high-impact decisions. Increase rigor when uncertainty is significant. If you cannot determine scope or safely test a serious use, pause it and seek qualified help. Select the stricter requirements when multiple conditions apply.

## Build a control system that fits your organization

1. **Set scope.** Document AI uses, versions, vendors, model purpose and organizational boundaries. Include staff-installed tools and embedded AI features.
2. **Assign ownership.** Record decision authority, control owners, reviewer, incident route and review cadence before approval.
3. **Map data and actions.** Identify inputs, data categories, storage, external transfers, retention/deletion, outputs, tools, permissions and decision consequences. Consult privacy/legal and domain experts as appropriate. Review vendor terms for the exact product and plan; a certification or contract is evidence of particular commitments, not proof that every use is appropriate.
4. **Assess risks.** Classify possible harm, severity, likelihood, uncertainty and affected parties. Note whether people can appeal or recover.
5. **Select and implement controls.** Copy [the control assessment sheet](../templates/control-assessment.csv); evaluate all applicable controls at your chosen level. Document justification for any not applicable control. Add sector controls.
6. **Test.** Define the acceptance criteria first, use approved environments and synthetic data, assign evaluator and capture evidence. See [evaluation methodology](evaluation-methodology.md).
7. **Decide and operate.** Record go/no-go/restricted decisions, risk ownership, limitations and deadlines. Review scope changes, vendor updates, incidents and control failures. Provide a path to stop use and restore safe service.
8. **Retire.** Revoke credentials and integrations, handle records under applicable retention/deletion obligations, preserve necessary audit records, notify affected staff and close the inventory entry.

## Scale with existing tools

A small business may use a restricted spreadsheet and designated reviewer. A larger organization can link the same use-case IDs, control IDs and evidence IDs to a ticketing system, policy library, CI checks, SIEM logs, asset inventory or GRC platform. Evidence access should follow least privilege. Track changes to records instead of silently replacing them.

## Control status (do not confuse implementation with effectiveness)

| Status | Meaning |
|---|---|
| Not assessed | No reliable assessment yet |
| Not implemented | Safeguard absent |
| Partially implemented | Some requirements met |
| Implemented — unverified | Safeguard exists; proof of effectiveness is insufficient |
| Verified effective | Acceptance criteria met under stated test conditions |
| Verified ineffective | A test demonstrates failure under stated conditions |
| Not applicable | Reason and reviewer recorded; no test claimed |

A test result may be Pass, Fail, Inconclusive, Blocked, or Not run. Control status is a reviewed assessment based on those results plus applicability and design. “Inconclusive” is not Pass. Do not average statuses into a safety score or allow many low-risk passes to hide one critical failure.

## Review cadence

Set specific dates according to risk and applicable obligations. Example starting points (not legal deadlines): annual review for limited F uses, quarterly for O, and risk-based continuous monitoring plus at least quarterly formal review for A. Immediately reassess on material model/configuration changes, new permissions, changed data flow, use expansion, serious incident, drift, or vendor notification. Use this framework alongside any stricter required procedures.
