# AQ’S CORNER LLC Responsible AI Governance & Evidence Integrity Framework

**Version 2.0 — release candidate | Developed by Aqueelah Emanuel, Founder & CEO**  
[aqscorner.com](https://aqscorner.com) · [CC BY 4.0](LICENSE)

**From responsible AI principles to verifiable accountability.**

**Version history:** Version 1 originated on January 8, 2026 (2:07:42 PM EST); Version 2's release candidate was recorded on December 27, 2026 (3:44:33 PM EST). [View exact timestamps and original commits](VERSION-HISTORY.md).

AI can help people write, learn, make decisions, and get work done. It can also be wrong, reveal private information, treat people unfairly, or take an action it should not take. A responsible organization needs to know what its AI does, who is responsible for it, and how to check that it works as intended.

This framework turns those questions into practical steps, technical controls, tests, evidence records, and decisions. It is built to be used, not just read.

## Who can adopt it?

Any organization that buys, builds, deploys, or uses AI: a single-person business, school, nonprofit, healthcare provider, bank, manufacturer, public agency, research group, or enterprise. It works for predictive models, recommendation tools, generative AI assistants, automated decisions, and agents that can act on other systems. You do not need to build an AI model or have a dedicated governance team to start.

A business owner can begin with one tool and a simple record. A technical team can use the same controls in a development pipeline, access review, risk register, or audit. The more serious the possible harm, the stronger the safeguards and evidence must be — regardless of the organization's size.

## Why it matters

- People deserve fair treatment, reliable information and a way to challenge errors.
- Organizations need a valid business purpose for AI access to information; availability or a vendor certification is not enough.
- A policy is not proof that a control works. Test it.
- Confidence is not proof of correctness. Check the claim against the evidence.
- A reported problem should lead to a named owner, a decision, and verified follow-up.

Version 1 began with representational and structural bias: when reports cannot be categorized or tracked, potentially important patterns may remain unmanaged. Version 2.0 keeps bias reporting as core infrastructure and extends the approach to evidence integrity, authorization, testing, human oversight, and remediation.

## What advanced from Version 1 to Version 2

Version 1 established the foundation: bias reporting as a governance concern, a reporting taxonomy, an escalation workflow, NIST AI RMF alignment and a link to the evaluation toolkit. Version 2 turns that foundation into a full implementation methodology informed by AQ’S CORNER LLC's subsequent independent research, testing and educational work.

| Version 1 — original foundation | Version 2 — advancement |
|---|---|
| Representational and structural bias reporting | Six integrated pillars covering bias, evidence integrity, authorization, evaluation, human oversight and remediation |
| Five suggested reporting categories | 14-category risk and harm taxonomy with multi-category reporting and traceability |
| High-level governance guidance | 24 numbered controls with technical requirements, evidence, validation procedures and applicability |
| Four-function NIST AI RMF mapping | Control-by-control function crosswalk with supporting artifacts and complementary generative AI/security references |
| Six-step escalation draft | Risk-based intake, containment, investigation, decisions, remediation, verified closure and monitoring |
| Link to a separate evaluation toolkit | Evaluation and evidence-integrity methods, runnable teaching lab and worked assessment within the framework |
| Planned implementation templates | 11 copy-ready assessment and tracking templates, including a 24-control worksheet |
| General organization/practitioner guidance | Quick Start, three risk-based implementation levels and 10 industry adoption profiles |

Version 2 does not replace the original purpose; it makes the principles operational and testable. See the [detailed advancement record](docs/version-2-advancements.md) and [CHANGELOG](CHANGELOG.md). The [Version 1 baseline](https://github.com/CybersecurityMom/responsible-ai-governance-framework/tree/a71f219b810e461e9f0d963f9ebfc648985717e0) remains preserved in the repository's history.

## Start here — no technical background required

1. Pick one AI use case. Write what it does, who owns it, and why you use it.
2. Identify what information it needs and who could be affected if it gets something wrong.
3. Choose safeguards based on the risk, not the size of your organization.
4. Test the safeguards using the control catalog. Keep the proof in a restricted organizational location.
5. Decide whether to approve, restrict, pause, or reject the use. Fix problems and test again.

Read the [Quick Start](docs/quick-start.md) first. Then follow the [Implementation Handbook](docs/implementation-handbook.md). No GitHub account, code, or specialized tool is required; download or copy the templates into your organization's approved storage. **Do not upload confidential evidence to this public repo.**

## Six pillars

| Pillar | The question it answers |
|---|---|
| Human Impact & Bias Accountability | Who could be hurt or unfairly treated? |
| Evidence Integrity & Verifiable Claims | How do we know what is true? |
| Authorization, Privacy & Agent Boundaries | What may the AI see or do, and who approved it? |
| Independent Evaluation & Reproducibility | How do we test this and repeat the test? |
| Human Oversight & Contextual Decision-Making | Who can review, stop, or correct a decision? |
| Remediation, Monitoring & Accountability | What happens when something goes wrong? |

## The AQ’S CORNER accountability cycle

**Identify → Evaluate → Document → Decide → Remediate → Verify → Monitor.**  
Repeat when the AI, its data, permissions, environment, use, or risks change.

The outcome is a traceable chain: use case → risk → control → test → evidence → decision → action → retest.

## Read the story behind the framework

The framework started with [An Open Letter on Representational Bias Reporting in AI Systems](https://aqscorner.com/2026/01/05/an-open-letter-on-representational-bias-reporting-in-ai-systems/). It evolved through [Before Bias Becomes an Algorithm, It Begins With Us](https://aqscorner.com/2026/11/03/before-bias-becomes-an-algorithm-it-begins-with-us/), [Limit Reached, Conversation Continues](https://aqscorner.com/2026/12/19/limit-reached-conversation-continues-gemini-ai-reliability/), and [When Student Records Disagree](https://aqscorner.com/2026/12/24/when-student-records-disagree/). Read the [full research and article index](case-studies/README.md) to follow the development of these ideas, the evidence and the limits of the findings.

## Choose a reading path

| If you are... | Start with |
|---|---|
| An owner or new AI user | [Quick Start](docs/quick-start.md) and [one-page use-case assessment](templates/ai-use-case-assessment.md) |
| A risk, privacy, security or operations lead | [Implementation Handbook](docs/implementation-handbook.md), [risk method](docs/risk-methodology.md), [control catalog](docs/control-catalog.md) |
| A developer, QA engineer or independent evaluator | [Evaluation methodology](docs/evaluation-methodology.md), [evidence integrity](docs/evidence-integrity.md), [agent authorization](docs/agent-authorization.md), [technical lab](examples/authorization-lab/README.md) |
| An auditor or governance reviewer | [Evidence register](templates/evidence-register.csv), [decision record](templates/risk-decision-record.md), [NIST crosswalk](docs/nist-ai-rmf-crosswalk.md) |
| An educator or sector lead | [Industry adoption profiles](docs/industry-profiles.md) and [worked assessment](examples/worked-assessment.md) |

## What's included

- [Framework and guiding principles](docs/framework-v2.md)
- [Control catalog](docs/control-catalog.md) with stable IDs, implementation instructions, expected evidence, validation procedures and applicability
- [Risk and harm taxonomy](docs/bias-reporting-taxonomy.md), [escalation workflow](docs/escalation-workflow.md) and [glossary](docs/glossary.md)
- [Templates index](templates/README.md): use-case inventory, risk register, evaluation record, evidence register, incident intake, risk decision, remediation tracker and assessment summary
- [Research foundation](case-studies/README.md): independently documented observations, executed simulations and research protocols, kept distinct
- [Version history](CHANGELOG.md) and [sources](docs/references.md)

## Standards, scope and responsible adoption

The framework maps at the function level to NIST AI RMF 1.0 (NIST AI 100-1, 2023); it uses NIST AI 600-1 (2024) and OWASP's 2025 LLM application security guidance as complementary references where relevant. It does not replace them, confer certification, or guarantee compliance. See the [crosswalk](docs/nist-ai-rmf-crosswalk.md) and [limitations](DISCLAIMER.md).

The framework can complement an existing GRC, cybersecurity, quality-management or incident-response program. It is not a substitute for applicable laws, professional judgment, contractual duties, domain-specific validation or the organization's own responsibility for decisions.

## Licensing and citation

The existing CC BY 4.0 license is preserved. Public original framework documentation and designated examples/templates in this release candidate use the same license; linked repositories and third-party resources retain their own terms. See [LICENSE](LICENSE), [NOTICE](NOTICE.md), [attribution guidance](ATTRIBUTION.md), [brand guidance](TRADEMARKS.md) and [citation](CITATION.md).

**Status:** Version 2.0 release candidate for author review and future organizational pilots. No claim of comprehensive cross-industry validation is made. The original publicly licensed material remains available in the repository history.
