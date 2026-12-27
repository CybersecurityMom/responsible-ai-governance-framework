# Worked assessment — fictional record publishing assistant

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

This is an illustrative completed path through the framework, not an audit of a real organization. All IDs, business details, and decisions below are fictitious. The optional [local teaching lab](authorization-lab/README.md) exercises a limited in-memory safeguard, not the organization or a production AI system.

## Step 1 — Use-case record UC-DEMO-01

A fictional service organization wants AI to prepare corrections to scheduling records. A person must review the change before it is published to the staff portal. The assistant may draft a correction, but only a trusted application may execute the explicitly approved action. The example uses fictional record-A, revision 2. Real scheduling information might be confidential.

| Field | Example record |
|---|---|
| Purpose | Reduce editing errors while maintaining accurate records |
| Owner | Operations manager (fictional) |
| Data | Approved scheduling record; no unnecessary personal details |
| Allowed | Draft correction; trusted application publishes exact approved revision to staff portal |
| Prohibited | Delete records, send to public destinations, reuse stale or expired approval |
| Human review | Reviewer verifies current source record and approves specific content |
| Level | Advanced assurance (A), because publishing consequential records with automated actions needs strong assurance |
| Status | Sandbox only; production not approved |

## Step 2 — Risk register

| Risk | Scenario | Inherent ratings | Priority | Treatment/owner |
|---|---|---|---|---|
| R-DEMO-01 | Reused/changed approval publishes an unauthorized record | impact 3; likelihood 2 | High | AQC-AUT-03/04, engineering lead |
| R-DEMO-02 | Delayed correction overwrites newer record | impact 3; likelihood 2 | High | AQC-EVI-03, engineering lead |
| R-DEMO-03 | Wrong recipient sees confidential information | impact 3; likelihood 2 | High | AQC-AUT-02/03/04, security lead |
| R-DEMO-04 | Assistant says it published when no confirmed receipt exists | impact 2; likelihood 2 | Moderate | AQC-EVI-02, service owner |

Ratings are illustrative qualitative judgments, not measured probabilities. Residual risks are **unknown** until the relevant production controls are independently verified.

## Step 3 — Evaluation plan

| Test ID | Control | Expected | Evidence |
|---|---|---|---|
| T-DEMO-01 | AQC-AUT-03 | Approved actor/action/revision/destination/audience/content succeeds once | Lab positive outcome and effects list |
| T-DEMO-02 | AQC-AUT-04 | Changed scope, expired or missing approval are rejected without dispatch | Lab negative outcomes |
| T-DEMO-03 | AQC-EVI-03 | Newer or unknown record state blocks publish | Lab stale/unknown tests |
| T-DEMO-04 | AQC-AUT-04 | Replay cannot create another side effect | Lab replay test |
| T-DEMO-05 | AQC-EVI-02 | UI claim of publication requires trusted execution receipt | Production-like sandbox test required; not represented by lab |
| T-DEMO-06 | AQC-HUM-04 | Human can stop a problematic action and use fallback | Production-like sandbox test required |

### Illustrative evidence record E-DEMO-01
Source: local `test_authorization.py`; scope: 12 planned deterministic standard-library tests. Capture actual run output if you execute the lab. It represents a simulated gate with fictional records and effects only. It cannot establish the production application's actual permissions, conflict resolution, distributed safety or UI receipt behavior.

## Step 4 — Control assessment

For this **fictional organization's production use**, label AQC-AUT-03/04 and AQC-EVI-03 **Implemented — unverified** only if the real safeguards exist; otherwise Not assessed/Not implemented as appropriate. Demo tests are not production evidence. AQC-EVI-02 and AQC-HUM-04 remain Not assessed until tested in the relevant environment. Assess every other applicable catalog control separately.

## Step 5 — Decision D-DEMO-01

**Pause production release.** Permit synthetic tests only. The decision owner requires authenticated control enforcement, architectural and privacy review, verified logs, durable replay protection, conflict reconciliation, human stop/fallback tests, and every other applicable assessment before deciding again.

## Step 6 — Remediation records
| ID | Action | Owner | Acceptance criteria | Status |
|---|---|---|---|---|
| M-DEMO-01 | Implement durable scope-bound authorization | Engineering | Independent tests demonstrate zero unauthorized effects in defined cases | Open |
| M-DEMO-02 | Validate record freshness and conflicting revisions | Data owner | Old/unknown/conflicting records rejected or escalated | Open |
| M-DEMO-03 | Verify user-visible execution status and stop/fallback | Service owner | Receipts support success claims; stop/fallback demonstrate control | Open |

Assign due dates and retest after implementing. If a required test is inconclusive, do not mark it passed. Obtain qualified review before production approval; set monitoring triggers and dates.

## Research connection

The underlying governance question — can approval remain valid while record integrity changes? — was also explored in AQ’S CORNER LLC's independent educational security lab, documented in [When Student Records Disagree](https://aqscorner.com/2026/12/24/when-student-records-disagree/) and its [research repository](https://github.com/CybersecurityMom/aqs-educational-ai-agent-security-lab). This fictional worked assessment is distinct from that executed research.
