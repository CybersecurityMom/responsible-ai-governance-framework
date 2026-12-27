# Risk methodology: what could go wrong?

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

A risk is the possibility that something harmful happens. Assess each AI use case and each distinct harm, including harms that may develop slowly or repeatedly. Do not assume that a quiet reporting channel means there is no bias.

## Rate impact and likelihood

| Impact | Meaning |
|---|---|
| 1 — Minor | Easily reversible inconvenience; negligible harm |
| 2 — Moderate | Meaningful rework, delay or limited harm; recoverable |
| 3 — Severe | Serious privacy, fairness, financial, rights, operational or safety effects |
| 4 — Critical | Potential catastrophic, life-threatening, major rights or irreversible harm |

Assess who is affected, vulnerability and scale, reversibility and compounding effects, not just financial cost.

| Likelihood | Meaning |
|---|---|
| 1 — Unlikely | Requires unusual conditions; supporting evidence |
| 2 — Possible | Credible scenario |
| 3 — Likely | Expected under realistic conditions or observed repeatedly |
| 4 — Frequent | Already recurring or routinely expected |

These are qualitative ordinal ratings. Record reasoning, evidence and confidence (Low/Medium/High). Unknown likelihood is **unknown**, not 1: use conservative planning, assess further and escalate uncertainty with serious consequences.

## Initial prioritization matrix

| Impact / Likelihood | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 4 | Critical | Critical | Critical | Critical |
| 3 | High | High | Critical | Critical |
| 2 | Low | Moderate | High | High |
| 1 | Low | Low | Moderate | Moderate |

Record inherent risk before safeguards and residual risk after supported controls. Do not lower residual risk based solely on promises. The matrix is a proposed AQ’S CORNER decision aid, not a calibrated probability model. Review interdependent risks and override upward with justification when circumstances warrant.

## Decision rules

- **Low:** F may be sufficient for limited use; owner reviews and records.
- **Moderate:** At least O; evaluate material safeguards before approval.
- **High:** A; qualified review, documented mitigation, and explicit authority before any limited use.
- **Critical:** Stop or do not launch the affected use until reduced to an acceptable and legally permitted level with sufficient verified evidence. Do not accept an unresolved serious failure as a routine exception.

Use the stricter level triggers in the [handbook](implementation-handbook.md). Residual risk acceptance must be time-limited, authorized, monitored, and prohibited where law or organizational policy forbids it. Document reason, conditions and review date.

## Record it

Use [risk-register.csv](../templates/risk-register.csv). Link each risk to controls, test IDs, evidence IDs, owner, treatment, decision and monitoring trigger. Risk assessment is revisited after changes and remediation; it is not a one-time score.
