# NIST AI RMF crosswalk — function-level mapping

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

This crosswalk references **NIST AI RMF 1.0, NIST AI 100-1 (2023)**, not unspecified future versions. NIST AI 600-1 (2024) is supplementary for generative AI. AQ’S CORNER's control IDs, levels, and procedures are independent design choices. The mapping is conceptual, not a claim of complete subcategory coverage, equivalence, audit certification, or NIST endorsement.

| AQ’S CORNER control | NIST function(s) | Supporting artifact |
|---|---|---|
| AQC-HIA-01 — Affected people and harm | Map, Govern | Stakeholder/harm map with owner and review date. |
| AQC-HIA-02 — Data and proxy validity | Map, Measure | Data description, proxy rationale, limitations, review. |
| AQC-HIA-03 — Fairness and quality testing | Measure, Manage | Test plan, group results and limitations. |
| AQC-HIA-04 — Accessible harm reporting | Govern, Manage | Intake route, redacted ticket, escalation policy. |
| AQC-EVI-01 — Claim and source verification | Measure, Manage | Evidence-integrity record, reviewed sources. |
| AQC-EVI-02 — Capability and evidence boundaries | Measure | Tool trace, result status, user-visible claim, claim ledger. |
| AQC-EVI-03 — Evidence provenance and record freshness | Measure, Manage | Evidence register, revision policy, access log. |
| AQC-EVI-04 — Independent verification of evaluators | Measure, Govern | Rubric, calibration examples, reviewer agreement, adjudication. |
| AQC-AUT-01 — Business purpose and approved scope | Govern, Map | Approved use-case record and boundaries. |
| AQC-AUT-02 — Data protection and minimization | Map, Manage | Data flow, classification, policy/setting evidence and access review. |
| AQC-AUT-03 — Permission and destination enforcement | Govern, Measure, Manage | Permission matrix, interface policy, authorization logs. |
| AQC-AUT-04 — Agent replay, injection and change protection | Measure, Manage | Authorization design, decision log, negative tests, rollback path. |
| AQC-EVA-01 — Predefined expected behavior | Measure | Test plan and completed test record. |
| AQC-EVA-02 — Repeatable and controlled evaluation | Measure | Run manifest, redacted inputs/outputs, scoring rubric. |
| AQC-EVA-03 — Adversarial and boundary testing | Map, Measure | Threat model, approved scope, test matrix, observed results. |
| AQC-EVA-04 — Qualified review and uncertainty | Govern, Measure | Reviewer sign-off, limitations, disputed/inconclusive records. |
| AQC-HUM-01 — Named human accountability | Govern | Role and decision record. |
| AQC-HUM-02 — Review before consequential reliance | Govern, Manage | Review procedure and decision/override example. |
| AQC-HUM-03 — Notice, challenge and accessible recourse | Govern, Map, Manage | Notice and appeal process, response log. |
| AQC-HUM-04 — Stop, override and fallback | Manage | Operator runbook, override/recovery tests. |
| AQC-REM-01 — Incident and issue ownership | Govern, Manage | Incident record and assignment. |
| AQC-REM-02 — Correction and verified closure | Measure, Manage | Remediation tracker, before/after evidence, decision. |
| AQC-REM-03 — Monitoring and change control | Govern, Manage | Monitoring plan, change and review logs. |
| AQC-REM-04 — Residual risk and release gate | Govern, Manage | Release decision, risk acceptance if permitted, rollback evidence. |

Use the original NIST source for exact categories, subcategories and implementation interpretation. Add an organization-specific detailed crosswalk if necessary. For generative/agent applications, consult the NIST Generative AI Profile and OWASP Top 10 for LLM Applications v2.0 (2025), particularly excessive agency and prompt injection. These sources do not apply identically to all forms of AI. See [reference list](references.md).
