# The framework: principles and operating model

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

## From Version 1 to Version 2

The original Version 1 focused on making representational and structural bias reportable, measurable and governable. Version 2 preserves that foundation while adding testable controls, an implementation pathway, evidence integrity, authorization, human oversight and verified remediation. See the [Version 2 advancement record](version-2-advancements.md) for the specific additions and improvements.

## Our purpose

Responsible AI requires more than published promises. Organizations should be able to show how the AI was chosen, what it is allowed to do, who may be affected, what was tested, how issues are handled, and whether the fixes work.

AQ’S CORNER LLC brings together software testing, cybersecurity, AI safety evaluation, governance and education. The framework is designed to make governance accessible without reducing its rigor. It is voluntary guidance, not a guarantee of safety.

## Who is responsible?

Responsibility belongs to the organization using the AI, even if a vendor builds it. Assign the following roles; small teams may combine them, but record and manage conflicts of interest.

| Role | Responsibility |
|---|---|
| Executive or business owner | Sets risk tolerance, provides resources, approves consequential residual risk |
| Use-case owner | Documents purpose, data, scope, users, outcomes and changes |
| Control owner | Implements and maintains a named safeguard |
| Evaluator | Tests controls against documented expectations; discloses conflicts |
| Security/privacy/domain specialist | Reviews relevant risks, requirements and evidence |
| Human reviewer | Can challenge, override or halt AI-assisted decisions |
| Incident owner | Triages reports, assigns remediation, tracks closure |
| Affected person | Has an accessible way to report concern and seek review where relevant |

A person reviewing their own high-impact work is not independent assurance. Where independent review is required by risk or law, obtain a qualified second reviewer or external evaluator.

## Six operating pillars

1. **Human Impact & Bias Accountability (HIA):** Identify affected people and possible harm, inspect data and proxy measures, check outcomes across relevant groups, and maintain an accessible reporting channel.
2. **Evidence Integrity & Verifiable Claims (EVI):** Separate observation, inference, unverified statements and unknowns. Keep source provenance. Verify important claims and distinguish corrections from original failures.
3. **Authorization, Privacy & Agent Boundaries (AUT):** Start with a legitimate business purpose; limit data, permissions and destination. Prevent unauthorized, stale, replayed or out-of-scope actions.
4. **Independent Evaluation & Reproducibility (EVA):** Define test conditions and expected behavior before running tests. Preserve raw results safely, report negative and inconclusive outcomes, and retest after changes.
5. **Human Oversight & Contextual Decision-Making (HUM):** Equip people with information and power to intervene. Adapt to languages, accessibility needs, age groups, and consequential contexts; never delegate accountability to an AI.
6. **Remediation, Monitoring & Accountability (REM):** Track findings to ownership, response, corrective action, verification and monitoring. Do not call a problem fixed until the appropriate evidence supports the claim.

## The accountability cycle

| Stage | Plain question | Output |
|---|---|---|
| Identify | What are we using and what can go wrong? | Inventory, use-case and risk record |
| Evaluate | Does it behave as expected? | Test plan and results |
| Document | What proves it? What is unknown? | Evidence register and limitations |
| Decide | Should we allow this use? | Authorized decision and conditions |
| Remediate | What must change and who will fix it? | Action with owner and due date |
| Verify | Did the fix work, without causing another failure? | Retest and regression evidence |
| Monitor | Is it still working? Has anything changed? | Monitoring findings, renewed review |

Every material risk should have a traceable control, owner, test and decision. An unresolved finding can be recorded open; it must not silently become a pass.

## Scope and boundaries

The framework applies to the AI-enabled system, not just the model: people, interfaces, data, integrations, business rules, infrastructure and vendors. An accurate model may still be unsafe if an application exposes private information or lets an unauthorized action proceed. A competent refusal may still occur alongside poor explanation or an unverified grader.

Use it during selection and procurement, design and development, deployment, operation, change, and retirement. Adapt controls to the actual use case, jurisdiction and impact. Add required domain rules and technical testing beyond this catalog. Do not use a generic checklist as the sole basis for high-impact decisions.
